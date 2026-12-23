import unittest
from scene_planner import estimate_seconds, plan_scenes

class TestScenePlanner(unittest.TestCase):
    def test_estimate(self):
        self.assertEqual(estimate_seconds(" ".join(["word"] * 150)), 60.0)
        self.assertEqual(estimate_seconds(""), 0.0)
    def test_scenes_rotate_visuals(self):
        scenes = plan_scenes("First idea here.\nSecond idea here.")
        self.assertEqual(len(scenes), 2)
        self.assertNotEqual(scenes[0]["visual"], scenes[1]["visual"])
    def test_long_scene_warns(self):
        scenes = plan_scenes(" ".join(["word"] * 60))  # 24s at 150 wpm
        self.assertIn("too long", scenes[0]["warning"])
    def test_blank_lines_ignored(self):
        self.assertEqual(len(plan_scenes("\n\nOnly one.\n\n")), 1)

if __name__ == "__main__":
    unittest.main()
