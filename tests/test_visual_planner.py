import unittest
from visual_planner import plan_board

def no_icon(_text):
    return None, None

class VisualPlannerTests(unittest.TestCase):
    def test_road_hazards_use_demonstration_scene(self):
        b=plan_board("Heavy rain and roadworks make driving difficult.", "Self-driving cars", no_icon)
        self.assertEqual(b["type"], "road_scene")
        self.assertEqual(b["mode"], "hazards")

    def test_road_users_use_traffic_scene(self):
        b=plan_board("The car detects people, bikes and other cars.", "How cars see the road", no_icon)
        self.assertEqual(b["type"], "road_scene")
        self.assertEqual(b["mode"], "traffic")

    def test_water_cycle_selects_process_visual(self):
        b=plan_board("Water evaporates, then clouds form by condensation.", "The water cycle", no_icon)
        self.assertEqual(b["type"], "water_cycle")

    def test_plant_growth_selects_lifecycle_visual(self):
        b=plan_board("A seed germinates and a shoot grows into a plant.", "How plants grow", no_icon, kids=True)
        self.assertEqual(b["type"], "plant_growth")

    def test_tokenization_selects_token_visual(self):
        b=plan_board("An AI model splits text into tokens.", "How AI reads words", no_icon)
        self.assertEqual(b["type"], "tokens")

    def test_unknown_topic_does_not_force_unrelated_scene(self):
        self.assertIsNone(plan_board("A surprising story about kindness.", "Being kind", no_icon))

if __name__ == "__main__":
    unittest.main()
