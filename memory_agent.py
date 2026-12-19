import os
import json
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

# 加载当前目录下的 .env 配置文件
load_dotenv(Path(__file__).with_name(".env"))

api_key = os.getenv("DEEPSEEK_API_KEY")
base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")

if not api_key:
    sys.exit(
        "缺少 DEEPSEEK_API_KEY。请在项目 .env 中增加：\n"
        "DEEPSEEK_API_KEY=你的密钥\n"
        "DEEPSEEK_BASE_URL=https://api.deepseek.com"
    )

# 创建大模型客户端
client = OpenAI(
    api_key=api_key,
    base_url=base_url,
)


# 定义记忆工具
tools = [
    {
        "type": "function",
        "function": {
            "name": "save_my_memory",
            "description": "保存用户明确表达的长期个人信息或偏好",
            "parameters": {
                "type": "object",
                "properties": {
                    "memory_key": {
                        "type": "string",
                        "description": "记忆名称",
                        "enum": [
                            "name",
                            "city",
                            "occupation",
                            "learning",
                            "hobby"
                        ]
                    },
                    "content": {
                        "type": "string",
                        "description": "具体的记忆内容"
                    }
                },
                "required": [
                    "memory_key",
                    "content"
                ],
                "additionalProperties": False
            }
        }
    }
]


# 获取用户输入
question = input("请输入聊天内容：")


# 调用大模型
response = client.chat.completions.create(
    model=os.getenv("DEEPSEEK_MODEL", "deepseek-flash"),

    messages=[
        {
            "role": "system",
            "content": """
            你是一个拥有长期记忆能力的AI助手。

            请遵循以下规则：

            1. 判断用户输入是否包含值得长期记忆的信息。
            2. 如果包含，请调用 save_my_memory 工具。
            3. 每条独立的信息分别调用一次工具。
            4. 普通的提问无需保存。
            5. 不要猜测用户没有明确表达的信息。
            6. 不要保存密码、身份证号、银行卡等敏感信息。
            7. 用户明确要求不要记住的信息不得保存。
            """
        },
        {
            "role": "user",
            "content": question
        }
    ],

    tools=tools,
    tool_choice="auto"
)


# 获取AI返回的消息
message = response.choices[0].message


# 判断是否需要调用工具
if message.tool_calls:

    print("\nAI识别到需要保存的记忆")

    for tool_call in message.tool_calls:

        # 获取工具名称
        function_name = tool_call.function.name

        # 获取工具参数
        arguments = json.loads(
            tool_call.function.arguments
        )

        print("工具名称：", function_name)
        print("记忆名称：", arguments.get("memory_key"))
        print("记忆内容：", arguments.get("content"))
        print("--------------------")

else:

    print("无需保存记忆")
    print("AI回复：", message.content)