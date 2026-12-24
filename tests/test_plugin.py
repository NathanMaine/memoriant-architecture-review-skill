"""Install path and documented configuration. Offline and stdlib only."""
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def manifest(name):
    return json.loads((ROOT / ".claude-plugin" / name).read_text())


class Install(unittest.TestCase):
    def test_marketplace_exposes_the_plugin(self):
        market = manifest("marketplace.json")
        self.assertIn("name", market["owner"])
        self.assertEqual(market["plugins"][0]["name"], manifest("plugin.json")["name"])
        self.assertEqual(market["plugins"][0]["source"], "./")

    @unittest.skipUnless(shutil.which("claude"), "claude CLI not installed")
    def test_local_install_loads_skill_and_agent(self):
        with tempfile.TemporaryDirectory() as config:
            env = dict(os.environ, CLAUDE_CONFIG_DIR=config)

            def claude(*args):
                run = subprocess.run(["claude", "plugin", *args], env=env, check=False,
                                     capture_output=True, text=True, timeout=90)
                self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
                return run.stdout

            name = manifest("plugin.json")["name"]
            claude("marketplace", "add", str(ROOT))
            claude("install", f"{name}@{name}")
            details = claude("details", name)
        self.assertRegex(details, r"Skills \(1\)\s+architecture-review")
        self.assertRegex(details, r"Agents \(1\)\s+architecture-review-agent")

    def test_documented_claude_commands(self):
        name = manifest("plugin.json")["name"]
        readme = (ROOT / "README.md").read_text()
        gemini = json.loads((ROOT / "gemini-extension.json").read_text())
        self.assertNotIn("claude mcp add", gemini["install"]["claude_code"])
        self.assertIsNone(re.search(rf"(?m)^claude mcp add {name}", readme))
        self.assertIsNotNone(re.search(rf"(?m)^/plugin marketplace add \S+/{name}$", readme))
        self.assertIsNotNone(re.search(rf"(?m)^/plugin install {name}@{name}$", readme))


class DocumentedConfiguration(unittest.TestCase):
    def test_every_documented_variable_is_used_by_the_plugin(self):
        """A variable no skill or agent mentions cannot have any effect."""
        instructions = "".join(
            p.read_text() for p in [*ROOT.glob("skills/*/SKILL.md"), *ROOT.glob("agents/*.md")])
        for doc in ("README.md", "AGENTS.md", "SECURITY.md"):
            for var in set(re.findall(r"`([A-Z]+(?:_[A-Z]+)+)`", (ROOT / doc).read_text())):
                with self.subTest(doc=doc, variable=var):
                    self.assertIn(var, instructions)


if __name__ == "__main__":
    unittest.main()
