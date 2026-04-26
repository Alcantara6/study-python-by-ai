"""
基础 OOP：类、对象、封装、属性、类方法、静态方法。
"""

from __future__ import annotations

import math


class BankAccount:
    """
    银行账户示例：
    - 实例属性：owner、_balance
    - 类属性：bank_name、interest_rate
    - property：balance（只读）
    - 实例方法：deposit/withdraw
    - 类方法：set_interest_rate、from_string
    - 静态方法：validate_amount
    """

    bank_name = "Python 银行"
    interest_rate = 0.02

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner = owner
        # 使用单下划线表示“受保护”约定：外部可访问，但不建议直接改。
        self._balance = 0.0
        self.deposit(balance)

    @property
    def balance(self) -> float:
        """通过 property 暴露只读余额。"""
        return self._balance

    def deposit(self, amount: float) -> None:
        """存款：先校验，再更新状态。"""
        if not self.validate_amount(amount):
            raise ValueError("存款金额必须大于 0")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        """取款：演示业务校验逻辑。"""
        if not self.validate_amount(amount):
            raise ValueError("取款金额必须大于 0")
        if amount > self._balance:
            raise ValueError("余额不足")
        self._balance -= amount

    def apply_annual_interest(self) -> None:
        """按类属性中的年利率计算利息。"""
        self._balance *= 1 + self.interest_rate

    @classmethod
    def set_interest_rate(cls, rate: float) -> None:
        """类方法用于修改类级别配置。"""
        if rate < 0:
            raise ValueError("利率不能为负数")
        cls.interest_rate = rate

    @classmethod
    def from_string(cls, text: str) -> "BankAccount":
        """
        备用构造器：从字符串创建账户对象。
        约定格式为: 姓名,余额
        例如: "小红,888.5"
        """
        try:
            owner, balance_text = text.split(",", maxsplit=1)
            owner = owner.strip()
            balance = float(balance_text.strip())
        except ValueError as exc:
            raise ValueError("格式错误，应为: 姓名,余额") from exc

        if not owner:
            raise ValueError("姓名不能为空")
        return cls(owner, balance)

    @staticmethod
    def validate_amount(amount: float) -> bool:
        """静态方法不依赖类和实例，适合放通用校验。"""
        return amount > 0

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self.balance:.2f})"


class Circle:
    """演示另一种常见类：几何对象。"""

    def __init__(self, radius: float) -> None:
        if radius <= 0:
            raise ValueError("半径必须大于 0")
        self.radius = radius

    @property
    def area(self) -> float:
        return math.pi * self.radius**2

    @property
    def perimeter(self) -> float:
        return 2 * math.pi * self.radius
