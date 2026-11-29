"""Replacements for the 6 original wave tests (22-test-invariant-map.md)."""
import asyncio
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import kernel as k  # noqa: E402
from weaver_wave import run_wave  # noqa: E402

T = {'principal': 'synthetic-a', 'workspace': 'test', 'generation': 1}


class Wave(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.state = dict(T)
        self.calls = []
        self.budget = k.Budget()

    def current(self):
        return dict(self.state)

    def result(self, agent):
        return {'ticket': dict(T), 'agent': agent, 'status': 'complete',
                'summary': 'synthetic result', 'evidence': ['fixture:1'], 'unknowns': []}

    async def test_two_worker_results_with_no_phantom_reviewer(self):
        async def adapter(agent):
            self.calls.append(agent)
            return self.result(agent)
        r = await run_wave(T, self.current, ['engineering', 'security'], adapter, self.budget, timeout=1)
        self.assertEqual([x['status'] for x in r], ['unverified-result', 'unverified-result'])
        self.assertEqual(self.calls, ['engineering', 'security'])
        self.assertNotIn(k.REVIEWER, [x['agent'] for x in r])
        self.assertEqual(self.budget.used(), 2)

    async def test_identity_switch_discards_results(self):
        async def adapter(agent):
            self.state['generation'] = 2
            return self.result(agent)
        r = await run_wave(T, self.current, ['engineering'], adapter, self.budget, timeout=1)
        self.assertEqual(r, [{'agent': 'engineering', 'status': 'stale-discarded'}])

    async def test_adapter_failure_and_invalid_response(self):
        class Explodes:
            def __eq__(self, other):
                raise RuntimeError('synthetic equality failure')
            __hash__ = None

        async def adapter(agent):
            if agent == 'engineering':
                raise RuntimeError('synthetic sensitive detail')
            if agent == 'security':
                return {'garbage': True}
            return {**self.result(agent), 'status': Explodes()}  # post-await validator path
        r = await run_wave(T, self.current, ['engineering', 'security', 'data'], adapter, self.budget, timeout=1)
        self.assertEqual(r, [{'agent': 'engineering', 'status': 'failed'},
                             {'agent': 'security', 'status': 'invalid-result'},
                             {'agent': 'data', 'status': 'invalid-result'}])
        self.assertNotIn('sensitive', repr(r))

    async def test_adapter_timeout_error_is_a_failure(self):
        async def adapter(agent):
            raise TimeoutError('adapter-internal timeout')
        r = await run_wave(T, self.current, ['engineering'], adapter, self.budget, timeout=5)
        self.assertEqual(r, [{'agent': 'engineering', 'status': 'failed'}])

    async def test_route_plan_feeds_the_wave(self):
        plan = k.route(['engineering', 'security'], complex_task=True, high_risk=True)

        async def adapter(agent):
            return self.result(agent)
        r = await run_wave(T, self.current, plan.worker_roles, adapter, self.budget, timeout=1)
        self.assertEqual([x['status'] for x in r], ['unverified-result', 'unverified-result'])
        self.assertTrue(plan.review_required)

    async def test_cooperative_timeout(self):
        async def adapter(agent):
            await asyncio.sleep(1)
        r = await run_wave(T, self.current, ['engineering'], adapter, self.budget, timeout=0.001)
        self.assertEqual(r, [{'agent': 'engineering', 'status': 'timeout'}])

    async def test_cancellation_suppressed_late_result_rejected(self):
        # Probe B04 (WIR-003): the worker swallows cancellation and returns late.
        async def adapter(agent):
            try:
                await asyncio.sleep(10)
            except asyncio.CancelledError:
                await asyncio.sleep(0.03)
                return self.result(agent)
        r = await run_wave(T, self.current, ['engineering'], adapter, self.budget, timeout=0.005)
        self.assertEqual(r, [{'agent': 'engineering', 'status': 'timeout'}])

    async def test_stale_start_zero_launches(self):
        self.state['generation'] = 3

        async def adapter(agent):
            self.fail('must not dispatch')
        r = await run_wave(T, self.current, ['engineering'], adapter, self.budget, timeout=1)
        self.assertEqual(r, [{'agent': 'engineering', 'status': 'stale-discarded'}])
        self.assertEqual(self.budget.used(), 0)

    async def test_overwide_wave_zero_launches(self):
        async def adapter(agent):
            self.fail('must not dispatch')
        for roles in (['engineering', 'security', 'data', 'architecture'], ['engineering', k.REVIEWER]):
            with self.subTest(roles=roles):
                with self.assertRaises(ValueError):
                    await run_wave(T, self.current, roles, adapter, self.budget, timeout=1)
        self.assertEqual(self.budget.used(), 0)


if __name__ == '__main__':
    unittest.main()
