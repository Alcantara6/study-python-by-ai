"""
Python 面向对象综合案例（含中文注释）。

运行方式:
    python oop_demo.py
"""

from oop_demo_pkg import (
    Alipay,
    BankAccount,
    BookShelf,
    Cat,
    Circle,
    Dog,
    PayService,
    PetHospital,
    ShoppingCart,
    Student,
    Temperature,
    TodoItem,
    User,
    Vector,
    WechatPay,
)


def demo_core() -> None:
    print("=== 1) 类、对象、封装、property、类方法、静态方法 ===")
    account = BankAccount("小明", 1000)
    account.deposit(200)
    account.withdraw(150)
    print(account)
    print(f"当前余额: {account.balance:.2f}")

    BankAccount.set_interest_rate(0.03)
    account.apply_annual_interest()
    print(f"计息后余额: {account.balance:.2f}")

    # 类方法作为“备用构造器”：从字符串快速创建对象
    account_from_text = BankAccount.from_string("小红,888.5")
    print("from_string 创建账户:", account_from_text)

    circle = Circle(3)
    print(f"圆面积: {circle.area:.2f}, 周长: {circle.perimeter:.2f}")


def demo_inheritance_and_polymorphism() -> None:
    print("\n=== 2) 继承、多态、方法重写 ===")
    animals = [Dog("旺财"), Cat("咪咪")]
    for animal in animals:
        print(PetHospital.check(animal))

    # isinstance 常用于类型检查（业务中应谨慎使用，优先依赖抽象）。
    print("是否为 Dog 实例:", isinstance(animals[0], Dog))


def demo_abstraction() -> None:
    print("\n=== 3) 抽象类与接口思想 ===")
    payers: list[PayService] = [Alipay(), WechatPay()]
    for payer in payers:
        print(payer.pay(88.8))


def demo_advanced() -> None:
    print("\n=== 4) dataclass、组合关系、魔术方法 ===")
    # dataclass 自动支持比较：先按 score，再按 name
    s1 = Student(90, "Alice")
    s2 = Student(95, "Bob")
    print("学生比较 s1 < s2:", s1 < s2)
    print("学生对象展示:", s1)

    cart = ShoppingCart()
    cart.add_item("机械键盘", 399, 1)
    cart.add_item("鼠标", 129, 2)
    print("购物车商品数量:", len(cart))
    print("购物车总价:", f"{cart.total():.2f}")
    for item in cart:
        print(" -", item)


def demo_special_methods() -> None:
    print("\n=== 5) 魔法方法（dunder methods）演示 ===")
    print("说明：魔法方法是以 __xx__ 命名的特殊方法，用于自定义对象行为。")

    temp = Temperature(36.6)
    print("__str__ ->", temp)

    user = User("tom", "123456")
    print("普通方法 + 私有属性封装 -> 密码校验:", user.check_password("123456"))

    v1 = Vector(1, 2)
    v2 = Vector(3, 4)
    print("__add__ ->", v1 + v2)
    print("__repr__ ->", repr(v1))

    shelf = BookShelf("Python 入门", "流畅的 Python")
    shelf.add("设计模式")
    print("__len__ ->", len(shelf))
    print("__getitem__ ->", shelf[0])
    print("__contains__ ->", "设计模式" in shelf)
    print("__iter__ ->", [book for book in shelf])
    print("__call__ ->", shelf())

    todo = TodoItem("写单元测试", done=False)
    todo.set_created_at("2026-04-26 22:00")
    print("Mixin + 普通方法 ->", todo.to_json(), "| created_at:", todo.created_at)
    print("MRO ->", [cls.__name__ for cls in TodoItem.__mro__])


def main() -> None:
    demo_core()
    demo_inheritance_and_polymorphism()
    demo_abstraction()
    demo_advanced()
    demo_special_methods()


if __name__ == "__main__":
    main()
