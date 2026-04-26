"""
继承与多态：父类/子类、方法重写、isinstance、鸭子类型。
"""

from __future__ import annotations


class Animal:
    """父类：定义通用行为接口。"""

    def __init__(self, name: str) -> None:
        self.name = name

    def speak(self) -> str:
        return f"{self.name} 发出了声音"


class Dog(Animal):
    """子类重写父类方法。"""

    def speak(self) -> str:
        return f"{self.name}：汪汪汪"


class Cat(Animal):
    def speak(self) -> str:
        return f"{self.name}：喵喵喵"


class PetHospital:
    """
    多态调用示例：
    只要对象有 speak 方法，这里就能工作（鸭子类型思想）。
    """

    @staticmethod
    def check(animal: Animal) -> str:
        return f"体检记录 -> {animal.speak()}"
