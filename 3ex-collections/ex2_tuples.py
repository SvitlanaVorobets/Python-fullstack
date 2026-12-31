import collections
import sys

def bounding_box(points):
    """Return (min_lat, min_lon, max_lat, max_lon)."""
    lats = [lat for lat, _ in points]
    lons = [lon for _, lon in points]
    return min(lats), min(lons), max(lats), max(lons)

office = (50.45, 30.52)          # (latitude, longitude)
stops = [(50.45, 30.52), (49.84, 24.03), (46.48, 30.73)]

# Create
literal = (1, 2, 3, 4)
from_list = tuple([1, 2])
single = (9,)
packed = 1, 2, 3

print(type((5)), type((5,))) # Parentheses alone only group an expression; the comma makes the tuple.

# Access
print("\nAccess")

print(office[0], office[-1], stops[0][:1])
numbers = (1, 2, 2, 3)
print("count(2):", numbers.count(2), "index(2):", numbers.index(2))

# Immutability
print("\nImmutability")

try:
    office[0] = 0
except TypeError as error:
    print("TypeError:", error)

t = ([1, 2], 3)
t[0].append(4)
print(t) # the tuple holds the list object which is muttable

# Unpacking
print("\nUnpacking")

lat, lon = office
print(lat, lon)
a, b = "first", "second"
a, b = b, a
print(a, b)

first, *middle, last = stops
print(first, middle, last)

for lat, lon in stops:
    print(lat, lon)

for lat, _ in stops:
    print(lat)

# Return multiple values
print("\nReturn multiple values")

min_lat, min_lon, max_lat, max_lon = bounding_box(stops)
print(min_lat, min_lon, max_lat, max_lon)

# Named access
print("\nNamed access")

Point = collections.namedtuple("Point", "lat lon")
office = Point(*office)
stops = [Point(*stop) for stop in stops]

print("p.lat:", office.lat, "p[0]:", office[0])

# Tuple versus list in practice
print("\nTuple versus list in practice")

city = ({(50.45, 30.52): "Kyiv"})
print(city[office])

try:
    city[[50.45, 30.52]] = "Kyiv"
except TypeError as error:
    print("TypeError:", error)

print(sys.getsizeof((1, 2, 3)))
print(sys.getsizeof([1, 2, 3]))

# Sorting tuples
print("\nSorting tuples")

print(sorted(stops, key=lambda p: (p.lat, p.lon)))
print(sorted(stops, key=lambda p: (p.lat, -p.lon)))

# Answers
# 1) Why can ([1, 2], 3) change? 
# The tuple's references are fixed: slot 0 always points to the same list. The list itself is still mutable

# 2) Three uses for a tuple, one for a list. 
# Tuple: a coordinate, a composite dictionary key, several return values 
# List: a collection that grows and shrinks, such as a playlist

# 3) Why can a tuple be a dict key or set member, and a list cannot? 
# Both structures find items by hash, which must not change while the item is stored. 
# A list is mutable, so it has no hash. 
# In other hand, a tuple is immutable and hashable (only if everything inside is also immutable: ([1, 2], 3) cannot be a key).

# 4) What does a, b = b, a do? 
# The right side is evaluated first, holding both current objects, then they are assigned to the names on the left. 
# The interpreter's stack does the job of the temporary variable.