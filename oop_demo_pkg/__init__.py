"""
面向对象演示包。

该包把 Python 常见 OOP 知识点拆分到不同模块，便于学习和复用。
"""

from .abstraction import Alipay, PayService, WechatPay
from .advanced import ShoppingCart, Student
from .core import BankAccount, Circle
from .inheritance import Cat, Dog, PetHospital
from .special_methods import BookShelf, Temperature, TodoItem, User, Vector

__all__ = [
    "BankAccount",
    "Circle",
    "Dog",
    "Cat",
    "PetHospital",
    "PayService",
    "Alipay",
    "WechatPay",
    "Student",
    "ShoppingCart",
    "Temperature",
    "User",
    "Vector",
    "TodoItem",
    "BookShelf",
]
