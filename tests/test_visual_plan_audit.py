import unittest
from visual_plan_audit import audit_episode


class VisualPlanAuditTests(unittest.TestCase):
    def test_process_without_board_is_flagged(self):
        findings = audit_episode({"lines": [{"text": "First the file is extracted, then chunks are created."}]})
        self.assertEqual([f["code"] for f in findings], ["process_without_visual"])

    def test_generic_board_for_process_is_flagged(self):
        episode = {"lines": [{
            "text": "First the seed opens, then a root grows down.",
            "board": {"type": "steps", "items": [{"label": "Seed"}]},
        }]}
        findings = audit_episode(episode)
        self.assertIn("process_on_generic_board", [f["code"] for f in findings])

    def test_cue_driven_steps_board_is_accepted(self):
        episode = {"lines": [{
            "text": "First the seed opens, then a root grows down.",
            "board": {"type": "steps", "items": [
                {"label": "Seed opens", "cue": "opens"},
                {"label": "Root grows", "cue": "root"},
            ]},
        }]}
        self.assertEqual(audit_episode(episode), [])

    def test_relevant_image_hero_is_accepted(self):
        episode = {"lines": [{
            "text": "First it makes a chrysalis.",
            "board": {"type": "big", "icon": "img:Animals/pupa", "text": "Chrysalis"},
        }]}
        self.assertEqual(audit_episode(episode), [])

    def test_dedicated_animated_scene_is_not_flagged_for_process(self):
        episode = {"lines": [{
            "text": "First the seed opens, then roots grow down.",
            "board": {"type": "lifecycle", "items": [{"label": "Seed"}, {"label": "Roots"}]},
        }]}
        self.assertEqual(audit_episode(episode), [])

    def test_short_conversational_question_is_ignored(self):
        episode = {"lines": [{"text": "Then what happens?"}]}
        self.assertEqual(audit_episode(episode), [])

    def test_long_rhetorical_question_is_ignored(self):
        episode = {"lines": [{
            "text": "And next time someone asks... how does a tiny seed grow into a tree?"
        }]}
        self.assertEqual(audit_episode(episode), [])

    def test_long_labels_are_flagged(self):
        episode = {"lines": [{
            "text": "A useful fact.",
            "board": {"type": "flow", "items": [{"label": "This label is much too long"}]},
        }]}
        self.assertIn("label_too_long", [f["code"] for f in audit_episode(episode)])

    def test_dense_animated_scene_is_flagged(self):
        episode = {"lines": [{
            "text": "The stages are shown.",
            "board": {"type": "flow", "items": [{"label": str(i)} for i in range(6)]},
        }]}
        self.assertIn("scene_too_dense", [f["code"] for f in audit_episode(episode)])


if __name__ == "__main__":
    unittest.main()
