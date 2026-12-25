import argparse


def main():

    # 创建命令行参数解析器
    parser = argparse.ArgumentParser(
        description="AI达人查询工具"
    )

    # 1. 平台
    parser.add_argument(
        "--platform",
        type=str,
        required=True,
        choices=["抖音", "快手", "小红书", "淘宝"],
        help="查询平台"
    )

    # 2. 商品类目
    parser.add_argument(
        "--category",
        type=str,
        default="全部",
        help="商品类目"
    )

    # 3. 最低粉丝数量
    parser.add_argument(
        "--min-fans",
        type=int,
        default=0,
        help="最低粉丝数量"
    )

    # 4. 最低销售额
    parser.add_argument(
        "--min-sales",
        type=float,
        default=0.0,
        help="最低销售额"
    )

    # 5. 排序方式
    parser.add_argument(
        "--sort",
        type=str,
        choices=["sales", "fans"],
        default="sales",
        help="排序方式"
    )

    # 6. 返回数量
    parser.add_argument(
        "--limit",
        type=int,
        default=10,
        help="返回数据条数"
    )

    # 解析所有命令行参数
    args = parser.parse_args()

    # 业务参数校验
    if args.min_fans < 0:
        parser.error("粉丝数量不能小于0")

    if args.min_sales < 0:
        parser.error("销售额不能小于0")

    if not 1 <= args.limit <= 100:
        parser.error("返回数量必须在1到100之间")

    # 打印参数对象
    print(args)

    # 打印查询条件
    print("========== 达人查询条件 ==========")
    print(f"查询平台：{args.platform}")
    print(f"商品类目：{args.category}")
    print(f"最低粉丝数：{args.min_fans}")
    print(f"最低销售额：{args.min_sales:g}")
    print(f"排序方式：{args.sort}")
    print(f"返回数量：{args.limit}")
    print("================================")


if __name__ == "__main__":
    main()