"""
Python 面向对象综合案例脚本。

运行方式：
    python oop_oop_case_demo.py
"""

from oop_demo_pkg import (
    Alipay,
    BankAccount,
    Cat,
    Circle,
    Dog,
    PetHospital,
    ShoppingCart,
    Student,
    Temperature,
    TodoItem,
    User,
    Vector,
    WechatPay,
)


def section(title: str) -> None:
    print("\n" + "=" * 18, title, "=" * 18)


def demo_encapsulation_and_methods() -> None:
    section("1. 封装 + 实例/类/静态方法 + property")
    account = BankAccount("小明", 1000)
    account.deposit(200)
    account.withdraw(150)
    print("当前余额：", account.balance)

    # 类方法：修改类级配置
    BankAccount.set_interest_rate(0.03)
    account.apply_annual_interest()
    print("计息后余额：", f"{account.balance:.2f}")

    # 静态方法：独立工具函数风格
    print("金额校验（88）：", BankAccount.validate_amount(88))


def demo_inheritance_and_polymorphism() -> None:
    section("2. 继承 + 方法重写 + 多态（鸭子类型思想）")
    dog = Dog("旺财")
    cat = Cat("奶糖")
    print(PetHospital.check(dog))
    print(PetHospital.check(cat))


def demo_abstract_class() -> None:
    section("3. 抽象类（接口风格）")
    pay_services = [Alipay(), WechatPay()]
    for service in pay_services:
        print(service.pay(66.6))


def demo_dataclass_and_composition() -> None:
    section("4. dataclass + 组合关系 + 魔术方法")
    # dataclass(order=True)：可以直接比较大小（先比较 score，再比较 name）。
    s1 = Student(score=90, name="张三")
    s2 = Student(score=95, name="李四")
    print("学生比较 s1 < s2：", s1 < s2)

    cart = ShoppingCart()
    cart.add_item("Python 入门书", 88.0, 1)
    cart.add_item("机械键盘", 299.0, 1)
    print("购物车商品数量：", len(cart))  # 触发 __len__
    print("购物车总价：", cart.total())
    for item in cart:  # 触发 __iter__
        print(" -", item)


def demo_special_topics() -> None:
    section("5. property setter / 私有属性 / 运算符重载 / MRO")

    t = Temperature(25)
    print("温度对象：", t)
    t.celsius = 30
    print("修改后温度：", t)

    user = User("alice", "123456")
    print("密码校验（123456）：", user.check_password("123456"))
    user.reset_password("123456", "654321")
    print("密码校验（654321）：", user.check_password("654321"))

    v1 = Vector(1, 2)
    v2 = Vector(10, 20)
    print("向量相加：", v1 + v2)

    todo = TodoItem("学习 Python OOP", False)
    todo.set_created_at("2026-04-26 22:00")
    print("Todo 转 JSON：", todo.to_json())
    print("TodoItem MRO：", [cls.__name__ for cls in TodoItem.__mro__])


def demo_common_misunderstanding() -> None:
    section("6. 常见误区提醒")
    print("1) Python 没有 Java 式 private/protected 关键字，更多依赖约定。")
    print("2) 双下划线不是绝对私有，而是名称改写（name mangling）。")
    print("3) 多态不只靠继承，鸭子类型在 Python 中很常见。")
    print("4) 组合通常比深层继承更灵活，更利于维护。")
    c = Circle(2)
    print("补充：Circle 面积 =", f"{c.area:.2f}", "周长 =", f"{c.perimeter:.2f}")


def main() -> None:
    print("Python 面向对象（OOP）知识点综合案例")
    demo_encapsulation_and_methods()
    demo_inheritance_and_polymorphism()
    demo_abstract_class()
    demo_dataclass_and_composition()
    demo_special_topics()
    demo_common_misunderstanding()


if __name__ == "__main__":
    main()
