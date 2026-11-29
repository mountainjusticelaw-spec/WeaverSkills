"""Offline MCP adapter regressions; run with the mcp-builder requirements installed.

The repository's standard-library-only suite skips these SDK integration tests
when MCP 2.x / Anthropic are absent. Explicit SDK runs use HTTP MockTransport,
synthetic messages, no credentials and no provider or server requests.
"""
from __future__ import annotations

import asyncio
import importlib.metadata
import importlib.util
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "skills/integrations/mcp-builder/scripts"
try:
    SDK_AVAILABLE = int(importlib.metadata.version("mcp").split(".")[0]) >= 2
    importlib.metadata.version("anthropic")
except importlib.metadata.PackageNotFoundError:
    SDK_AVAILABLE = False


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    # Package contents are fingerprinted; loading a test subject must not add
    # __pycache__ files inside the distributed package.
    with patch.object(sys, "dont_write_bytecode", True):
        spec.loader.exec_module(module)
    return module


@unittest.skipUnless(SDK_AVAILABLE, "install mcp-builder requirements for offline SDK tests")
class MCPBuilderTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        import httpx2

        self.httpx = httpx2
        self.connections = load_module("mcp_builder_connections_test", PACKAGE / "connections.py")
        self.requests = []
        self.clients = []
        self.calls_started = asyncio.Event()
        self.fail_initialize = False
        self.block_call = False

    async def respond(self, request):
        self.requests.append(request)
        if request.method in {"GET", "DELETE"}:
            return self.httpx.Response(405 if request.method == "GET" else 200)
        body = json.loads(request.content)
        method = body["method"]
        if "id" not in body:
            return self.httpx.Response(202)
        if method == "initialize":
            if self.fail_initialize:
                return self.httpx.Response(200, json={"jsonrpc": "2.0", "id": body["id"],
                                                     "error": {"code": -32000, "message": "synthetic failure"}})
            result = {"protocolVersion": body["params"]["protocolVersion"],
                      "serverInfo": {"name": "synthetic", "version": "1"},
                      "capabilities": {"tools": {}}}
        elif method == "tools/list":
            result = {"tools": [{"name": "echo", "description": "Synthetic echo",
                                   "inputSchema": {"type": "object", "properties": {"value": {"type": "string"}}}}]}
        elif method == "tools/call":
            self.calls_started.set()
            if self.block_call:
                await asyncio.Event().wait()
            result = {"content": [{"type": "text", "text": body["params"]["arguments"]["value"]}],
                      "isError": False}
        else:
            self.fail(f"Unexpected offline request: {method}")
        return self.httpx.Response(200, json={"jsonrpc": "2.0", "id": body["id"], "result": result},
                                   headers={"Mcp-Session-Id": "synthetic-session"})

    def client_factory(self, headers):
        client = self.httpx.AsyncClient(headers=headers, transport=self.httpx.MockTransport(self.respond))
        self.clients.append(client)
        return client

    def connection(self):
        return self.connections.create_connection("http", url="http://synthetic.invalid/mcp",
                                                  headers={"X-Synthetic-Identity": "fixture"})

    async def test_http_roundtrip_headers_and_client_cleanup(self):
        with patch.object(self.connections, "create_mcp_http_client", self.client_factory):
            async with self.connection() as connection:
                tools = await connection.list_tools()
                self.assertEqual(tools[0]["name"], "echo")
                self.assertEqual(tools[0]["input_schema"]["type"], "object")
                content = await connection.call_tool("echo", {"value": "synthetic"})
                self.assertEqual(content[0].text, "synthetic")
                self.assertFalse(self.clients[0].is_closed)
            self.assertTrue(self.clients[0].is_closed)
        self.assertTrue(all(r.headers.get("X-Synthetic-Identity") == "fixture" for r in self.requests))
        self.assertTrue(any(r.method == "DELETE" for r in self.requests))

    async def test_initialization_failure_closes_http_client(self):
        from mcp.shared.exceptions import MCPError

        self.fail_initialize = True
        with patch.object(self.connections, "create_mcp_http_client", self.client_factory):
            with self.assertRaises(MCPError):
                async with self.connection():
                    self.fail("failed initialization must not enter the caller body")
        self.assertTrue(self.clients[0].is_closed)

    async def test_cancellation_closes_http_client(self):
        self.block_call = True

        async def operation():
            async with self.connection() as connection:
                await connection.call_tool("echo", {"value": "synthetic"})

        with patch.object(self.connections, "create_mcp_http_client", self.client_factory):
            task = asyncio.create_task(operation())
            await asyncio.wait_for(self.calls_started.wait(), timeout=3)
            task.cancel()
            with self.assertRaises(asyncio.CancelledError):
                await task
        self.assertTrue(self.clients[0].is_closed)

    async def test_sdk_http_factory_keeps_transport_timeouts(self):
        async with self.connections.create_mcp_http_client(headers={"X-Synthetic-Identity": "fixture"}) as client:
            self.assertEqual(client.headers["X-Synthetic-Identity"], "fixture")
            self.assertEqual(client.timeout.connect, 30)
            self.assertEqual(client.timeout.write, 30)
            self.assertEqual(client.timeout.pool, 30)
            self.assertEqual(client.timeout.read, 300)
        self.assertTrue(client.is_closed)

    async def test_unchanged_stdio_and_sse_factories(self):
        with patch.object(self.connections, "stdio_client", return_value="stdio context") as stdio:
            connection = self.connections.create_connection("stdio", command="synthetic", args=["fixture"])
            self.assertEqual(connection._create_context(), "stdio context")
            params = stdio.call_args.args[0]
            self.assertEqual((params.command, params.args), ("synthetic", ["fixture"]))
        with patch.object(self.connections, "sse_client", return_value="sse context") as sse:
            connection = self.connections.create_connection("sse", url="http://synthetic.invalid/sse",
                                                              headers={"X-Synthetic-Identity": "fixture"})
            self.assertEqual(connection._create_context(), "sse context")
            self.assertEqual(sse.call_args.kwargs["headers"], {"X-Synthetic-Identity": "fixture"})

    async def test_actual_evaluation_module_mocked_tool_roundtrip(self):
        from anthropic import Anthropic

        with patch.dict(sys.modules, {"connections": self.connections}):
            evaluation = load_module("mcp_builder_evaluation_test", PACKAGE / "evaluation.py")
        model_requests = []

        def model_response(request):
            model_requests.append(json.loads(request.content))
            first = len(model_requests) == 1
            content = ([{"type": "tool_use", "id": "toolu_synthetic", "name": "echo", "input": {"value": "fixture"}}]
                       if first else [{"type": "text", "text": "<response>fixture</response>"}])
            return self.httpx.Response(200, json={"id": "msg_synthetic", "type": "message", "role": "assistant",
                                                 "model": "synthetic-model", "content": content,
                                                 "stop_reason": "tool_use" if first else "end_turn", "stop_sequence": None,
                                                 "usage": {"input_tokens": 1, "output_tokens": 1}})

        with self.httpx.Client(transport=self.httpx.MockTransport(model_response)) as http:
            with Anthropic(api_key="synthetic-not-a-key", base_url="http://synthetic.invalid",
                           http_client=http, max_retries=0) as client:
                with patch.object(self.connections, "create_mcp_http_client", self.client_factory):
                    async with self.connection() as connection:
                        value, metrics = await evaluation.agent_loop(client, "synthetic-model", "echo fixture",
                                                                     await connection.list_tools(), connection)
        self.assertEqual(value, "<response>fixture</response>")
        self.assertEqual(metrics["echo"]["count"], 1)
        self.assertEqual(len(model_requests), 2)
        tool_result = model_requests[1]["messages"][-1]["content"][0]
        self.assertEqual(tool_result["tool_use_id"], "toolu_synthetic")
        self.assertTrue(self.clients[0].is_closed)


if __name__ == "__main__":
    unittest.main()
