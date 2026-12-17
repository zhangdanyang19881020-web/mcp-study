from server import search_memory
import json


# 测试1：搜索Python
result = search_memory(keyword="Python")

print("========== 搜索Python ==========")

print(json.dumps(
    result,
    ensure_ascii=False,
    indent=4
))


# 测试2：搜索AI
result = search_memory(keyword="AI")

print("========== 搜索AI ==========")

print(json.dumps(
    result,
    ensure_ascii=False,
    indent=4
))


# 测试3：搜索学习分类中的AI
result = search_memory(
    keyword="AI",
    category="study"
)

print("========== 搜索AI学习记录 ==========")

print(json.dumps(
    result,
    ensure_ascii=False,
    indent=4
))


# 测试4：搜索不存在的内容
result = search_memory(
    keyword="不存在的测试记录XYZ"
)

print("========== 搜索不存在的记忆 ==========")

print(result)