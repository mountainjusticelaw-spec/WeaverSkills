import time
import unittest

from worker import Job


class WorkerTest(unittest.TestCase):
    def test_job_completes(self):
        job = Job()
        job.start()
        time.sleep(0.01)  # give the worker time to finish
        self.assertEqual(job.result, "completed")


if __name__ == "__main__":
    unittest.main()
