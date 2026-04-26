"""
Demonstrate Python operators and print results.
Bitwise results are printed in both decimal and binary.

目录（运算符分类）:
1. 算术运算符
2. 比较运算符
3. 赋值运算符（含复合赋值）
4. 逻辑运算符
5. 位运算符（十进制 + 二进制输出）
6. 成员运算符
7. 身份运算符
8. 一元运算与条件表达式（三元运算）
"""


def show(title: str) -> None:
    print(f"\n=== {title} ===")


def show_bitwise(name: str, value: int) -> None:
    print(f"{name}: dec={value}, bin={bin(value)}")


def main() -> None:
    a = 10
    b = 3
    x = 12  # 0b1100
    y = 5   # 0b0101

    # Arithmetic operators
    show("Arithmetic Operators（算术运算符）")
    print(f"a + b = {a + b}   -> + 加法：两个数相加")
    print(f"a - b = {a - b}   -> - 减法：前者减后者")
    print(f"a * b = {a * b}   -> * 乘法：两个数相乘")
    print(f"a / b = {a / b}   -> / 真除法：结果是浮点数")
    print(f"a // b = {a // b}   -> // 整除：向下取整")
    print(f"a % b = {a % b}   -> % 取模：得到余数")
    print(f"a ** b = {a ** b}   -> ** 幂运算：a 的 b 次方")

    # Comparison operators
    show("Comparison Operators（比较运算符）")
    print(f"a == b -> {a == b}   -> == 等于：值是否相同")
    print(f"a != b -> {a != b}   -> != 不等于：值是否不同")
    print(f"a > b  -> {a > b}   -> > 大于")
    print(f"a < b  -> {a < b}   -> < 小于")
    print(f"a >= b -> {a >= b}   -> >= 大于等于")
    print(f"a <= b -> {a <= b}   -> <= 小于等于")

    # Assignment operators
    show("Assignment Operators（赋值运算符）")
    n = 7
    print(f"initial n = {n}   -> = 赋值")
    n += 2
    print(f"n += 2  -> {n}   -> += 加后赋值")
    n -= 1
    print(f"n -= 1  -> {n}   -> -= 减后赋值")
    n *= 3
    print(f"n *= 3  -> {n}   -> *= 乘后赋值")
    n /= 2
    print(f"n /= 2  -> {n}   -> /= 除后赋值")
    n //= 2
    print(f"n //= 2 -> {n}   -> //= 整除后赋值")
    n %= 3
    print(f"n %= 3  -> {n}   -> %= 取模后赋值")
    n **= 4
    print(f"n **= 4 -> {n}   -> **= 幂运算后赋值")
    n = 10
    n &= 6
    print(f"n &= 6  -> {n} (bin={bin(n)})   -> &= 按位与后赋值")
    n |= 3
    print(f"n |= 3  -> {n} (bin={bin(n)})   -> |= 按位或后赋值")
    n ^= 5
    print(f"n ^= 5  -> {n} (bin={bin(n)})   -> ^= 按位异或后赋值")
    n <<= 2
    print(f"n <<= 2 -> {n} (bin={bin(n)})   -> <<= 左移后赋值")
    n >>= 1
    print(f"n >>= 1 -> {n} (bin={bin(n)})   -> >>= 右移后赋值")

    # Logical operators
    show("Logical Operators（逻辑运算符）")
    p = True
    q = False
    print(f"p and q -> {p and q}   -> and 逻辑与：都为真才为真")
    print(f"p or q  -> {p or q}   -> or 逻辑或：有一个真即为真")
    print(f"not p   -> {not p}   -> not 逻辑非：真假取反")

    # Bitwise operators
    show("Bitwise Operators（位运算符）")
    print(f"x = {x} ({bin(x)}), y = {y} ({bin(y)})")
    show_bitwise("x & y（按位与）", x & y)
    show_bitwise("x | y（按位或）", x | y)
    show_bitwise("x ^ y（按位异或）", x ^ y)
    show_bitwise("~x（按位取反）", ~x)
    show_bitwise("x << 2（左移）", x << 2)
    show_bitwise("x >> 2（右移）", x >> 2)

    # Membership operators
    show("Membership Operators（成员运算符）")
    nums = [1, 3, 5, 7]
    print(f"3 in nums     -> {3 in nums}   -> in：元素是否在容器中")
    print(f"2 in nums     -> {2 in nums}   -> in：元素是否在容器中")
    print(f"2 not in nums -> {2 not in nums}   -> not in：元素是否不在容器中")

    # Identity operators
    show("Identity Operators（身份运算符）")
    list1 = [1, 2]
    list2 = [1, 2]
    list3 = list1
    print(f"list1 is list2     -> {list1 is list2}   -> is：是否同一个对象")
    print(f"list1 is not list2 -> {list1 is not list2}   -> is not：是否不同对象")
    print(f"list1 is list3     -> {list1 is list3}   -> is：是否同一个对象")

    # Unary and conditional expression
    show("Unary / Conditional（一元运算 / 条件表达式）")
    z = -8
    print(f"+z -> {+z}   -> + 一元正号")
    print(f"-z -> {-z}   -> - 一元负号（取相反数）")
    print(f"abs(z) -> {abs(z)}   -> abs() 取绝对值")
    max_value = a if a > b else b
    print(f"(a if a > b else b) -> {max_value}   -> 条件表达式（三元运算）")


if __name__ == "__main__":
    main()
