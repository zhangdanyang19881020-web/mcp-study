import asyncio
import json

from memory_client import connect_mcp


async def main():

    # 连接 MCP 服务
    async with connect_mcp() as session:

        # 获取所有 MCP 工具
        result = await session.list_tools()

        # 定义大模型工具列表
        ai_tools = []

        # 遍历所有 MCP 工具
        for tool in result.tools:

            # 转换成大模型支持的格式
            ai_tool = {
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description or "",
                    "parameters": tool.inputSchema
                }
            }

            # 添加到工具列表
            ai_tools.append(ai_tool)

        print("转换成功")

        print("工具数量：", len(ai_tools))

        # 格式化输出
        print(
            json.dumps(
                ai_tools,
                ensure_ascii=False,
                indent=4
            )
        )


if __name__ == "__main__":
    asyncio.run(main())