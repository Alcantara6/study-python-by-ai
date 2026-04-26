"""
Demonstrate Python module and package usage.

目录（模块与包）:
1. 导入整个模块（import module）
2. 从同一模块导入多个函数（from module import a, b）
3. 导入包级别导出（from package import name）
4. 导入子模块/子包中的对象

Run:
    python module_and_package_demo.py
"""

import module_tools
from module_tools import add, circle_area
from demo_pkg import multiply
from demo_pkg.calculator import multiply as multiply_v2
from demo_pkg.utils.text import shout


def main() -> None:
    print("=== 1) Module import demo ===")
    print(f"module_tools.add(2, 3) = {module_tools.add(2, 3)}")
    print(f"module_tools.circle_area(2) = {module_tools.circle_area(2):.2f}")

    print("\n=== 2) Import multiple functions from one module ===")
    print(f"add(10, 20) = {add(10, 20)}")
    print(f"circle_area(3) = {circle_area(3):.2f}")

    print("\n=== 3) Package import demo ===")
    print("说明：from demo_pkg import multiply 能成立，是因为")
    print("demo_pkg/__init__.py 中执行了: from .calculator import multiply")
    print("__all__ 主要用于控制 from demo_pkg import * 时导出哪些名字。")
    print(f"multiply(4, 5) from demo_pkg = {multiply(4, 5)}")
    print(f"multiply_v2(6, 7) from demo_pkg.calculator = {multiply_v2(6, 7)}")

    print("\n=== 4) Subpackage import demo ===")
    print(shout("python package demo"))


if __name__ == "__main__":
    main()
