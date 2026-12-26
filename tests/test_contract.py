import os
import runpy
import unittest
from pathlib import Path
from unittest.mock import patch

import discord
import keep_alive

ROOT = Path(__file__).resolve().parents[1]


class AppContract(unittest.TestCase):
    def test_health_route_is_alive_without_a_discord_session(self):
        with keep_alive.app.test_client() as client:
            response = client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_data(as_text=True), "I'm alive")

    def test_entrypoint_starts_health_before_connecting_with_configured_token(self):
        calls = []
        with patch.dict(os.environ, {"DISCORD_TOKEN": "fixture"}, clear=True), \
             patch.object(keep_alive, "keep_alive", side_effect=lambda: calls.append("health")), \
             patch.object(discord.Client, "run", autospec=True,
                          side_effect=lambda client, token: calls.append(("discord", token))):
            runpy.run_path(str(ROOT / "main.py"), run_name="__main__")
        self.assertEqual(calls, ["health", ("discord", "fixture")])
