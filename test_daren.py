from server import search_daren


# 测试1：查询全部达人（默认最多10条）
result1 = search_daren()

print("==========全部达人==========")

for item in result1:
    print(item)


# 测试2：查询美妆类目的达人
result2 = search_daren(
    category="美妆"
)

print("==========美妆达人==========")

for item in result2:
    print(item)


# 测试3：多条件查询
result3 = search_daren(
    category="美妆",
    platform="抖音",
    min_fans=100000,
    max_fans=500000,
    min_sales=1000000,
    sort_by="sales",
    limit=10
)

print("==========多条件查询==========")

for item in result3:
    print("达人名称：", item["name"])
    print("商品类目：", item["category"])
    print("所属平台：", item["platform"])
    print("粉丝数量：", item["fans"])
    print("销售金额：", item["sales"])
    print("------------------------")