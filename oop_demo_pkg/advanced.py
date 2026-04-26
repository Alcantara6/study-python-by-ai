"""
进阶 OOP：数据类、组合关系、魔术方法。
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(order=True)
class Student:
    """
    dataclass 自动生成 __init__、__repr__、__eq__ 等方法。
    order=True 会额外生成大小比较方法。
    """

    score: int
    name: str


class LineItem:
    """购物项：用于演示组合（has-a）关系。"""

    def __init__(self, title: str, price: float, quantity: int) -> None:
        self.title = title
        self.price = price
        self.quantity = quantity

    def subtotal(self) -> float:
        return self.price * self.quantity

    def __repr__(self) -> str:
        return (
            f"LineItem(title={self.title!r}, price={self.price:.2f}, "
            f"quantity={self.quantity})"
        )


class ShoppingCart:
    """
    购物车包含多个购物项，体现组合关系。
    同时实现 __len__ 和 __iter__，让对象更“像容器”。
    """

    def __init__(self) -> None:
        self._items: list[LineItem] = []

    def add_item(self, title: str, price: float, quantity: int = 1) -> None:
        if price < 0 or quantity <= 0:
            raise ValueError("价格不能为负数，数量必须大于 0")
        self._items.append(LineItem(title, price, quantity))

    def total(self) -> float:
        return sum(item.subtotal() for item in self._items)

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self):
        return iter(self._items)
