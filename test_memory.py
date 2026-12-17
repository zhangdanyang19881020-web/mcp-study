from server import delete_memory

result = delete_memory(
    memory_key="test_delete",
    confirm=True
)

print(result)