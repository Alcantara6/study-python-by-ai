# oop_demo_pkg：Python 面向对象学习包

这个包用于系统学习 Python 面向对象编程（OOP），每个模块聚焦一类知识点，并提供可运行案例。

## 模块说明

- `core.py`
  - 类与对象
  - 封装（实例属性、受保护属性约定）
  - `@property`
  - 实例方法、类方法、静态方法

- `inheritance.py`
  - 继承（父类/子类）
  - 方法重写
  - 多态（统一接口调用）
  - 鸭子类型思想

- `abstraction.py`
  - 抽象类 `ABC`
  - `@abstractmethod`
  - 面向接口风格编程

- `advanced.py`
  - `dataclass`
  - 组合关系（has-a）
  - 魔术方法（`__len__`、`__iter__`、`__repr__`）

- `special_methods.py`
  - `property` 的 getter/setter
  - 双下划线属性与名称改写（name mangling）
  - 运算符重载（`__add__`、`__str__`）
  - Mixin、多继承与 MRO

## 运行综合案例

在项目根目录执行：

```bash
python oop_oop_case_demo.py
```

你将看到每个知识点对应的打印结果与说明，适合作为面向对象入门到进阶的完整示例。
