"""
抽象类与接口风格编程。
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class PayService(ABC):
    """
    抽象基类：
    - 不能直接实例化
    - 子类必须实现 pay 方法
    """

    @abstractmethod
    def pay(self, amount: float) -> str:
        raise NotImplementedError


class Alipay(PayService):
    def pay(self, amount: float) -> str:
        return f"支付宝支付成功：{amount:.2f} 元"


class WechatPay(PayService):
    def pay(self, amount: float) -> str:
        return f"微信支付成功：{amount:.2f} 元"
