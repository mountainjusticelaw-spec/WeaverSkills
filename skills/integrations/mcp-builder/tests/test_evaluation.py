"""Offline regressions for scripts/evaluation.py (added by WeaverSkills on 2026-12-10; see ../CHANGES.md).

Run from the repository root with `python3 -B -m unittest discover -s skills/integrations/mcp-builder/tests`.
The tests start a synthetic stdio MCP server written to a temporary folder and drive the
agent loop with a fake model client: no network, no credentials, no API calls. They skip
when the `mcp` 2.x package is not installed. The `anthropic` package is not needed; a stub
stands in for it when it is absent.
"""
from __future__ import annotations

import importlib.metadata
import importlib.util
import sys
import tempfile
import types
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
try:
    MCP_AVAILABLE = int(importlib.metadata.version("mcp").split(".")[0]) >= 2
except importlib.metadata.PackageNotFoundError:
    MCP_AVAILABLE = False

SERVER = '''
from mcp.server.mcpserver import MCPServer
server = MCPServer("synthetic")

@server.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@server.tool()
def boom() -> str:
    """Always fails."""
    raise ValueError("synthetic failure")

if __name__ == "__main__":
    server.run()
'''


def load_module(name: str, path: Path, injected: dict):
    """Load a script as a module, with `injected` visible in sys.modules only while it loads.

    Only the injected names are restored afterwards: restoring the whole of sys.modules would
    drop the SDK modules imported during the load, and a second copy of anyio imported later
    breaks its exception matching.
    """
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    saved = {key: sys.modules.get(key) for key in injected}
    sys.modules.update(injected)
    try:
        # The package is fingerprinted; loading it must not write __pycache__ inside it.
        with patch.object(sys, "dont_write_bytecode", True):
            spec.loader.exec_module(module)
    finally:
        for key, value in saved.items():
            if value is None:
                sys.modules.pop(key, None)
            else:
                sys.modules[key] = value
    return module


class FakeMessages:
    """Stands in for client.messages: returns scripted responses and records each request."""

    def __init__(self, responses):
        self.responses = list(responses)
        self.requests = []

    def create(self, **kwargs):
        self.requests.append(list(kwargs["messages"]))
        return self.responses.pop(0)


def fake_client(*responses):
    return SimpleNamespace(messages=FakeMessages(responses))


def tool_use(id_, name, input_):
    return SimpleNamespace(type="tool_use", id=id_, name=name, input=input_)


@unittest.skipUnless(MCP_AVAILABLE, "mcp 2.x is not installed (pip install -r scripts/requirements.txt)")
class EvaluationHarnessTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        extra = {}
        try:
            importlib.metadata.version("anthropic")
        except importlib.metadata.PackageNotFoundError:
            extra["anthropic"] = types.ModuleType("anthropic")
            extra["anthropic"].Anthropic = object
        self.connections = load_module("mcp_builder_connections_under_test", SCRIPTS / "connections.py", {})
        extra["connections"] = self.connections
        self.evaluation = load_module("mcp_builder_evaluation_under_test", SCRIPTS / "evaluation.py", extra)
        self.tmp = tempfile.TemporaryDirectory()
        self.server = Path(self.tmp.name) / "synthetic_server.py"
        self.server.write_text(SERVER, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def connection(self):
        return self.connections.create_connection("stdio", command=sys.executable, args=["-B", str(self.server)])

    def test_format_tool_result_serializes_sdk_content_blocks(self):
        from mcp.types import CallToolResult, TextContent

        text, is_error = self.evaluation.format_tool_result(
            CallToolResult(content=[TextContent(type="text", text="5")]))
        self.assertEqual((text, is_error), ("5", False))
        text, is_error = self.evaluation.format_tool_result(
            CallToolResult(content=[TextContent(type="text", text="bad input")], is_error=True))
        self.assertEqual((text, is_error), ("bad input", True))

    async def test_agent_loop_sends_tool_text_to_model(self):
        # Before the fix, json.dumps on the SDK's content blocks raised inside the loop, so the
        # model received "Error executing tool add: Object of type TextContent is not JSON serializable".
        client = fake_client(
            SimpleNamespace(stop_reason="tool_use", content=[tool_use("toolu_1", "add", {"a": 2, "b": 3})]),
            SimpleNamespace(stop_reason="end_turn", content=[SimpleNamespace(type="text", text="<response>5</response>")]),
        )
        async with self.connection() as connection:
            tools = await connection.list_tools()
            await self.evaluation.agent_loop(client, "synthetic-model", "add 2 and 3", tools, connection)
        self.assertEqual(client.messages.requests[1][-1]["content"][0]["content"], "5")

    async def test_agent_loop_returns_tool_text_and_error_flag_for_every_tool_use(self):
        client = fake_client(
            SimpleNamespace(stop_reason="tool_use",
                            content=[tool_use("toolu_1", "add", {"a": 2, "b": 3}), tool_use("toolu_2", "boom", {})]),
            SimpleNamespace(stop_reason="end_turn", content=[SimpleNamespace(type="text", text="<response>5</response>")]),
        )
        async with self.connection() as connection:
            tools = await connection.list_tools()
            text, metrics = await self.evaluation.agent_loop(client, "synthetic-model", "add 2 and 3", tools, connection)

        self.assertEqual(text, "<response>5</response>")
        self.assertEqual({name: m["count"] for name, m in metrics.items()}, {"add": 1, "boom": 1})
        results = client.messages.requests[1][-1]["content"]
        self.assertEqual([r["tool_use_id"] for r in results], ["toolu_1", "toolu_2"])
        self.assertEqual(results[0]["content"], "5")
        self.assertNotIn("is_error", results[0])
        self.assertIs(results[1].get("is_error"), True)
        self.assertNotIn("not JSON serializable", " ".join(r["content"] for r in results))

    async def test_final_turn_without_text_scores_zero_instead_of_crashing(self):
        client = fake_client(SimpleNamespace(stop_reason="end_turn", content=[]))
        async with self.connection() as connection:
            tools = await connection.list_tools()
            result = await self.evaluation.evaluate_single_task(
                client, "synthetic-model", {"question": "q", "answer": "5"}, tools, connection, 0)
        self.assertEqual((result["actual"], result["score"]), (None, 0))

    async def test_model_is_required_on_the_command_line(self):
        # Added 2026-12-24: the old default, claude-3-7-sonnet-20250219, was retired on 2026-02-19,
        # so a run without -m started the server and then failed at the first API call.
        eval_file = Path(self.tmp.name) / "eval.xml"
        eval_file.write_text("<evaluation></evaluation>", encoding="utf-8")
        with patch.object(sys, "argv", ["evaluation.py", "-t", "stdio", "-c", sys.executable, str(eval_file)]), \
                patch.object(self.evaluation, "create_connection") as create, \
                patch("sys.stderr"):
            with self.assertRaises(SystemExit) as raised:
                await self.evaluation.main()
        self.assertEqual(raised.exception.code, 2)
        create.assert_not_called()


if __name__ == "__main__":
    unittest.main()
