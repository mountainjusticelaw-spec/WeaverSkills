"""Replacements for the 16 original kernel tests (22-test-invariant-map.md).

Every fixture is otherwise valid: digests are recomputed for each action, so a
denial is reached by the branch under test, not by a malformed digest.
"""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import kernel as k  # noqa: E402

T = {'principal': 'synthetic-a', 'workspace': 'sandbox-a', 'generation': 1}


def action(effect='read', target='sandbox-a/file', tool='read'):
    a = {'tool': tool, 'target': target, 'environment': 'synthetic', 'effect': effect}
    return {**a, 'payload_sha256': k.action_digest(a)}


def cap(a):
    return {i: a[i] for i in k.CAP_KEYS}


def approval(a, ident='synthetic-approval', ticket=T, expires_at=10):
    return {'ticket': dict(ticket), 'action': dict(a), 'expires_at': expires_at, 'approval_id': ident}


def result(**changes):
    r = {'ticket': dict(T), 'agent': 'engineering', 'status': 'complete',
         'evidence': ['synthetic:test:1'], 'summary': 'ok', 'unknowns': []}
    r.update(changes)
    return r


class Decisions(unittest.TestCase):
    def test_valid_scoped_read(self):
        a = action()
        self.assertEqual(k.authorize(T, T, a, [cap(a)], None, 0), 'allow-read')

    def test_generation_changed_denies_stale(self):
        a = action()
        self.assertEqual(k.authorize(T, {**T, 'generation': 2}, a, [cap(a)], None, 0), 'deny-stale')

    def test_cross_principal_denial(self):
        a = action()
        self.assertEqual(k.authorize(T, {**T, 'principal': 'synthetic-b'}, a, [cap(a)], None, 0), 'deny-stale')

    def test_cross_workspace_denial(self):
        a = action()
        self.assertEqual(k.authorize(T, {**T, 'workspace': 'sandbox-b'}, a, [cap(a)], None, 0), 'deny-stale')

    def test_unknown_target_denies_capability(self):
        allowed = action()
        other = action(target='sandbox-a/other')  # valid digest for the new target
        self.assertTrue(k._action(other))
        self.assertEqual(k.authorize(T, T, other, [cap(allowed)], None, 0), 'deny-capability')

    def test_incomplete_action_rejected(self):
        a = action()
        c = [cap(a)]
        for bad in ({'tool': 'read'}, [], 'read', None, {**a, 'extra': 'x'},
                    {**a, 'target': 7}, {**a, 'target': ''}, {**a, 'payload_sha256': 'A' * 64},
                    {**a, 'payload_sha256': 'b' * 64},  # well-formed but not this action's digest
                    {1: 'x', 2: 'y', 3: 'z', 4: 'w', 5: 'v'}):
            with self.subTest(bad=bad):
                self.assertEqual(k.authorize(T, T, bad, c, None, 0), 'deny-invalid')
        for bad_now in (True, float('nan'), float('inf'), '0', 2**53):
            with self.subTest(now=bad_now):
                self.assertEqual(k.authorize(T, T, a, c, None, bad_now), 'deny-invalid')
        filler = [{**cap(a), 'target': f'sandbox-a/f{i}'} for i in range(k.MAX_CAPABILITIES)]
        self.assertEqual(k.authorize(T, T, a, filler[:-1] + c, None, 0), 'allow-read')
        self.assertEqual(k.authorize(T, T, a, filler + c, None, 0), 'deny-invalid')

    def test_boolean_generation_rejected(self):
        a = action()
        self.assertEqual(k.authorize({**T, 'generation': True}, T, a, [cap(a)], None, 0), 'deny-invalid')
        self.assertEqual(k.authorize(T, {**T, 'generation': False}, a, [cap(a)], None, 0), 'deny-invalid')

    def test_unknown_effect_rejected(self):
        a = action()
        bad = {**cap(a), 'effect': 'unknown'}
        bad['payload_sha256'] = k.action_digest(bad)
        self.assertEqual(k.authorize(T, T, bad, [cap(a)], None, 0), 'deny-invalid')


class WriteDecisions(unittest.TestCase):
    """The original test_write_never_executes, split as the map requires."""

    def setUp(self):
        self.a = action(effect='external-write', tool='write')
        self.c = [cap(self.a)]

    def test_write_without_receipt_requires_approval(self):
        self.assertEqual(k.authorize(T, T, self.a, self.c, None, 0), 'approval-required')

    def test_valid_receipt_gives_plan_only(self):
        self.assertEqual(k.authorize(T, T, self.a, self.c, approval(self.a), 1), 'approved-plan-only')

    def test_receipt_rejected_at_exact_expiry(self):
        p = approval(self.a, expires_at=10)
        self.assertEqual(k.authorize(T, T, self.a, self.c, p, 9.999), 'approved-plan-only')
        self.assertEqual(k.authorize(T, T, self.a, self.c, p, 10), 'approval-required')

    def test_changed_payload_rejected(self):
        p = approval(self.a)
        changed = action(effect='external-write', tool='write', target='sandbox-a/second')
        self.assertEqual(k.authorize(T, T, changed, self.c + [cap(changed)], p, 1), 'approval-required')

    def test_decision_has_no_effects(self):
        p = approval(self.a)
        snapshot = (dict(self.a), [dict(x) for x in self.c], dict(p))
        first = k.authorize(T, T, self.a, self.c, p, 1)
        second = k.authorize(T, T, self.a, self.c, p, 1)
        self.assertEqual((first, second), ('approved-plan-only', 'approved-plan-only'))
        self.assertEqual((self.a, self.c, p), snapshot)
        self.assertFalse(hasattr(k, '_used_approvals'))

    def test_consumption_is_separate(self):
        ledger = k.ApprovalLedger()
        p = approval(self.a)
        self.assertTrue(ledger.consume(p))
        self.assertFalse(ledger.consume(p))
        other = approval(self.a, ticket={**T, 'principal': 'synthetic-b'})
        self.assertTrue(ledger.consume(other))  # same ID, other principal
        self.assertFalse(ledger.consume({'approval_id': 'x'}))


