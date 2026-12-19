from contextlib import closing
from database import get_connection


def get_user_memory(user_id: int, memory_key: str) -> str:
    """
    根据用户ID和记忆标识查询记忆
    """

    if user_id <= 0:
        return "用户ID不合法"

    memory_key = memory_key.strip()

    if not memory_key:
        return "记忆标识不能为空"

    with closing(get_connection()) as conn:

        with closing(conn.cursor(dictionary=True)) as cursor:

            sql = """
                SELECT
                    id,
                    user_id,
                    memory_key,
                    content
                FROM ai_user_memory
                WHERE user_id = %s
                AND memory_key = %s
                AND is_deleted = 0
                LIMIT 1
            """

            cursor.execute(sql, (user_id, memory_key))

            memory = cursor.fetchone()

            if not memory:
                return "没有找到相关记忆"

            return memory["content"]

def save_user_memory(
    user_id: int,
    memory_key: str,
    content: str
) -> str:
    """
    保存或更新用户的长期记忆
    """

    # 参数校验
    if user_id <= 0:
        return "用户ID不合法"

    memory_key = memory_key.strip()
    content = content.strip()

    if not memory_key:
        return "记忆标识不能为空"

    if len(memory_key) > 100:
        return "记忆标识不能超过100个字符"

    if not content:
        return "记忆内容不能为空"

    # 获取数据库连接
    with closing(get_connection()) as conn:

        with closing(conn.cursor()) as cursor:

            sql = """
                INSERT INTO ai_user_memory
                (
                    user_id,
                    memory_key,
                    content
                )
                VALUES (%s, %s, %s)

                ON DUPLICATE KEY UPDATE
                    content = %s,
                    is_deleted = 0,
                    deleted_time = NULL,
                    updated_time = NOW()
            """

            cursor.execute(sql, (
                user_id,
                memory_key,
                content,
                content
            ))

            conn.commit()

            return f"记忆保存成功：{memory_key}"


def delete_user_memory(
    user_id: int,
    memory_key: str
) -> str:
    """
    逻辑删除指定用户的记忆
    """

    if user_id <= 0:
        return "用户ID不合法"

    memory_key = memory_key.strip()

    if not memory_key:
        return "记忆标识不能为空"

    with closing(get_connection()) as conn:

        with closing(conn.cursor()) as cursor:

            sql = """
                UPDATE ai_user_memory
                SET
                    is_deleted = 1,
                    deleted_time = NOW()
                WHERE user_id = %s
                AND memory_key = %s
                AND is_deleted = 0
            """

            cursor.execute(sql, (user_id, memory_key))

            affected_rows = cursor.rowcount

            conn.commit()

            if affected_rows == 0:
                return "没有找到可删除的记忆"

            return f"记忆删除成功：{memory_key}"


def restore_user_memory(
    user_id: int,
    memory_key: str
) -> str:
    """
    恢复指定用户已删除的记忆
    """

    if user_id <= 0:
        return "用户ID不合法"

    memory_key = memory_key.strip()

    if not memory_key:
        return "记忆标识不能为空"

    with closing(get_connection()) as conn:

        with closing(conn.cursor()) as cursor:

            sql = """
                UPDATE ai_user_memory
                SET
                    is_deleted = 0,
                    deleted_time = NULL
                WHERE user_id = %s
                AND memory_key = %s
                AND is_deleted = 1
            """

            cursor.execute(sql, (user_id, memory_key))

            affected_rows = cursor.rowcount

            conn.commit()

            if affected_rows == 0:
                return "没有找到可恢复的记忆"

            return f"记忆恢复成功：{memory_key}"