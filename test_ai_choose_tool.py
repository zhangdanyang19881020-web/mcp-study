import asyncio
import json
import os

from dotenv import load_dotenv
from openai import AsyncOpenAI
from memory_client import connect_mcp

# 加载环境变量
load_dotenv(override=True)

# 创建大模型客户端
client = AsyncOpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL")
)

# 获取模型名称
MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-flash")


# 获取并转换 MCP 工具
async def get_ai_tools(session):

    result = await session.list_tools()

    ai_tools = []

    for tool in result.tools:

        ai_tools.append({
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description or "",
                "parameters": tool.inputSchema
            }
        })

    return ai_tools


# 主函数
async def main():

    # 连接 MCP 服务
    async with connect_mcp() as session:

        # 获取工具列表
        ai_tools = await get_ai_tools(session)

        print("MCP工具加载成功")

        # 打印所有工具名称
        for tool in ai_tools:
            print("工具名称：", tool["function"]["name"])

        print("\n欢迎使用AI助手")
        print("输入 exit 退出程序")

        while True:

            question = input("\n你：").strip()

            if question.lower() == "exit":
                break

            if not question:
                continue

            try:

                # 调用大模型
                response = await client.chat.completions.create(
                    model=MODEL,
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "你是一个智能助手。"
                                "请根据用户的问题选择合适的工具。"
                                "当用户明确要求记住某件事情时，"
                                "请选择save_memory工具。"
                                "如果无需使用工具，直接回答。"
                                "工具尚未执行时，不要声称操作成功。"
                            )
                        },
                        {
                            "role": "user",
                            "content": question
                        }
                    ],
                    tools=ai_tools,
                    tool_choice="auto"
                )

               # 获取大模型返回的消息
                message = response.choices[0].message

                print("\n========== AI 决策结果 ==========")

                # 判断是否需要调用工具
                if message.tool_calls:

                    print("AI 决定调用工具")

                    # 遍历所有需要调用的工具
                    for tool_call in message.tool_calls:

                        # 获取工具名称
                        tool_name = tool_call.function.name

                        # 获取工具参数
                        arguments = json.loads(
                            tool_call.function.arguments or "{}"
                        )

                        # 获取本次调用的唯一ID
                        tool_call_id = tool_call.id

                        print("工具名称：", tool_name)
                        print("工具参数：", arguments)
                        print("调用ID：", tool_call_id)

                else:

                    print("AI 决定直接回答")
                    print("回答内容：", message.content)

            except Exception as e:
                print("发生错误：", e)


if __name__ == "__main__":
    asyncio.run(main())