if __name__ == "__main__":
    people = list(range(1, 234))  # 1-233编号
    idx = 0  # 当前报数的索引
    while len(people) > 1:
        # 报数1、2、3，报到3的移除（取余实现循环）
        idx = (idx + 2) % len(people)  # +2是因为从当前位置数2步到第3个
        people.pop(idx)
    print("最后留下的是:", people[0])