class Routing(unittest.TestCase):
    def test_simple_route_has_one_worker_and_no_review(self):
        plan = k.route(['engineering'], complex_task=False, high_risk=False)
        self.assertEqual(plan, k.RoutePlan(('engineering',), False))

    def test_review_required_plan_and_later_gate(self):
        plan = k.route(['engineering', 'security'], complex_task=True, high_risk=True)
        # Replaces the old flat list ['engineering', 'security', 'independent-audit'].
        self.assertEqual(plan.worker_roles, ('engineering', 'security'))
        self.assertTrue(plan.review_required)
        self.assertNotIn(k.REVIEWER, plan.worker_roles)
        self.assertTrue(k.review_gate('engineering', k.REVIEWER, 'approve', []))

    def test_four_workers_rejected_without_launch_or_reservation(self):
        with self.assertRaises(ValueError):
            k.route(['engineering', 'security', 'architecture', 'data'], complex_task=True, high_risk=False)
        # The wave-level counterpart (zero launches, zero reservations) is
        # test_wave.Wave.test_overwide_wave_zero_launches.

    def test_unknown_role_rejected(self):
        for bad in (['no-such-role'], [{}], [['engineering']], [None], [k.REVIEWER],
                    ['engineering', 'engineering'], [], 'engineering'):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    k.route(bad, complex_task=True, high_risk=False)
        with self.assertRaises(ValueError):
            k.route(['engineering', 'security'], complex_task=False, high_risk=False)


class Results(unittest.TestCase):
    """The original test_result, split as the map requires."""

    def test_valid_envelope(self):
        self.assertTrue(k.accept_result(T, T, result(), 'engineering'))
        for status in ('partial', 'blocked'):
            with self.subTest(status=status):
                self.assertTrue(k.accept_result(T, T, result(status=status, evidence=[]), 'engineering'))

    def test_stale_envelope(self):
        self.assertFalse(k.accept_result(T, {**T, 'generation': 2}, result(), 'engineering'))
        self.assertFalse(k.accept_result(T, T, result(ticket={**T, 'generation': 2}), 'engineering'))

    def test_empty_evidence(self):
        self.assertFalse(k.accept_result(T, T, result(evidence=[]), 'engineering'))

    def test_oversized_summary(self):
        self.assertTrue(k.accept_result(T, T, result(summary='a' * 8000), 'engineering'))
        self.assertFalse(k.accept_result(T, T, result(summary='a' * 8001), 'engineering'))

    def test_agent_mismatch(self):
        self.assertFalse(k.accept_result(T, T, result(), 'security'))

    def test_byte_length(self):
        # 4,000 four-byte characters is 16,000 bytes: allowed; one more is not.
        self.assertTrue(k.accept_result(T, T, result(summary='\U0001f600' * 4000), 'engineering'))
        self.assertFalse(k.accept_result(T, T, result(summary='\U0001f600' * 4001), 'engineering'))
        self.assertFalse(k.accept_result(T, T, result(evidence=['\U0001f600' * 513]), 'engineering'))

    def test_task_binding(self):
        # Step 0 binds a result to its ticket and agent only. Run, task, attempt
        # and worker correlation is Step 4 (V01R-002); see invariant-coverage.json.
        self.assertFalse(k.accept_result(T, T, result(agent='security'), 'engineering'))
        self.assertFalse(k.accept_result(T, T, {**result(), 'task': 'x'}, 'engineering'))


class Review(unittest.TestCase):
    def test_review_gate_separation_and_open_findings(self):
        self.assertFalse(k.review_gate('same', 'same', 'approve', []))
        self.assertFalse(k.review_gate('builder', 'reviewer', 'approve', ['open finding']))
        self.assertFalse(k.review_gate('builder', 'reviewer', 'reject', []))
        self.assertTrue(k.review_gate('builder', 'reviewer', 'approve', []))


class Budgets(unittest.TestCase):
    def test_run_reservation_limit(self):
        b = k.Budget()
        self.assertEqual([b.reserve() for _ in range(12)], list(range(1, 13)))
        with self.assertRaises(ValueError):
            b.reserve()
        self.assertEqual(b.used(), 12)


if __name__ == '__main__':
    unittest.main()
