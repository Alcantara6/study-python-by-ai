"""
Python variable declarations using common data types.

目录（变量与数据类型）:
1. 数值类型：int / float / complex
2. 字符串与布尔：str / bool
3. 空值：None
4. 容器类型：list / tuple / dict / set / frozenset
5. 二进制相关：bytes / bytearray
6. 范围对象：range
7. 类型转换示例（基础与扩展示例）
8. 分类打印：基础变量 + 转换案例
"""

# Integer and float
age = 25
height = 172.5

# Complex number
signal = 3 + 4j

# String
name = "Alice"
message = "Hello, Python!"

# Boolean
is_student = True
is_employed = False

# None type
unknown_value = None

# List (mutable sequence)
scores = [95, 88, 76]
mixed_list = [1, "two", 3.0, False]

# Tuple (immutable sequence)
point = (10, 20)
rgb_color = (255, 128, 0)

# Dictionary (key-value mapping)
user_profile = {
    "id": 1001,
    "username": "alice_01",
    "active": True,
}

# Set (unique unordered elements)
tags = {"python", "ai", "learning"}
numbers_set = {1, 2, 3, 3, 2}

# Bytes and bytearray
raw_bytes = b"ABC"
editable_bytes = bytearray(b"XYZ")

# Range object
index_range = range(1, 6)

# Frozenset (immutable set)
fixed_permissions = frozenset({"read", "write"})

# Type conversion examples
age_as_text = str(age)
height_as_int = int(height)
name_chars = list(name)

# More conversion cases
str_to_int = int("123")
str_to_float = float("3.1415")
int_to_float = float(42)
float_to_str = str(9.8)
bool_to_int = int(True)
int_to_bool = bool(0)
list_to_tuple = tuple(scores)
tuple_to_list = list(point)
list_to_set = set([1, 2, 2, 3, 3, 3])
set_to_list = list(tags)
dict_keys_to_list = list(user_profile.keys())
dict_values_to_tuple = tuple(user_profile.values())
bytes_to_str = raw_bytes.decode("utf-8")
str_to_bytes = "Hello".encode("utf-8")
range_to_list = list(index_range)
list_to_frozenset = frozenset([1, 1, 2, 3, 5, 8])

print("Variables declared successfully with multiple data types.\n")

basic_variables = {
    "age": age,
    "height": height,
    "signal": signal,
    "name": name,
    "message": message,
    "is_student": is_student,
    "is_employed": is_employed,
    "unknown_value": unknown_value,
    "scores": scores,
    "mixed_list": mixed_list,
    "point": point,
    "rgb_color": rgb_color,
    "user_profile": user_profile,
    "tags": tags,
    "numbers_set": numbers_set,
    "raw_bytes": raw_bytes,
    "editable_bytes": editable_bytes,
    "index_range": index_range,
    "fixed_permissions": fixed_permissions,
}

conversion_variables = {
    "age_as_text": age_as_text,
    "height_as_int": height_as_int,
    "name_chars": name_chars,
    "str_to_int": str_to_int,
    "str_to_float": str_to_float,
    "int_to_float": int_to_float,
    "float_to_str": float_to_str,
    "bool_to_int": bool_to_int,
    "int_to_bool": int_to_bool,
    "list_to_tuple": list_to_tuple,
    "tuple_to_list": tuple_to_list,
    "list_to_set": list_to_set,
    "set_to_list": set_to_list,
    "dict_keys_to_list": dict_keys_to_list,
    "dict_values_to_tuple": dict_values_to_tuple,
    "bytes_to_str": bytes_to_str,
    "str_to_bytes": str_to_bytes,
    "range_to_list": range_to_list,
    "list_to_frozenset": list_to_frozenset,
}

print("=== Basic Variables ===")
for var_name, var_value in basic_variables.items():
    print(f"{var_name} = {var_value}, type = {type(var_value)}")

print("\n=== Type Conversion Examples ===")
for var_name, var_value in conversion_variables.items():
    print(f"{var_name} = {var_value}, type = {type(var_value)}")
