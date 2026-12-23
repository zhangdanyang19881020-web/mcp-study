from pathlib import Path

# 项目根目录
BASE_DIR = Path(__file__).resolve().parent

# 所有技能的存放目录
SKILLS_DIR = BASE_DIR / ".claude" / "skills"


# 根据技能名称加载技能
def load_skill(skill_name: str) -> str:

    # 拼接技能文件路径
    skill_path = SKILLS_DIR / skill_name / "SKILL.md"

    # 判断文件是否存在
    if not skill_path.is_file():
        raise FileNotFoundError(
            f"技能不存在：{skill_name}"
        )

    # 读取技能内容
    content = skill_path.read_text(
        encoding="utf-8"
    )

    # 返回技能内容
    return content


# 程序入口
if __name__ == "__main__":

    try:

        skill = load_skill("daren-recommend")

        print("技能加载成功")

        print(skill)

    except FileNotFoundError as e:

        print("加载失败：", e)