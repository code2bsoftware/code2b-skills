import os
import unittest

from shop.ratelimit import allow_request

RUN = os.environ.get("RUN_REDIS_TESTS") == "1"


def load_test_env():
    with open(os.path.join(os.path.dirname(__file__), "..", "config", "test.env")) as fh:
        for line in fh:
            if "=" in line and not line.startswith("#"):
                key, value = line.strip().split("=", 1)
                os.environ.setdefault(key, value)


@unittest.skipUnless(RUN, "Redis integration tests need RUN_REDIS_TESTS=1 and config/test.env")
class AllowRequestTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        load_test_env()

    def test_allows_up_to_limit(self):
        self.assertTrue(allow_request("c-test-1", 2))
        self.assertTrue(allow_request("c-test-1", 2))
        self.assertFalse(allow_request("c-test-1", 2))


if __name__ == "__main__":
    unittest.main()
