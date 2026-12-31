from collections import Counter, defaultdict
import copy
import json


def line_total(order):
    order_id, user, sku, qty, price = order
    return order_id, user, sku, qty, price

def total_value(order):
    _order_id, _user, _sku, qty, price = order
    return qty * price

orders = [
    (1001, "ana", "A100", 2, 45.0),
    (1002, "bo",  "B200", 1, 19.5),
    (1003, "ana", "B200", 3, 19.5),
    (1004, "cy",  "A100", 1, 45.0),
    (1005, "bo",  "C300", 5,  3.0),
    (1006, "ana", "A100", 1, 45.0),
]
catalog = {
    "A100": {"name": "Keyboard", "tags": {"usb", "office"}},
    "B200": {"name": "Mouse",    "tags": {"usb"}},
    "C300": {"name": "Cable",    "tags": {"usb", "cheap"}},
}

orders_before = copy.deepcopy(orders)
catalog_before = copy.deepcopy(catalog)

# Unpack tuples
print("\nUnpack tuples")

for order_id, user, sku, qty, price in orders:
    print(order_id, user, sku, qty, price)

for order in orders:
    print(line_total(order))

# Dict of lists (group)
print("\nDict of lists (group)")
# Dict of lists: find a user's group by key, keep their orders in sequence.

by_user = defaultdict(list)

for order in orders:
    by_user[order[1]].append(order)

print(by_user)

for user, user_orders in by_user.items():
    print(user, [order[0] for order in user_orders])

# Dict of numbers (aggregate):
print("\nDict of numbers (aggregate)")
# Dict of numbers: one running total per key.

revenue = defaultdict(float)
units = defaultdict(int)

for _, user, sku, qty, price in orders:
    revenue[user] += qty * price
    units[sku] += qty

print(sorted(revenue.items(), key=lambda kv: kv[1], reverse=True))

# Sets (unique and compare)
print("\nSets (unique and compare)")
# Dict of sets: a repeat buyer counts once, and sets compare directly.

buyers_of = defaultdict(set)
for _, user, sku, _, _ in orders:
    buyers_of[sku].add(user)

print("both A100 and B200: ", buyers_of["A100"] & buyers_of["B200"])
print("A100 but not B200: ", buyers_of["A100"] - buyers_of["B200"])
print("all buyers: ", sorted(set().union(*buyers_of.values())))

# Sets inside a dict
print("\nSets inside a dict")
# Sets: tag membership and subset tests.

print("sku with is usb: ", [sku for sku, item in catalog.items() if "usb" in item["tags"]])
print("sku with usb and cheap: ", [sku for sku, item in catalog.items() if {"usb", "cheap"} <= item["tags"]])
print("all tags:", {tag for item in catalog.values() for tag in item["tags"]})

# Tuples as keys
print("\nTuples as keys")
# Tuple keys in a Counter: (user, sku) is hashable and means one thing.

pair_counts = Counter((user, sku) for _, user, sku, _, _ in orders)
print("busiest pair:", pair_counts.most_common(1))

# Lists (ordered output)
print("\nLists (ordered output)")
# List: ranking and original sequence both depend on order.

top_three = sorted(orders, key=total_value, reverse=True)[:3]
print(top_three)

ana_ids = [order_id for order_id, user, *_ in orders if user == "ana"]
print("ana:", ana_ids, "first two:", ana_ids[:2], "last one:", ana_ids[-1:])

# Nested output
print("\nNested output")

report = {}

for order in orders:
    order_id, user, sku, qty, price = order

    if user not in report:
        report[user] = {
            "orders": [],
            "revenue": 0,
            "skus": set()
        }

    report[user]["orders"].append(order_id)
    report[user]["revenue"] += qty * price
    report[user]["skus"].add(sku)

print(json.dumps(report, indent=2, default=sorted))

# json has no set type. default= is called for objects it cannot serialize,
# and sorted() turns each set into a list in a repeatable order.

# Mutation safety
print("\nMutation safety")

print(orders)
print(catalog)

print("orders unchanged: ", orders == orders_before)
print("catalog unchanged: ", catalog == catalog_before)

# Convert between types
print("\nConvert between types")

skus = [order[2] for order in orders] # or list(catalog.keys())

print("list:        ", skus)
print("set:         ", set(skus), "| gain: unique, fast lookup | lose: order, duplicates")
print("counts:      ", dict(Counter(skus)), "| gain: frequency per SKU | lose: positions")
print("sorted tuple:", tuple(sorted(skus)), "| gain: ordered, hashable | lose: original order, mutability")

# Answers:

# 1) Which collection for each step? 
# Step	               Choice	        Reason
# Grouping	           dict of lists	direct access by user, order preserved
# Uniqueness	       set	            duplicates ignored, supports set algebra
# Composite keys	   tuple	        hashable
# Ordered results	   list	            positions and slicing
# Fixed records	       tuple            fixed shape, unpacks cleanly

# 2) Which step would slow down with a list? 
# Collecting unique buyers: each user not in list check scans the list, up to O(n²) overall. 
# Comparing two buyer lists becomes O(n × m). Grouping or totalling by searching a list of pairs degrades the same way.

# 3) Where did mutability bite, and where did immutability protect? 
# In this pipeline nothing was mutated by accident. 
# The classic bites are in exercise 1: the backup alias, the shallow copy, and the default argument. 
# Tuples protect the order records from field reassignment. The outer orders list and the catalog dicts are still mutable.