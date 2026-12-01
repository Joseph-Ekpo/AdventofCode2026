# Analyze your list of IDs. What do you get if you multiply together the three IDs which appear most often?
# https://adventofcode.com/2026/day/1/input


containers = {}

# open the input file, read and count container IDs
with open("dayoneinput.txt", 'r', encoding="utf-8") as file:
    for line in file:
        item = line.strip()
        if item in containers:
            containers[item] += 1
        else:
            containers[item] = 1

# sort containers by frequency
sorted_containers = dict(sorted(containers.items(), key=lambda item: item[1]))
top_three_most_common = list(sorted_containers.keys())[-3:]
top_three_least_common = list(sorted_containers.keys())[:3]

# Calculate
result_part1 = 1 # part 1
result_part2 = 1 # part 2
for item in top_three_most_common:
    result_part1 *= int(item)

for item in top_three_least_common:
    result_part2 *= int(item)

print(result_part1)
print(result_part2)