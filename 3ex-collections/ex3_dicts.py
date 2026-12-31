from collections import Counter, defaultdict
import json

def restock(inventory, sku, amount):
    """Add stock in place and return the new quantity."""
    inventory[sku]["qty"] += amount
    return inventory[sku]["qty"]

inventory = {
    "A100": {"name": "Keyboard", "price": 45.0, "qty": 12, "tags": ["usb", "office"]},
    "B200": {"name": "Mouse",    "price": 19.5, "qty": 0,  "tags": ["usb"]},
}

# Create
print("\nCreate")

print({"name": "Mouse", "qty": 0})
print(dict(name="Mouse", qty=0))
keys, values = ["name", "qty"], ["Mouse", 0]
print(dict(zip(keys, values)))
print(dict.fromkeys(["a", "b"], 0))
print({i: i for i in range(10)})

# Access
print("\nAccess")

print(inventory["A100"]["name"])
print(inventory.get("Z999"))
print(inventory.get("Z999", {}))

try:
    inventory["Z999"] # It's better to use [] when the key must exist
except KeyError as error:
    print("KeyError:", error)

# Add and update
print("\nAdd and update")

inventory["C300"] = {"name": "Cable", "price": 3.0, "qty": 50, "tags": ["usb"]}
inventory["C300"]["price"] = 3.5
inventory.update({"D400": {"name": "Monitor", "price": 60.0, "qty": 4, "tags": ["usb"]}})
inventory = inventory | {"E500": {"name": "Hub", "price": 25.0, "qty": 7, "tags": ["usb"]}}
inventory.setdefault("F600", {"name": "Stand", "price": 30.0, "qty": 2, "tags": []})
inventory.setdefault("A100", {"name": "ignored"})   # exists, so nothing changes

# Remove
print("\nRemove")

print(inventory.pop("F600")["name"])      # raises KeyError if missing
print(inventory.pop("Z999", None))        # never raises
del inventory["E500"]                     # raises KeyError if missing
print(inventory.popitem())                # last inserted; raises only if empty

# Methods
print("\nMethods")

print(inventory.keys())
print(inventory.values())
print(inventory.items())

inventory["G700"] = {"name": "Dock", "price": 99.0, "qty": 1, "tags": []}

print(inventory.keys())
print(inventory.values())
print(inventory.items())

print("A100" in inventory, len(inventory))

# Iterate
print("\nIterate")

for key in inventory:
    print(key)

for value in inventory.values():
    print(value)

for item in inventory.items():
    print(item)

print([product["name"] for product in inventory.values() if product["qty"] > 0])
print(sum(p["price"] * p["qty"] for p in inventory.values()))

# Nested
print("\nNested")

print(restock(inventory, "B200", 10))
inventory["B200"]["tags"].append("wireless")
print(json.dumps(inventory, indent=2))

# Valid keys
print("\nValid keys")

for key in ["x", 42, (1, 2), True, [1, 2], {"a": 1}]:
    try:
        {key: "ok"}
        print(repr(key), "works")
    except TypeError as error:
        print(repr(key), "call TypeError:", error)
# list and dict will call TypeError

d = {1: "a"}
# 1 == True == 1.0 and all three hash alike, so they are the same key
print(d[1], d[True], d[1.0])

# Counting pattern
print("\nCounting pattern")

sentence = "python is fun and python is powerful and python is easy"
words = sentence.split()

counter_if = {}

for word in words:
    if word in counter_if:
        counter_if[word] += 1
    else:
        counter_if[word] = 1

print(counter_if)

counter_get = {}

for word in words:
    counter_get[word] = counter_get.get(word, 0) + 1

print(counter_get)

counter = Counter(words)
print(counter)
print(counter.most_common(3))

# Grouping pattern
print("\nGrouping pattern")

fruit = ["apple", "banana", "avocado", "cherry", "blueberry"]

grouped = {}
for word in fruit:
    grouped.setdefault(word[0], []).append(word)

grouped_dd = defaultdict(list)
for word in fruit:
    grouped_dd[word[0]].append(word)

print(grouped)
print(dict(grouped_dd))

# Answers
# 1) How does lookup take roughly constant time? 
# Python hashes the key, uses the hash to pick a slot in a table, and compares the key found there

# 2) Why must keys be hashable? 
# The hash decides where the entry lives. If a key's value changed, the entry would be in the wrong place. Lists and dicts are mutable and compare by contents, so Python gives them no hash.

# 3) Are dicts "lists of pairs" because they keep order? 
# No. They remember insertion order but have no positional indexing. Finding a key by its value, or reaching the k-th item, is still O(n).

# 4) What if to add or remove keys while iterating? 
# Changing the size raises RuntimeError. Iterate over a copy, for k in list(d):, or build a new dict with a comprehension.