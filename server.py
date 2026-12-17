from mcp.server.fastmcp import FastMCP

#创建MCP服务
mcp = FastMCP("my-mcp-server")

#注册一个工具
@mcp.tool()
def add(a: int, b: int) -> int:
    """加法"""
    return a + b

#注册一个工具
@mcp.tool()
def subtract(a: int, b: int) -> int:
    """减法"""
    return a - b

#注册一个工具
@mcp.tool()
def multiply(a: int, b: int) -> int:
    """乘法"""
    return a * b

#注册一个工具
@mcp.tool()
def divide(a: int, b: int) -> float:
    """除法"""
    if b == 0:
        raise ValueError("除数不能为 0")
    return a / b

#启动MCP服务
if __name__ == "__main__":
    mcp.run(transport="stdio")
