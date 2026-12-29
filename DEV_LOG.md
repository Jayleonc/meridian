# Meridian Development Log

## 2026-12-29
* **SDK 升级**: `mcp` 1.x → `>=2.4.1,<3`（nexus/atlas/probe/lens），支持 MCP `2026-07-28` 无状态协议。
    * `FastMCP` → `MCPServer`（`mcp.server.mcpserver`），`_mcp_server` → `_lowlevel_server`，stdio 入口 `run_async()` → `run_stdio_async()`。
    * SDK v2 用 `httpx2` 取代 `httpx`，lens 显式补充 `httpx` 依赖。
    * nexus 测试改用公开 API `mcp.call_tool()`（返回 `CallToolResult`）。
* **scripts/agent_cli.py**: 去掉 `initialize` 握手与 `mcp-session-id`，每个请求在 `params._meta` 携带 `io.modelcontextprotocol/protocolVersion`（必填）、`clientCapabilities`（必填）、`clientInfo`（建议），并带 `Mcp-Method` / `Mcp-Name` 请求头。服务端同时仍兼容旧版 `initialize` 客户端。

## 2026-06-08
* **Feature Removal**: 完全移除了之前引入的演示模式（Demo Mode）和密码访问门禁。
    * 删除了 `LoginPage.tsx` 及所有的前端身份验证、拦截和页面重定向逻辑。
    * 清除了后端 (Nexus) 的 `_demo_blocks_request` 路由限制和 `DemoSettings` 读取。
    * 移除了演示专用的受限数据面板和禁用组件。
    * 项目重新回归对所有开发人员和环境完全开放的状态（移除提交 `47dda6f`）。
