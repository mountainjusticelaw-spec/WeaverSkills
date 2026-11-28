"""Step 0 gate regressions (adjudication of 2026-11-25, Amendments 1 and 3).

The seven invariants v0.1.0 enforced and the candidate dropped; type order
before comparison (V01R-001); the basic string contract (V01R-003); the
candidate's cardinality-first record check (WIR-009, probe B20); and the
keyword-only routing interface.
"""
import gc
import pathlib
import sys
import tracemalloc
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import kernel as k  # noqa: E402

T = {'principal': 'synthetic', 'workspace': 'synthetic', 'generation': 1}


def result(**changes):
    r = {'ticket': dict(T), 'agent': 'engineering', 'status': 'complete',
         'evidence': ['fixture:1'], 'summary': 'fixture', 'unknowns': []}
    r.update(changes)
    return r


class Explosive:
    """Python-native object whose comparison raises (adjudication probes)."""

    def __eq__(self, other):
        raise RuntimeError('synthetic equality error')

    def __hash__(self):
        raise RuntimeError('synthetic hash error')


class SevenRestoredInvariants(unittest.TestCase):
    def test_empty_complete_result_evidence(self):
        self.assertFalse(k.accept_result(T, T, result(evidence=[]), 'engineering'))

    def test_nonstring_evidence(self):
        for bad in ([7], [None], [{'unvalidated': 'mapping'}], [['nested']]):
            with self.subTest(bad=bad):
                self.assertFalse(k.accept_result(T, T, result(evidence=bad), 'engineering'))
        self.assertFalse(k.accept_result(T, T, result(unknowns=[{'nested': ['data']}]), 'engineering'))

    def test_262144_character_evidence_item(self):
        self.assertFalse(k.accept_result(T, T, result(evidence=['a' * 262144]), 'engineering'))

    def test_reviewer_output_is_not_a_worker_result(self):
        self.assertFalse(k.accept_result(T, T, result(agent=k.REVIEWER), k.REVIEWER))

    def test_unknown_expected_agent(self):
        # The result names the same unknown agent, so only the role check rejects it.
        for agent in ('unknown', 'not-a-role'):
            with self.subTest(agent=agent):
                self.assertFalse(k.accept_result(T, T, result(agent=agent), agent))

    def test_mismatched_expected_agent(self):
        self.assertFalse(k.accept_result(T, T, result(), 'security'))

    def test_nonbool_routing_flag(self):
        for flags in ({'complex_task': 'yes', 'high_risk': False},
                      {'complex_task': True, 'high_risk': 1},
                      {'complex_task': None, 'high_risk': False}):
            with self.subTest(flags=flags):
                with self.assertRaises(ValueError):
                    k.route(['engineering'], **flags)

    def test_reviewer_requested_as_primary(self):
        with self.assertRaisesRegex(ValueError, 'reviewer cannot be a worker'):
            k.route([k.REVIEWER], complex_task=True, high_risk=False)
        with self.assertRaises(ValueError):
            k.route(['engineering', k.REVIEWER], complex_task=True, high_risk=True)


class TypeBeforeComparison(unittest.TestCase):
    """No validator lets a hostile object reach ==, in or hash (V01R-001)."""

    def test_worker_cannot_report_wave_statuses(self):
        for status in ('failed', 'timeout', 'invalid-result', 'stale-discarded',
                       'unverified-result', 'budget-exhausted', 'Complete'):
            with self.subTest(status=status):
                self.assertFalse(k.accept_result(T, T, result(status=status), 'engineering'))

    def test_result_fields(self):
        for field in ('status', 'agent', 'summary', 'ticket'):
            with self.subTest(field=field):
                self.assertFalse(k.accept_result(T, T, result(**{field: Explosive()}), 'engineering'))
        self.assertFalse(k.accept_result(T, T, result(evidence=[Explosive()]), 'engineering'))
        self.assertFalse(k.accept_result(T, T, result(), Explosive()))

    def test_review_gate_fields(self):
        self.assertFalse(k.review_gate('builder', 'someone-else', Explosive(), []))
        self.assertFalse(k.review_gate(Explosive(), 'someone-else', 'approve', []))
        self.assertFalse(k.review_gate('builder', 'someone-else', 'approve', Explosive()))

    def test_record_keys(self):
        class Colliding(Explosive):
            # Same hash as 'principal', so a set comparison would call __eq__.
            def __hash__(self):
                return hash('principal')

        hostile = {'workspace': 'b', 'generation': 1}
        hostile[Colliding()] = 'a'
        self.assertFalse(k._ticket(hostile))
        self.assertFalse(k._ticket({1: 'a', 2: 'b', 3: 'c'}))

    def test_ticket_and_route(self):
        a = {'tool': 'read', 'target': 't', 'environment': 'synthetic', 'effect': 'read'}
        a['payload_sha256'] = k.action_digest(a)
        self.assertEqual(k.authorize({**T, 'principal': Explosive()}, T, a, [], None, 0), 'deny-invalid')
        self.assertEqual(k.authorize(T, T, {**a, 'effect': Explosive()}, [], None, 0), 'deny-invalid')
        with self.assertRaises(ValueError):
            k.route([Explosive()], complex_task=True, high_risk=False)


class StringContract(unittest.TestCase):
    """Basic V01R-003 contract: valid UTF-8 and bounded encoded size."""

    def test_lone_surrogate_rejected(self):
        self.assertFalse(k.accept_result(T, T, result(summary='\ud800'), 'engineering'))
        self.assertFalse(k.accept_result(T, T, result(evidence=['ok\udfff']), 'engineering'))

    def test_summary_bytes_bounded(self):
        # The adjudication probe: 8,000 four-byte characters (32,000 bytes).
        self.assertFalse(k.accept_result(T, T, result(summary='\U0001f600' * 8000), 'engineering'))

    def test_blank_strings_rejected(self):
        self.assertFalse(k.accept_result(T, T, result(summary='   '), 'engineering'))


class CardinalityFirst(unittest.TestCase):
    """Probe B20 (WIR-009): 100,000 unexpected keys rejected without key-set allocation."""

    def test_large_record_rejected_without_growth(self):
        peaks = []
        for n in (10, 100000):
            x = {f'unexpected-{i}': i for i in range(n)}
            k.authorize(T, T, x, [], None, 1)
            gc.collect()
            tracemalloc.start()
            tracemalloc.reset_peak()
            decision = k.authorize(T, T, x, [], None, 1)
            _, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()
            self.assertEqual(decision, 'deny-invalid')
            peaks.append(peak)
        self.assertLessEqual(peaks[1], peaks[0] + 4096)


class RoutingInterface(unittest.TestCase):
    def test_positional_flags_refused(self):
        # The candidate's route(domains, True, False) silently meant
        # include_review=True; the flags are now keyword-only and required.
        with self.assertRaises(TypeError):
            k.route(['engineering'], True, False)  # noqa
        with self.assertRaises(TypeError):
            k.route(['engineering'])

    def test_plan_is_immutable(self):
        plan = k.route(['engineering'], complex_task=False, high_risk=True)
        with self.assertRaises(AttributeError):
            plan.review_required = False
        self.assertIsInstance(plan.worker_roles, tuple)


if __name__ == '__main__':
    unittest.main()
