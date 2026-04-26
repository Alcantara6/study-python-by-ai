"""
Python control structures demo.
Run this file to see common control flow structures in action.

目录（控制结构）:
1. if / elif / else 条件分支
2. for 循环
3. while 循环
4. break / continue / pass
5. for ... else
6. try / except / else / finally 异常控制
7. match / case 模式匹配
"""


def demo_if_elif_else(score: int) -> None:
    print("\n=== if / elif / else ===")
    if score >= 90:
        print(f"score={score}: A")
    elif score >= 80:
        print(f"score={score}: B")
    elif score >= 60:
        print(f"score={score}: C")
    else:
        print(f"score={score}: D")


def demo_for_loop() -> None:
    print("\n=== for ===")
    total = 0
    for i in range(1, 6):
        total += i
        print(f"i={i}, total={total}")


def demo_while_loop() -> None:
    print("\n=== while ===")
    n = 3
    while n > 0:
        print(f"countdown: {n}")
        n -= 1
    print("while loop done")


def demo_break_continue_pass() -> None:
    print("\n=== break / continue / pass ===")
    for i in range(1, 8):
        if i == 2:
            print("i=2 -> continue (skip this round)")
            continue
        if i == 5:
            print("i=5 -> break (stop loop)")
            break
        if i == 3:
            # pass is a placeholder that does nothing
            pass
        print(f"processed i={i}")


def demo_for_else() -> None:
    print("\n=== for ... else ===")
    target = 11
    nums = [2, 4, 6, 8]
    for v in nums:
        if v == target:
            print("found target")
            break
    else:
        print("target not found, so else runs")


def demo_try_except_else_finally(text: str) -> None:
    print("\n=== try / except / else / finally ===")
    try:
        value = int(text)
    except ValueError:
        print(f"cannot convert '{text}' to int")
    else:
        print(f"converted successfully: {value}")
    finally:
        print("finally always runs")


def demo_match_case(day: int) -> None:
    print("\n=== match / case ===")
    match day:
        case 1:
            print("Monday")
        case 2:
            print("Tuesday")
        case 3:
            print("Wednesday")
        case 4 | 5:
            print("Thursday or Friday")
        case 6 | 7:
            print("Weekend")
        case _:
            print("Invalid day")


def main() -> None:
    demo_if_elif_else(85)
    demo_for_loop()
    demo_while_loop()
    demo_break_continue_pass()
    demo_for_else()
    demo_try_except_else_finally("123")
    demo_try_except_else_finally("12a")
    demo_match_case(6)


if __name__ == "__main__":
    main()
