import os
import mysql.connector

from dotenv import load_dotenv
from pathlib import Path


# 加载当前目录下的 .env 配置文件
load_dotenv(Path(__file__).with_name(".env"))


# 获取数据库连接
def get_connection():

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        connection_timeout=5
    )

    return connection


# 单独运行当前文件时，测试数据库连接
if __name__ == "__main__":

    connection = get_connection()

    try:
        if connection.is_connected():

            print("MySQL数据库连接成功")

            with connection.cursor() as cursor:

                cursor.execute("SELECT DATABASE()")

                result = cursor.fetchone()

                print("当前数据库：", result[0])

    finally:

        connection.close()

        print("数据库连接已关闭")