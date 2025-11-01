# 🧠 Topic: collections module
# Provides extra data structures: Counter, deque, namedtuple, defaultdict

from collections import Counter, deque, namedtuple, defaultdict

# Counter
nums = [1, 2, 2, 3, 3, 3]
count = Counter(nums)
print("Counter:", count)

# deque (double-ended queue)
dq = deque([1, 2, 3])
dq.append(4)
dq.appendleft(0)
print("Deque:", dq)
dq.pop()
dq.popleft()
print("Modified Deque:", dq)

# namedtuple
Person = namedtuple("Person", ["name", "age"])
p1 = Person("Aditya", 21)
print("NamedTuple:", p1.name, p1.age)

# defaultdict
d = defaultdict(int)
d["apple"] += 1
d["banana"] += 2
print("DefaultDict:", dict(d))
