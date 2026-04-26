"""
Python data structures demo:
show usage and CRUD (Create, Read, Update, Delete) operations.

目录（数据结构与增删改查）:
1. List：有序、可变、可重复（完整 CRUD）
2. Tuple：有序、不可变（读操作 + 通过 list 转换模拟改删）
3. Dict：键值映射（完整 CRUD，含 popitem）
4. Set：无序、唯一（完整 CRUD，含 remove/discard 区别）
5. String：有序、不可变（读取 + 通过新字符串实现改删）
6. Deque：双端队列（两端高效增删 + 读改删）
"""

from collections import deque


def show(title: str) -> None:
    print(f"\n=== {title} ===")


def demo_list() -> None:
    show("List: ordered, mutable, allows duplicates")
    nums = [10, 20, 30]
    print(f"initial: {nums}")

    # Create
    nums.append(40)
    print(f"after append(40): {nums}")
    nums.insert(1, 15)
    print(f"after insert(1, 15): {nums}")
    nums.extend([50, 60])
    print(f"after extend([50, 60]): {nums}")

    # Read
    print(f"read by index nums[0] = {nums[0]}")
    print(f"read slice nums[1:4] = {nums[1:4]}")
    print(f"membership 30 in nums -> {30 in nums}")

    # Update
    nums[2] = 99
    print(f"after nums[2] = 99: {nums}")
    nums[3:5] = [77, 88]
    print(f"after nums[3:5] = [77, 88]: {nums}")

    # Delete
    print("remove(x) 会删除列表中第一个值等于 x 的元素")
    print("如果列表里没有 x，remove(x) 会抛出 ValueError")
    nums.remove(15)
    print(f"after remove(15): {nums}")
    popped = nums.pop()
    print(f"after pop(): {nums}")
    del nums[0]
    print(f"after del nums[0]: {nums}")
    print(f"deleted value from pop: {popped}")


def demo_tuple() -> None:
    show("Tuple: ordered, immutable")
    t = (1, 2, 3, 2)
    print(f"initial: {t}")

    # Create
    created = (9, 8, 7)
    print(f"create tuple: {created}")

    # Read
    print(f"read by index t[1] = {t[1]}")
    print(f"read slice t[1:3] = {t[1:3]}")
    # count(x): count how many times x appears in the tuple
    # index(x): return the first index of x in the tuple
    print("count(x) 表示元素 x 在 tuple 中出现的次数")
    print("index(x) 表示元素 x 第一次出现的位置（下标从 0 开始）")
    print(f"count of 2 -> {t.count(2)}")
    print(f"index of 3 -> {t.index(3)}")

    # Update/Delete (tuple itself cannot be modified directly)
    temp = list(t)
    print(f"convert tuple to list: {temp}")
    temp[0] = 100  # update via list conversion
    print(f"after temp[0] = 100: {temp}")
    temp.remove(2)  # delete via list conversion
    print(f"after temp.remove(2): {temp}")
    t2 = tuple(temp)
    print(f"tuple after simulated update/delete: {t2}")


def demo_dict() -> None:
    show("Dict: key-value mapping, mutable")
    user = {"id": 1, "name": "Alice", "age": 20}
    print(f"initial: {user}")

    # Create
    user["email"] = "alice@example.com"
    print(f"after user['email'] = 'alice@example.com': {user}")
    user.update({"city": "Shanghai"})
    print(f"after update({{'city': 'Shanghai'}}): {user}")

    # Read
    print(f"read by key user['name'] = {user['name']}")
    print(f"safe read user.get('phone', 'N/A') = {user.get('phone', 'N/A')}")
    print(f"keys = {list(user.keys())}")
    print(f"values = {list(user.values())}")

    # Update
    user["age"] = 21
    print(f"after user['age'] = 21: {user}")
    user["name"] = "Alice Zhang"
    print(f"after user['name'] = 'Alice Zhang': {user}")

    # Delete
    removed_age = user.pop("age")
    print(f"after pop('age'): {user}")
    del user["email"]
    print(f"after del user['email']: {user}")
    item = user.popitem()  # removes last inserted key-value
    print(f"after popitem(): {user}")
    print(f"removed age = {removed_age}")
    print(f"popitem removed = {item}")


def demo_set() -> None:
    show("Set: unordered, mutable, unique elements")
    s = {1, 2, 3}
    print(f"initial: {s}")

    # Create
    s.add(4)
    print(f"after add(4): {s}")
    s.update([3, 4, 5, 6])  # duplicate values are ignored
    print(f"after update([3, 4, 5, 6]): {s}")

    # Read
    print(f"membership 5 in s -> {5 in s}")
    print(f"length len(s) = {len(s)}")

    # Update (set has no index; update means changing membership)
    s.discard(2)
    print(f"after discard(2): {s}")
    s.add(20)
    print(f"after add(20): {s}")

    # Delete
    print("remove(x) 和 discard(x) 的区别：")
    print("- remove(x): x 不存在会报 KeyError")
    print("- discard(x): x 不存在不报错，直接忽略")
    s.remove(1)
    print(f"after remove(1): {s}")
    popped = s.pop()
    print(f"after pop(): {s}")
    print(f"random popped element = {popped}")


def demo_string() -> None:
    show("String: ordered, immutable text sequence")
    text = "hello python"
    print(f"initial: {text}")

    # Create
    created = "hello" + " " + "world"
    print(f"create by concat: {created}")

    # Read
    print(f"read by index text[1] = {text[1]}")
    print(f"read slice text[0:5] = {text[0:5]}")
    print(f"'python' in text -> {'python' in text}")

    # Update/Delete (string is immutable, use replace/slicing to create new string)
    updated = text.replace("python", "cursor")
    print(f"after replace('python', 'cursor'): {updated}")
    deleted = updated.replace("hello ", "")
    print(f"after replace('hello ', ''): {deleted}")


def demo_deque() -> None:
    show("Deque: double-ended queue, fast append/pop both sides")
    q = deque([1, 2, 3])
    print(f"initial: {q}")

    # Create
    q.append(4)
    print(f"after append(4): {q}")
    q.appendleft(0)
    print(f"after appendleft(0): {q}")

    # Read
    print(f"left q[0] = {q[0]}, right q[-1] = {q[-1]}")

    # Update
    q[2] = 99
    print(f"after q[2] = 99: {q}")

    # Delete
    left_val = q.popleft()
    print(f"after popleft(): {q}")
    right_val = q.pop()
    print(f"after pop(): {q}")
    print(f"popleft = {left_val}, pop = {right_val}")


def main() -> None:
    demo_list()
    demo_tuple()
    demo_dict()
    demo_set()
    demo_string()
    demo_deque()


if __name__ == "__main__":
    main()
