from mcp.server.fastmcp import FastMCP

from database import get_connection
from contextlib import closing

mcp = FastMCP("ecommerce-mcp")

SORT_COLUMNS = {"id", "name", "category", "platform", "fans", "sales"}


@mcp.tool()
def search_daren(
    category: str | None = None,
    platform: str | None = None,
    min_fans: int | None = None,
    max_fans: int | None = None,
    min_sales: int | None = None,
    sort_by: str = "id",
    limit: int = 10,
) -> list[dict]:
    """按类目、平台、粉丝数和销售额查询达人。

    Args:
        category: 商品类目，例如美妆或服装
        platform: 所属平台，例如抖音
        min_fans: 最低粉丝数量
        max_fans: 最高粉丝数量
        min_sales: 最低销售金额
        sort_by: 排序字段，可选 id、name、category、platform、fans、sales
        limit: 返回条数，默认 10
    """
    if sort_by not in SORT_COLUMNS:
        raise ValueError(f"不支持的排序字段: {sort_by}")

    limit = max(1, min(int(limit), 100))
    sql = """
        SELECT id, name, category, platform, fans, sales
        FROM mcp_daren
        WHERE 1 = 1
    """
    params: list[object] = []

    if category:
        sql += " AND category = %s"
        params.append(category)
    if platform:
        sql += " AND platform = %s"
        params.append(platform)
    if min_fans is not None:
        sql += " AND fans >= %s"
        params.append(min_fans)
    if max_fans is not None:
        sql += " AND fans <= %s"
        params.append(max_fans)
    if min_sales is not None:
        sql += " AND sales >= %s"
        params.append(min_sales)

    sql += f" ORDER BY {sort_by} DESC LIMIT %s"
    params.append(limit)

    connection = get_connection()
    try:
        with connection.cursor(dictionary=True) as cursor:
            cursor.execute(sql, params)
            return list(cursor.fetchall())
    finally:
        connection.close()

@mcp.tool()
def save_memory(
    memory_key: str,
    content: str,
    category: str = "general"
) -> str:
    """
    保存或更新用户的长期记忆。

    当用户明确要求记住某件事情、
    保存学习进度、保存个人偏好时调用。

    参数：
    memory_key: 记忆唯一标识，例如 study_mcp
    content: 需要保存的记忆内容
    category: 记忆分类，例如 study、personal、project
    """

    # 校验参数
    memory_key = memory_key.strip()
    content = content.strip()
    category = category.strip() or "general"

    if not memory_key or not content:
        return "记忆标识和记忆内容不能为空"

    if len(memory_key) > 100 or len(category) > 50:
        return "记忆标识或分类长度超出限制"

    # 编写SQL
    sql = """
        INSERT INTO ai_memory
        (memory_key, content, category)
        VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE
            content = %s,
            category = %s,
              is_deleted = 0,
        deleted_time = NULL
    """

    # 连接数据库，使用结束后自动关闭
    with closing(get_connection()) as conn:
        with closing(conn.cursor()) as cursor:

            # 执行SQL
            cursor.execute(sql, (
                memory_key,
                content,
                category,
                content,
                category
            ))

            # 提交事务
            conn.commit()

    return f"记忆保存成功：{memory_key}"

@mcp.tool()
def get_memory(memory_key: str) -> str:
    """
    根据记忆标识查询用户的长期记忆。

    当用户询问之前保存的信息、
    学习进度、个人偏好时调用。

    参数：
    memory_key: 记忆唯一标识，例如 study_mcp
    """

    sql = """
        SELECT content
        FROM ai_memory
        WHERE memory_key = %s
        AND is_deleted = 0
    """

    with closing(get_connection()) as conn:
        with closing(conn.cursor(dictionary=True)) as cursor:

            # 执行查询
            cursor.execute(sql, (memory_key,))

            # 获取一条数据
            result = cursor.fetchone()

            # 判断是否存在
            if result is None:
                return "没有找到相关记忆"

            # 返回记忆内容
            return result["content"]

            

@mcp.tool()
def list_memories(
    category: str = "",
    limit: int = 20
) -> list[dict]:
    """
    查询用户的长期记忆列表。

    当用户询问之前保存了哪些信息、
    学习进度、个人资料、项目记录时调用。

    支持按照分类查询，默认按照更新时间倒序排列。

    参数：
    category: 记忆分类，可选
    limit: 返回的数据数量，默认20条，最多100条
    """

    # 限制查询数量
    limit = max(1, min(limit, 100))

    # 去除分类前后的空格
    category = category.strip()

    # 基础SQL
    sql = """
        SELECT
            id,
            memory_key,
            content,
            category,
            DATE_FORMAT(
                update_time,
                '%Y-%m-%d %H:%i:%S'
            ) AS update_time
        FROM ai_memory
        WHERE is_deleted = 0
    """

    # 存储SQL参数
    params = []

    # 判断是否需要按照分类查询
    if category:
        sql += " AND category = %s"
        params.append(category)

    # 根据更新时间倒序排列
    sql += " ORDER BY update_time DESC, id DESC"

    # 限制返回数量
    sql += " LIMIT %s"
    params.append(limit)

    # 连接数据库
    with closing(get_connection()) as conn:
        with closing(conn.cursor(dictionary=True)) as cursor:

            # 执行SQL
            cursor.execute(sql, tuple(params))

            # 获取全部查询结果
            result = cursor.fetchall()

            return result


