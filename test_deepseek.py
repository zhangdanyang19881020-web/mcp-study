import os
from dotenv import load_dotenv
from openai import OpenAI

# 加载环境变量，优先使用当前项目的配置
load_dotenv(override=True)

# 获取配置
api_key = os.getenv("DEEPSEEK_API_KEY")
base_url = os.getenv("DEEPSEEK_BASE_URL")
model = os.getenv("DEEPSEEK_MODEL", "deepseek-flash")

if not api_key or not base_url:
    raise ValueError("请检查 .env 配置")

# 创建大模型客户端
client = OpenAI(
    api_key=api_key,
    base_url=base_url
)

try:
    # 获取可用模型
    models = client.models.list()

    print("API认证成功")

    for item in models.data:
        print("可用模型：", item.id)

    # 测试聊天功能
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": "你好，请简单介绍一下自己"
            }
        ]
    )

    print("AI回答：", response.choices[0].message.content)

except Exception as e:
    print("发生错误：", e)