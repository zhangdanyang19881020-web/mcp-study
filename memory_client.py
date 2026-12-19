import asyncio
import sys

from pathlib import Path
from contextlib import asynccontextmanager

import mcp
from mcp import StdioServerParameters
from mcp.client.stdio import stdio_client


# 获取当前项目目录
BASE_DIR = Path(__file__).resolve().parent


# 配置MCP服务器启动参数
server_params = StdioServerParameters(
    command=sys.executable,
    args=[str(BASE_DIR / "server.py")],
    cwd=str(BASE_DIR)
)


# 创建MCP连接
@asynccontextmanager
async def connect_mcp():

    if hasattr(mcp, "Client"):

        async with mcp.Client(
            stdio_client(server_params)
        ) as client:

            yield client

    else:

        async with stdio_client(server_params) as (
            read,
            write
        ):

            async with mcp.ClientSession(
                read,
                write
            ) as session:

                # 初始化连接
                await session.initialize()

                yield session


# 测试调用MCP工具
async def main():

    async with connect_mcp() as session:

        print("MCP服务器连接成功")

        # 获取所有工具
        result = await session.list_tools()

        print("当前可使用的工具：")

        for tool in result.tools:

            print(tool.name)


# 程序入口
if __name__ == "__main__":
    asyncio.run(main())