def main():
    # 用于记录最高等级和对应的训练家
    highest_level = -1
    winner_name = ""

    # 用于存储所有 Pakuri 品种（使用集合 set 来自动去重）
    pakuri_species = set()

    # 打开并读取 contest.txt 文件
    with open("contest.txt", "r") as file:
        for line in file:
            # 去除每行首尾的空白字符和换行符
            line = line.strip()
            if not line:
                continue

            # 每一行的格式如: Trainer A,Catercake-10,Metashell-15
            parts = line.split(",")
            trainer = parts[0]  # 第一个元素是训练家名字

            # 遍历后面的每一个 Pakuri（形如 Catercake-10）
            for item in parts[1:]:
                # 将名称和等级用 '-' 拆分
                species, level_str = item.split("-")
                level = int(level_str)

                # 任务 1 检查：更新最高等级及获胜者
                if level > highest_level:
                    highest_level = level
                    winner_name = trainer

                # 任务 2 检查：收集品种名称
                pakuri_species.add(species)

    # 将获胜者写入 winner.txt
    with open("winner.txt", "w") as winner_file:
        winner_file.write(winner_name)

    # 将品种进行字母排序（sorted 会返回一个排序好的列表）
    sorted_species = sorted(pakuri_species)

    # 将排序后的品种逐行写入 pakuri.txt
    with open("pakuri.txt", "w") as pakuri_file:
        for species in sorted_species:
            pakuri_file.write(species + "\n")


if __name__ == "__main__":
    main()