n = input("输入正整数: ")
# 判断是否回文（字符串反转后与原串相等）
if n == n[::-1]:
    print(f"{n} 是回文数")
else:
    print(f"{n} 不是回文数")