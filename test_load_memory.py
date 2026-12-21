import asyncio
from memory_client import connect_mcp


# 加载历史记忆
async def load_memory(session):

    # 调用 MCP 记忆列表工具
    result = await session.call_tool(
        "list_memories",
        arguments={
            "limit": 10
        }
    )

    # 判断工具是否执行失败
    if getattr(result, "isError", False):
        raise RuntimeError(f"读取记忆失败：{result.content}")

    # 提取返回的文本内容
    memories = []

    for item in result.content:

        if item.type == "text":
            memories.append(item.text)

    # 将多条记忆合并成一个字符串
    return "\n".join(memories)


async def main():

    # 建立 MCP 连接
    async with connect_mcp() as session:

        # 获取历史记忆
        memory = await load_memory(session)

        print("=" * 50)
        print("当前用户的历史记忆：")
        print("=" * 50)

        print(memory)


if __name__ == "__main__":
    asyncio.run(main())