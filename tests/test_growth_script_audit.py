import unittest

from pipeline.growth_script_audit import audit_episode


class GrowthScriptAuditTests(unittest.TestCase):
    def test_child_directed_comment_prompt_is_flagged(self):
        report = audit_episode({
            "id": "ep113",
            "title": "Who Discovered Electricity?",
            "lines": [
                {"text": "Mia, who discovered electricity?", "board": {"type": "title"}},
                {"text": "Electricity is a natural kind of energy."},
                {"text": "Lightning shows us electricity in nature."},
                {"text": "Ask a grown-up to subscribe for more science."},
                {"text": "Ask a grown-up to drop a topic in the comment section!"},
            ],
        })
        codes = {item["code"] for item in report["findings"]}
        self.assertIn("CHILD_ENGAGEMENT_PROMPT", codes)
        self.assertIn("FIRST_FRAME_TOPIC", codes)
        self.assertEqual(report["mode"], "advisory")

    def test_clean_parent_facing_script_does_not_flag_comments(self):
        report = audit_episode({
            "id": "pilot",
            "title": "Why Does Rain Fall?",
            "lines": [
                {"text": "Why does rain fall?", "board": {"type": "title"}},
                {"text": "The sun warms water and some changes into water vapour.", "board": {"type": "steps"}},
                {"text": "The vapour cools and forms tiny drops in clouds.", "board": {"type": "steps"}},
                {"text": "When drops join and get heavy, they fall as rain.", "board": {"type": "steps"}},
                {"text": "That is why rain falls from clouds."},
                {"text": "Ask a grown-up to watch another science lesson."},
            ],
        })
        codes = {item["code"] for item in report["findings"]}
        self.assertIn("CHILD_ENGAGEMENT_CLEAR", codes)
        self.assertNotIn("CHILD_ENGAGEMENT_PROMPT", codes)
        self.assertIn("VISUAL_BEATS", codes)


if __name__ == "__main__":
    unittest.main()
