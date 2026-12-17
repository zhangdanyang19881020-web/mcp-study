from database import get_connection

# 获取数据库连接
connection = get_connection()

try:
    # 创建游标
    with connection.cursor(dictionary=True) as cursor:

        # 编写SQL
        sql = "SELECT * FROM mcp_daren"

        # 执行SQL
        cursor.execute(sql)

        # 获取查询结果
        result = cursor.fetchall()

        # 打印结果
        print(result)

finally:
    # 关闭数据库连接
    connection.close()