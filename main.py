items = ["Apple", "Guava", "Mango", "Banana", "Kiwi"]

print("Total elements:", len(items))
print("Starting element:", items[0])
print("Ending element:", items[-1])

items += ["Papaya"]
print("List now:", items)

items.remove("Guava")
print("List now:", items)

items = sorted(items)
print("Sorted list:", items)

items.pop(1)
print("List now:", items)

items = items[::-1]
print("Reversed list:", items)

print("Multiplied list:", items * 2)

items = items[:4]
print("Sliced list:", items)

items = []
print("Final list:", items)
