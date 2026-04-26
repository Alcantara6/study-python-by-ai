"""
面向对象进阶专题：魔法方法（dunder methods）与常见 OOP 技巧。

什么是魔法方法？
----------------
魔法方法是 Python 中“以双下划线开头和结尾”的特殊方法，例如：
__init__、__str__、__len__、__iter__、__add__。

这类方法通常不需要我们手动直接调用，而是由 Python 解释器在特定语法场景下自动触发。
例如：
- print(obj)          -> 触发 obj.__str__()
- len(obj)            -> 触发 obj.__len__()
- for x in obj        -> 触发 obj.__iter__()
- a + b               -> 触发 a.__add__(b)
- x in obj            -> 触发 obj.__contains__(x)
- obj()               -> 触发 obj.__call__()

为什么要用魔法方法？
-------------------
核心目的是“让自定义对象行为更像 Python 内置对象”，提升可读性与一致性。
当一个类实现了合适的魔法方法后，调用者不需要记住额外 API，只需使用 Python 常规语法。

本文件覆盖的知识点
-----------------
1) property 的 getter/setter 校验（受控属性访问）
2) 私有属性（名称改写）与封装
3) 运算符重载（__add__ / __str__ / __repr__）
4) 容器协议（__len__ / __iter__ / __getitem__ / __contains__）
5) 可调用对象（__call__）
6) Mixin、多继承与 MRO

使用建议
--------
- 魔法方法应遵循直觉：行为要和内置类型语义一致，不要“反直觉重载”。
- __str__ 面向用户展示，__repr__ 面向开发调试，二者职责建议区分。
- 只实现你真正需要的魔法方法，避免为了“炫技”增加复杂度。
"""

from __future__ import annotations


class Temperature:
    """温度类：演示 property 的读写控制。"""

    def __init__(self, celsius: float) -> None:
        self.celsius = celsius

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        # 通过 setter 集中校验，避免对象进入非法状态。
        if value < -273.15:
            raise ValueError("温度不能低于绝对零度")
        self._celsius = value

    @property
    def fahrenheit(self) -> float:
        return self._celsius * 9 / 5 + 32

    def __str__(self) -> str:
        return f"{self.celsius:.1f}°C / {self.fahrenheit:.1f}°F"


class User:
    """用户类：演示双下划线私有属性（名称改写）。"""

    def __init__(self, username: str, password: str) -> None:
        self.username = username
        # 双下划线会触发 name mangling，避免子类意外覆盖同名属性。
        self.__password = password

    def check_password(self, password: str) -> bool:
        return self.__password == password

    def reset_password(self, old_password: str, new_password: str) -> None:
        if not self.check_password(old_password):
            raise ValueError("旧密码不正确")
        self.__password = new_password


class Vector:
    """二维向量：演示运算符重载。"""

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __add__(self, other: "Vector") -> "Vector":
        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self) -> str:
        return f"Vector(x={self.x}, y={self.y})"

    def __repr__(self) -> str:
        # __repr__ 更偏向“给开发者看的精确信息”
        return f"Vector({self.x}, {self.y})"


class JsonMixin:
    """Mixin：提供可复用能力，不表示完整业务实体。"""

    def to_json(self) -> str:
        # 为了不引入额外依赖，这里手动拼装简单 JSON 展示。
        return f'{{"title": "{self.title}", "done": {str(self.done).lower()}}}'


class TimestampMixin:
    """另一个 Mixin：给对象增加时间戳字段。"""

    def set_created_at(self, created_at: str) -> None:
        self.created_at = created_at


class TodoItem(JsonMixin, TimestampMixin):
    """
    TodoItem 同时继承两个 Mixin，展示多继承。
    通过 TodoItem.__mro__ 可以看到方法解析顺序（MRO）。
    """

    def __init__(self, title: str, done: bool = False) -> None:
        self.title = title
        self.done = done


class BookShelf:
    """
    书架类：集中演示常见容器相关魔法方法。
    """

    def __init__(self, *books: str) -> None:
        self._books = list(books)

    def add(self, book_name: str) -> None:
        self._books.append(book_name)

    def __len__(self) -> int:
        # 让 len(obj) 可用
        return len(self._books)

    def __iter__(self):
        # 让 for ... in obj 可用
        return iter(self._books)

    def __getitem__(self, index: int) -> str:
        # 让 obj[index] 可用
        return self._books[index]

    def __contains__(self, item: str) -> bool:
        # 让 item in obj 可用
        return item in self._books

    def __call__(self) -> str:
        # 让对象像函数一样被调用
        return f"书架共有 {len(self)} 本书"

    def __str__(self) -> str:
        return f"BookShelf({', '.join(self._books)})"
