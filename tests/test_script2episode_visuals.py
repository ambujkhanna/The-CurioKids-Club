import os
import tempfile
import unittest

import script2episode


class ScriptToEpisodeVisualTests(unittest.TestCase):
    def test_plant_growth_scene_uses_cues_from_later_dialogue_lines(self):
        script = """TITLE: How Does a Tiny Seed Grow Into a Plant?
---
LEO: How can a tiny seed become a big plant?
MIA: It starts when the seed gets enough water, air, and warmth.
LEO: What happens first?
MIA: The seed coat softens, and a tiny root begins to grow downward.
LEO: What grows next?
MIA: A small shoot pushes upward toward the sunlight.
LEO: Then do leaves appear?
MIA: Yes! The first leaves open and begin making food.
LEO: And does the plant keep growing?
MIA: Yes! Its stem gets stronger and roots spread underground.
MIA: Subscribe to The CurioKids Club for more fun discoveries!
"""
        with tempfile.NamedTemporaryFile("w", suffix=".txt", encoding="utf-8", delete=False) as f:
            f.write(script)
            path = f.name
        try:
            ep, _, _, problems = script2episode.build(path)
        finally:
            os.unlink(path)
        self.assertEqual(problems, [])
        scene = next(x["board"] for x in ep["lines"] if x.get("board", {}).get("type") == "plant_growth")
        self.assertEqual([x["label"] for x in scene["items"]], ["Seed", "Roots", "Shoot", "Leaves", "Plant"])
        self.assertTrue(all("cue_line" in x and "cue" in x for x in scene["items"]))
        self.assertEqual(len({x["cue_line"] for x in scene["items"]}), 5)

    def test_flow_scene_keeps_all_three_cue_driven_steps(self):
        script = """TITLE: How Does a Generator Make Electricity?
---
LEO: How can a generator make electricity?
MIA: A magnet moves near a coil and creates current. A generator uses that current to power a light.
SCENE: {"type":"flow","title":"HOW A GENERATOR WORKS","items":[{"label":"Move a magnet","icon":"🧲","cue":"magnet"},{"label":"Create current","icon":"⚡","cue":"current"},{"label":"Power a light","icon":"💡","cue":"generator"}],"packet":"⚡"}
LEO: Where do we use electricity?
MIA: We use it for lights, computers and helpful machines.
LEO: Can a battery store electricity?
MIA: Yes. A battery can supply current when it is connected in a safe circuit.
LEO: Is electricity always safe?
MIA: No. Never touch outlets or loose wires.
MIA: Ask a grown-up to subscribe to The CurioKids Club for more science!
"""
        with tempfile.NamedTemporaryFile("w", suffix=".txt", encoding="utf-8", delete=False) as f:
            f.write(script)
            path = f.name
        try:
            ep, _, _, problems = script2episode.build(path)
        finally:
            os.unlink(path)
        self.assertEqual(problems, [])
        scene = next(x["board"] for x in ep["lines"] if x.get("board", {}).get("type") == "flow")
        self.assertEqual([x["label"] for x in scene["items"]], ["Move a magnet", "Create current", "Power a light"])
        self.assertEqual([x["cue"] for x in scene["items"]], ["magnet", "current", "generator"])


if __name__ == "__main__":
    unittest.main()
