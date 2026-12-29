"""验证 Probe 的 StreamableHTTP 无状态传输和 lifespan 初始化。"""

from fastapi.testclient import TestClient

from app.main import create_app
from app.mcp.sse import session_manager


def test_probe_streamable_http_stateless() -> None:
    assert session_manager.stateless is True

    with TestClient(create_app()) as client:
        resp = client.post(
            "/mcp/stream/",
            json={
                "jsonrpc": "2.0",
                "id": 1,
                "method": "tools/list",
                "params": {},
            },
            headers={
                "Accept": "application/json, text/event-stream",
                "Content-Type": "application/json",
            },
        )
        assert resp.status_code == 200
        assert "mcp-session-id" not in {k.lower() for k in resp.headers}
        payload = resp.json()
        assert "result" in payload
        tool_names = {tool["name"] for tool in payload["result"]["tools"]}
        assert "search_by_request_id" in tool_names
