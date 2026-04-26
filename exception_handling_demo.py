"""
Python exception handling demo.

目录（异常处理机制）:
1. try / except 基础捕获
2. 多异常分支捕获
3. 捕获异常对象（as e）
4. try / except / else / finally
5. 主动抛出异常（raise）
6. 异常链（raise ... from ...）
7. 重新抛出（bare raise）
8. 自定义异常类
9. assert 断言触发异常
10. 上下文管理器中的异常处理
"""


def show(title: str) -> None:
    print(f"\n=== {title} ===")


# =========================
# Demo 1: 基础 try/except
# =========================
def demo_basic_try_except() -> None:
    show("1) try / except 基础捕获")
    try:
        value = 10 / 0
        print(value)
    except ZeroDivisionError:
        print("捕获到 ZeroDivisionError：除数不能为 0")


# =========================
# Demo 2: 多异常分支
# =========================
def demo_multiple_except() -> None:
    show("2) 多异常分支捕获")
    samples = ["100", "abc", None]
    for item in samples:
        try:
            result = int(item) + 1  # type: ignore[arg-type]
            print(f"item={item}, result={result}")
        except ValueError:
            print(f"item={item} -> ValueError：字符串不是合法整数")
        except TypeError:
            print(f"item={item} -> TypeError：类型不支持 int()")


# =========================
# Demo 3: except as e
# =========================
def demo_exception_object() -> None:
    show("3) 捕获异常对象（as e）")
    try:
        data = {"name": "Alice"}
        print(data["age"])
    except KeyError as err:
        print(f"捕获 KeyError，缺失键：{err}")


# =========================
# Demo 4: else/finally
# =========================
def demo_else_finally() -> None:
    show("4) try / except / else / finally")
    for text in ["42", "4x"]:
        try:
            number = int(text)
        except ValueError:
            print(f"text={text} -> 转换失败")
        else:
            print(f"text={text} -> 转换成功，number={number}")
        finally:
            print(f"text={text} -> finally 总会执行")


# =========================
# Demo 5: raise 主动抛异常
# =========================
def demo_raise() -> None:
    show("5) 主动抛出异常（raise）")
    for n in [9, -1]:
        try:
            print(f"sqrt({n}) = {positive_square_root(n)}")
        except ValueError as err:
            print(f"n={n} -> {err}")


def positive_square_root(n: float) -> float:
    if n < 0:
        raise ValueError("n 必须 >= 0")
    return n ** 0.5


# =========================
# Demo 6: raise from 异常链
# =========================
def demo_exception_chain() -> None:
    show("6) 异常链（raise ... from ...）")
    try:
        parse_user_id("A-100")
    except ValueError as err:
        print(f"外层捕获：{err}")
        if err.__cause__ is not None:
            print(f"原始异常（cause）: {repr(err.__cause__)}")


def parse_user_id(text: str) -> int:
    try:
        return int(text)
    except ValueError as err:
        raise ValueError(f"user_id 格式错误: {text}") from err


# =========================
# Demo 7: bare raise 重新抛出
# =========================
def demo_reraise() -> None:
    show("7) 重新抛出（bare raise）")
    try:
        divide(8, 0)
    except ZeroDivisionError:
        print("外层再次捕获到 ZeroDivisionError")


def divide(a: float, b: float) -> float:
    try:
        return a / b
    except ZeroDivisionError:
        print("记录日志：除法参数非法，准备重新抛出")
        raise


# =========================
# Demo 8: 自定义异常类
# =========================
def demo_custom_exception() -> None:
    show("8) 自定义异常类")
    print("class AgeError(Exception) 表示 AgeError 继承自 Exception")
    print("所以它是一个可 raise / 可 except 的自定义异常类型")
    print("既可用 except AgeError 精确捕获，也可被 except Exception 捕获")
    for age in [25, -3]:
        try:
            set_age(age)
        except AgeError as err:
            print(f"捕获 AgeError: {err}")


class AgeError(Exception):
    """自定义年龄异常。"""


def set_age(age: int) -> None:
    if age < 0 or age > 130:
        raise AgeError(f"年龄不合法: {age}")
    print(f"年龄设置成功: {age}")


# =========================
# Demo 9: assert 断言异常
# =========================
def demo_assert() -> None:
    show("9) assert 断言触发异常")
    x = -1
    try:
        assert x > 0, "x 必须是正数"
    except AssertionError as err:
        print(f"捕获 AssertionError: {err}")


# =========================
# Demo 10: with 中处理异常
# =========================
def demo_context_manager_exception() -> None:
    show("10) 上下文管理器中的异常处理")
    print("with 的本质：进入代码块前准备资源，离开代码块后自动收尾。")
    file_path = "with_demo.txt"

    print("\n[示例] 用 with 写入文件，不需要手动 close()")
    with open(file_path, "w", encoding="utf-8") as file_obj:
        file_obj.write("hello with\n")
        print(f"写入完成，文件是否关闭？{file_obj.closed}")
    print("离开 with 后自动关闭文件。")

    print("\n[读取验证]")
    with open(file_path, "r", encoding="utf-8") as file_obj:
        content = file_obj.read().strip()
    print(f"读取内容: {content}")

    print("\n[异常演示] with 不会自动吞掉异常")
    try:
        with open(file_path, "r", encoding="utf-8") as file_obj:
            print("准备触发异常...")
            int("abc")  # 这里会抛 ValueError
            print(file_obj.read())  # 不会执行到这里
    except ValueError as err:
        print(f"外层捕获到异常: {err}")
    print("虽然发生异常，with 仍然会先自动关闭文件。")


def main() -> None:
    demo_basic_try_except()
    demo_multiple_except()
    demo_exception_object()
    demo_else_finally()
    demo_raise()
    demo_exception_chain()
    demo_reraise()
    demo_custom_exception()
    demo_assert()
    demo_context_manager_exception()


if __name__ == "__main__":
    main()
