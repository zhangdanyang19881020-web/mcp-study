from server import list_memories
import json

# # 查询记忆列表
# result = list_memories()

# 查询个人信息
result = list_memories(category="study")

# 格式化输出
print(json.dumps(
    result,
    ensure_ascii=False,
    indent=4
))