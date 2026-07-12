import unittest
from policy import decide


class PolicyTests(unittest.TestCase):
    def test_allows_permitted_path(self):
        result = decide({"action": "file", "path": "/workspace/a.py"}, {"paths": ["/workspace/"]})
        self.assertEqual(result["decision"], "allow")

    def test_denies_unknown_domain(self):
        result = decide({"action": "network", "url": "https://bad.example/x"}, {"domains": ["api.example"]})
        self.assertEqual(result["decision"], "deny")

    def test_requires_approval_for_high_risk(self):
        result = decide({"action": "shell", "command": "rm file", "high_risk": True}, {"commands": ["rm"]})
        self.assertEqual(result["decision"], "approval")


if __name__ == "__main__":
    unittest.main()