@mcp.tool()
def search_memory(
    keyword: str,
    category: str = "",
    limit: int = 10
) -> list[dict]:
    """
    根据关键词搜索用户的长期记忆。

    当用户询问过去的学习经历、个人信息、
    历史项目、技术经验等内容时调用。

    支持搜索记忆标识和记忆内容。

    参数：
    keyword: 搜索关键词，必填
    category: 记忆分类，可选
    limit: 返回数量，默认10条，最多50条
    """

    # 去除关键词和分类前后的空格
    keyword = keyword.strip()
    category = category.strip()

    # 判断关键词是否为空
    if not keyword:
        return []

    # 限制查询数量
    limit = max(1, min(limit, 50))

    # 基础SQL
    sql = """
        SELECT
            id,
            memory_key,
            content,
            category,
            DATE_FORMAT(
                update_time,
                '%Y-%m-%d %H:%i:%S'
            ) AS update_time
        FROM ai_memory
     WHERE is_deleted = 0
AND (
    LOCATE(%s, memory_key) > 0
    OR LOCATE(%s, content) > 0
)
    """

    # 搜索参数
    params = [keyword, keyword]

    # 动态添加分类条件
    if category:
        sql += " AND category = %s"
        params.append(category)

    # 按照更新时间倒序排列
    sql += " ORDER BY update_time DESC, id DESC"

    # 限制返回数量
    sql += " LIMIT %s"
    params.append(limit)

    # 连接数据库
    with closing(get_connection()) as conn:
        with closing(conn.cursor(dictionary=True)) as cursor:

            # 执行SQL
            cursor.execute(sql, tuple(params))

            # 获取查询结果
            result = cursor.fetchall()

            return result


@mcp.tool()
def delete_memory(
    memory_key: str,
    confirm: bool = False
) -> str:
    """
    根据记忆唯一标识逻辑删除一条记忆。

    删除前必须先查询并展示记忆内容，
    等待用户明确确认后才能执行删除。

    参数：
    memory_key: 记忆唯一标识
    confirm: 是否确认删除，默认False
    """

    # 去除前后空格
    memory_key = memory_key.strip()

    # 校验参数
    if not memory_key:
        return "记忆标识不能为空"

    with closing(get_connection()) as conn:
        with closing(conn.cursor(dictionary=True)) as cursor:

            # 查询需要删除的记录
            query_sql = """
                SELECT id, memory_key, content
                FROM ai_memory
                WHERE memory_key = %s
                AND is_deleted = 0
            """

            cursor.execute(query_sql, (memory_key,))

            result = cursor.fetchone()

            # 判断记录是否存在
            if result is None:
                return "记忆不存在或已经被删除"

            # 未确认时，只返回预览信息
            if not confirm:
                return (
                    f"准备删除以下记忆：\n"
                    f"记忆标识：{result['memory_key']}\n"
                    f"记忆内容：{result['content']}\n"
                    f"请确认是否删除"
                )

            # 执行逻辑删除
            update_sql = """
                UPDATE ai_memory
                SET is_deleted = 1,
                    deleted_time = NOW()
                WHERE id = %s
                AND is_deleted = 0
            """

            cursor.execute(update_sql, (result["id"],))

            # 获取受影响的行数
            affected_rows = cursor.rowcount

            # 提交事务
            conn.commit()

            if affected_rows == 0:
                return "未删除任何记忆"

            return f"记忆删除成功：{memory_key}"


@mcp.tool()
def restore_memory(
    memory_key: str,
    confirm: bool = False
) -> str:
    """
    恢复一条已经被逻辑删除的AI长期记忆。

    memory_key: 记忆标识
    confirm: 是否确认恢复，默认只预览
    """

    memory_key = memory_key.strip()

    if not memory_key:
        return "记忆标识不能为空"

    with closing(get_connection()) as conn:
        with closing(conn.cursor(dictionary=True)) as cursor:

            # 第一步：查询已经删除的记忆
            sql = """
                SELECT id, memory_key, content, deleted_time
                FROM ai_memory
                WHERE memory_key = %s
                AND is_deleted = 1
                LIMIT 1
            """

            cursor.execute(sql, (memory_key,))

            memory = cursor.fetchone()

            # 第二步：判断记忆是否存在
            if not memory:
                return "没有找到已删除的记忆"

            # 第三步：未确认时，只展示预览
            if not confirm:
                return (
                    f"即将恢复以下记忆：\n"
                    f"记忆标识：{memory['memory_key']}\n"
                    f"记忆内容：{memory['content']}\n"
                    f"删除时间：{memory['deleted_time']}\n"
                    f"请确认是否恢复"
                )

            # 第四步：执行恢复操作
            update_sql = """
                UPDATE ai_memory
                SET is_deleted = 0,
                    deleted_time = NULL
                WHERE id = %s
                AND is_deleted = 1
            """

            cursor.execute(update_sql, (memory["id"],))

            affected_rows = cursor.rowcount

            # 第五步：提交事务
            conn.commit()

            if affected_rows == 0:
                return "未恢复任何记忆"

            return f"记忆恢复成功：{memory_key}"
            

if __name__ == "__main__":
    mcp.run(transport="stdio")
