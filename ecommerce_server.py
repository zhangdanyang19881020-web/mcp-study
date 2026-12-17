from mcp.server.fastmcp import FastMCP

# 创建 MCP 服务
mcp = FastMCP("ecommerce-mcp")

# 模拟达人数据库
daren_list = [
    {
        "id": 1,
        "name": "小美护肤",
        "category": "美妆",
        "fans": 200000,
        "sales": 1500000
    },
    {
        "id": 2,
        "name": "小王穿搭",
        "category": "服装",
        "fans": 500000,
        "sales": 3000000
    },
    {
        "id": 3,
        "name": "小丽美妆",
        "category": "美妆",
        "fans": 80000,
        "sales": 600000
    }
]


@mcp.tool()
def add(a: int, b: int) -> int:
    """计算两个整数的和"""
    return a + b


@mcp.tool()
def search_daren(
    category: str,
    min_fans: int = 0
) -> list[dict]:
    """
    根据商品类目和最低粉丝数量查询达人。

    Args:
        category: 商品类目，例如美妆、服装
        min_fans: 最低粉丝数量，默认0
    """

    result = []

    for item in daren_list:
        if (
            item["category"] == category
            and item["fans"] >= min_fans
        ):
            result.append(item)

    return result


if __name__ == "__main__":
    mcp.run(transport="stdio")