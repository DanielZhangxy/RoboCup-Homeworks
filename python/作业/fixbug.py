# bug 1：循环中直接修改列表（pop删除元素），会导致列表长度动态变化，但循环的range(len(list))是固定的初始长度。
# 例如：原列表长度 1000，删除元素后长度变短，后续idx会超出新列表的索引范围，触发IndexError。
# bug 2：变量名list是 Python 内置类型，用它命名自定义列表会覆盖内置list，可能引发后续错误。

# 修正如下
if __name__ == "__main__":
    # 避免用list作为变量名，改用nums
    nums = list(range(1000))
    # 用列表推导式
    nums = [x for x in nums if x % 2 == 0]

    print(nums)