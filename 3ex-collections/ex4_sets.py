import timeit

def can_escalate(role_a, role_b):
    """Permissions role_b has that role_a lacks."""
    return role_b - role_a

admin  = {"read", "write", "delete", "audit"}
editor = {"read", "write", "comment"}
viewer = {"read", "comment"}

# Create
print("\nCreate")

print({1, 2, 2, 3})
print(set([1, 2, 2, 3]))
print(set("hello"))
print(set(), type({}))
try:
    {[1, 2]}
except TypeError as error:
    print("TypeError: ", error)

# Unique values
print("\nUnique values")

items = {3, 1, 3, 2, 1}
for _ in range(3):
    print(set(items))

print("ordered: ", list(dict.fromkeys(items)))

# Membership
print("\nMembership")

print("write" in editor)

some_list = list(range(1_000_000))
some_set = set(some_list)
target = 999_999

list_time = timeit.timeit(lambda: target in some_list, number=100)
set_time = timeit.timeit(lambda: target in some_set, number=100)
print(f"list {list_time:.4f}s, set {set_time:.6f}s")

# Add and remove
print("\nAdd and remove")

perms = set(viewer)
perms.add("write")
perms.update(["delete", "audit"])
perms.remove("audit")
perms.discard("missing")          # silent

try:
    perms.remove("missing")       # raises
except KeyError as error:
    print("KeyError:", error)

popped = perms.pop()
print(perms)

# Union
print("\nUnion")

print(admin | editor | viewer)
print(admin.union(editor, viewer))

# Intersection
print("\nIntersection")

print(editor & viewer)
print(editor.intersection(viewer))

# Difference
print("\nDifference")

print("admin - editor:", (admin - editor))
print("editor - admin:", (editor - admin))
print("editor ^ viewer:", (editor ^ viewer))

# a - b keeps what is in a and not in b, so swapping them asks a different question.

# Relations
print("\nRelations")

print(viewer <= editor, viewer.issubset(editor), admin.isdisjoint({"x"}))
print(can_escalate(viewer, editor))

# Audit report
print("\nAudit report")

users = {"ana": editor, "bo": viewer, "cy": admin}

print("delete: ", [name for name, perms in users.items() if "delete" in perms])
print("admin only: ", admin - (editor | viewer))
print("shared by all: ", admin & editor & viewer)

# Set versus list
print("\nSet versus list")

print("""
Ordered output:           list
Duplicates allowed:       list
Fast membership:          set
Set algebra:              set
Indexing/slicing:         list""")

# Answers:
# 1) Why are set operations and in roughly constant time per element, and what is the cost? 
# Sets use a hash table, so each element is located by its hash. The cost is extra memory, hashable elements only, and no order or indexing

# 2) Why can a set hold a tuple but not a list? A tuple of hashable values has a stable hash. A list has none.

# 3) When would you use a frozenset? When a set must be a dict key or a member of another set, or a fixed constant such as a role's permissions.

# 4) return list(set(a) & set(b)) This is O(n + m) on average instead of O(n × m). It drops duplicates and order.