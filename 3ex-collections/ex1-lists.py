import copy

def add_track_incorrect(track, tracks=[]):
    tracks.append(track)
    return tracks

def add_track(track, tracks=None):
    if tracks is None:
        tracks = []
    tracks.append(track)
    return tracks

def with_bonus(tracks):
    """Return a new list; the argument is left untouched"""
    return tracks + ["Bonus"]

playlist = ["Blue", "Alpha", "Delta", "Charlie", "Echo"]
backup = playlist

# Create
ratings = [4, 5, 3, 5, 2]
ratings = list((4, 5, 3, 5, 2))
history = []

# Access
print("\nAccess")

print(playlist[0], playlist[-1], playlist[-2])

# Update
print("\nUpdate")

playlist[0] = "Bravo"
print(len(playlist))
playlist[1:3] = ["Orange", "Mambo Italiaono", "Bamboleo"]
print(len(playlist))

# Add and remove
print("\nAdd and remove")

playlist.append("Carmen")
playlist.insert(0, "March")
playlist.extend(["Symphony", "Nocturne"])
history.append(playlist.pop()) 
playlist.remove("Carmen") # remove() returns None
history.append("Carmen")

try:
    playlist.remove("Linkin Park")
    history.append("Linkin Park") #skipped because of error
except ValueError as error:
    print("ValueError:", error)

print("playlist: ", playlist)
print("history: ", history)

# Slice
print("\nSlice")

print(playlist[0:3]) # or playlist[:3]
print(playlist[::2])
print(playlist[::-1])

# Methods
print("\nMethods")

print(ratings.count(5))
print(ratings.index(5))
print(ratings.reverse(), ratings) # return None
print(ratings.sort(), ratings) # return None

# Iterate
print("\nIterate")

for number, track in enumerate(playlist, start=1):
    print(number, track)

for track, rating in zip(playlist, ratings):
    print(track, rating)

top = [t for t, r in zip(playlist, ratings) if r >= 4]
print(top)

# Sort
print("\nSort")

alphabetical = sorted(playlist)
print(alphabetical)

playlist.sort(key=lambda song: (len(song), song))
print(playlist)

# Copy
print("\nCopy")

print(backup)
backup = playlist[:]
backup = playlist.copy()
backup = list(playlist)
print(id(playlist) == id(backup))

# Nested
print("\nNested")

albums = [["Alpha", "Bravo"], ["Charlie"], []]
print("total: ", sum(len(album) for album in albums))
print("flat: ", [track for album in albums for track in album])

shallow = albums.copy()
shallow[0].append("Delta")
print(albums)

albums = [["Alpha", "Bravo"], ["Charlie"], []]
deep = copy.deepcopy(albums)
deep[0].append("Delta")
print(albums)

# Mutability in a function
print("\nMutability in a function")

add_track_incorrect("one")
add_track_incorrect("two")
print("result: ", add_track_incorrect("three"))

add_track("one")
add_track("two")
print("result: ", add_track("three"))

original = ["one", "two"]
print("with_bonus:", with_bonus(original), "original:", original)

# Answers:
# 1) Why did backup change, and what does backup is playlist print? 
# backup = playlist binds a second name to the same list; nothing is copied. Before the fix, backup is playlist prints True

# 2) Which operations are O(1) and which are O(n)?
# O(1): lst[i], lst[i] = x, len, append , pop() from the end
# O(n): x in lst, index, count, remove, pop(0), insert, reverse, copy
# insert(0, x) is O(n) because every element shifts one place

# 3) Why is x = lst.sort() None? 
# sort reorders the list in place and returns None, by convention for mutating methods
# sorted takes any iterable and returns a new list