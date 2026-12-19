from memory_service import (
    get_user_memory,
    save_user_memory,
    delete_user_memory,
    restore_user_memory
)


key = "test_mcp_city"

# 测试1：保存两个用户的记忆
print("========== 测试1：保存记忆 ==========")

print(save_user_memory(1001, key, "宁波"))
print(save_user_memory(1002, key, "上海"))

assert get_user_memory(1001, key) == "宁波"
assert get_user_memory(1002, key) == "上海"

print("✅ 保存测试通过")


# 测试2：更新用户1001的记忆
print("========== 测试2：更新记忆 ==========")

print(save_user_memory(1001, key, "杭州"))

assert get_user_memory(1001, key) == "杭州"
assert get_user_memory(1002, key) == "上海"

print("✅ 更新测试通过")


# 测试3：删除用户1001的记忆
print("========== 测试3：删除记忆 ==========")

print(delete_user_memory(1001, key))

assert get_user_memory(1001, key) == "没有找到相关记忆"
assert get_user_memory(1002, key) == "上海"

print("✅ 删除测试通过")


# 测试4：恢复用户1001的记忆
print("========== 测试4：恢复记忆 ==========")

print(restore_user_memory(1001, key))

assert get_user_memory(1001, key) == "杭州"
assert get_user_memory(1002, key) == "上海"

print("✅ 恢复测试通过")


# 测试5：重新保存已删除的记忆
print("========== 测试5：重新保存 ==========")

print(delete_user_memory(1001, key))
print(save_user_memory(1001, key, "北京"))

assert get_user_memory(1001, key) == "北京"
assert get_user_memory(1002, key) == "上海"

print("✅ 重新保存测试通过")

print("🎉 所有测试通过")