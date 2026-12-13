"""Lab 3 solution - Lists, loops, slicing, comprehensions, tuples (Ch. 3-4)"""
scores = [88, 92, 79, 65, 95, 72, 88]

# Task 1: basic stats with built-ins (Java: loop or streams)
print("count:", len(scores), " max:", max(scores), " min:", min(scores))
print(f"average: {sum(scores) / len(scores):.2f}")

# Task 2: sorted() returns a NEW list; .sort() changes the list in place and returns None
ranked = sorted(scores, reverse=True)
print("ranked :", ranked)
print("scores :", scores)          # unchanged

# Task 3: slicing - top 3, bottom 2, every other one
print("top 3   :", ranked[:3])
print("bottom 2:", ranked[-2:])
print("every 2nd:", ranked[::2])

# Task 4: list comprehension - curve everyone by 5, cap at 100
curved = [min(s + 5, 100) for s in scores]
print("curved :", curved)

# Task 5: comprehension with a filter - who passed (>= 70)?
passing = [s for s in scores if s >= 70]
print("passing:", passing)

# Task 6: aliasing vs copying (same as Java: two variables, one object)
alias = scores           # same list object
copy = scores[:]         # new list (also: list(scores), scores.copy())
alias.append(100)
print("scores after alias.append:", scores)   # 100 shows up here too
print("copy is unaffected       :", copy)
print("alias is scores?", alias is scores, "| copy is scores?", copy is scores)

# Task 7: tuples - fixed, immutable records; unpack them in a for loop
students = [("Ana", 91), ("Ben", 78), ("Chen", 85)]
for name, score in students:           # tuple unpacking
    print(f"{name:<5} {score}")
# students[0][1] = 95                  # TypeError: tuples are immutable

# Task 8: range() replaces the counting for-loop
for i in range(len(students)):         # Java: for (int i = 0; i < n; i++)
    print(i, students[i][0])
for i, (name, _) in enumerate(students, start=1):   # the Pythonic way
    print(i, name)
