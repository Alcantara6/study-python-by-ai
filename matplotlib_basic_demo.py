"""
Matplotlib 基础案例（中文注释版）

运行方式：
    python matplotlib_basic_demo.py

说明：
1) 本案例会生成 4 类常见图形：折线图、散点图、柱状图、双子图。
2) 脚本会同时调用 plt.show() 展示窗口，并保存图片到当前目录。
"""

from __future__ import annotations

import matplotlib.pyplot as plt


def demo_line_plot() -> None:
    """折线图：展示一周学习时长变化。"""
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    hours = [1.5, 2.0, 1.0, 2.5, 3.0, 4.0, 3.5]

    plt.figure(figsize=(8, 4))
    plt.plot(days, hours, marker="o", linewidth=2, color="royalblue", label="学习时长")
    plt.title("一周 Python 学习时长（折线图）")
    plt.xlabel("星期")
    plt.ylabel("小时")
    plt.grid(alpha=0.3, linestyle="--")
    plt.legend()
    plt.tight_layout()
    plt.savefig("matplotlib_line_demo.png", dpi=150)
    plt.show()


def demo_scatter_plot() -> None:
    """散点图：展示学习时长和测试分数之间的关系。"""
    study_hours = [1, 2, 2.5, 3, 4, 4.5, 5, 6]
    scores = [55, 62, 68, 72, 80, 84, 88, 95]

    plt.figure(figsize=(8, 4))
    plt.scatter(study_hours, scores, s=80, c="tomato", alpha=0.8, edgecolors="black")
    plt.title("学习时长与测试分数（散点图）")
    plt.xlabel("学习时长（小时）")
    plt.ylabel("测试分数")
    plt.grid(alpha=0.3, linestyle=":")
    plt.tight_layout()
    plt.savefig("matplotlib_scatter_demo.png", dpi=150)
    plt.show()


def demo_bar_plot() -> None:
    """柱状图：展示不同科目的成绩。"""
    subjects = ["Python", "Math", "English", "Physics"]
    marks = [92, 85, 88, 79]

    plt.figure(figsize=(8, 4))
    bars = plt.bar(subjects, marks, color=["#4C72B0", "#55A868", "#C44E52", "#8172B2"])
    plt.title("各科成绩（柱状图）")
    plt.xlabel("科目")
    plt.ylabel("分数")
    plt.ylim(0, 100)

    # 在柱子上方显示数值标签，便于阅读
    for bar, score in zip(bars, marks):
        plt.text(bar.get_x() + bar.get_width() / 2, score + 1, str(score), ha="center")

    plt.tight_layout()
    plt.savefig("matplotlib_bar_demo.png", dpi=150)
    plt.show()


def demo_subplots() -> None:
    """子图：同一画布里展示两个图。"""
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    income = [6, 7, 8, 8.5, 9, 10]
    expense = [4, 4.5, 5, 5.2, 5.8, 6.3]

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    axes[0].plot(months, income, marker="o", color="seagreen")
    axes[0].set_title("收入趋势")
    axes[0].set_xlabel("月份")
    axes[0].set_ylabel("万元")
    axes[0].grid(alpha=0.3)

    axes[1].plot(months, expense, marker="s", color="darkorange")
    axes[1].set_title("支出趋势")
    axes[1].set_xlabel("月份")
    axes[1].set_ylabel("万元")
    axes[1].grid(alpha=0.3)

    fig.suptitle("2026 上半年收支概览（子图示例）")
    fig.tight_layout()
    fig.savefig("matplotlib_subplots_demo.png", dpi=150)
    plt.show()


def main() -> None:
    demo_line_plot()
    demo_scatter_plot()
    demo_bar_plot()
    demo_subplots()


if __name__ == "__main__":
    main()
