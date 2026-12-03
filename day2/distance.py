# Waypoints appear in a repeating pattern of six colors:
# red (r) 
# orange (o) 
# yellow (y) 
# green (g) 
# blue (b)
# violet (v)

waypoint_map = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
size = len(waypoint_map)
program = None

test1 = ['r', 'o', 'y', 'g', 'b', 'v']
test2 = ['v', 'b', 'g', 'y', 'o', 'r']
test3 = ['v', 'v', 'v', 'v', 'v', 'v']

with open("daytwoinput.txt", "r", encoding="utf-8") as file:
    for line in file:
        program = list(line.strip())

robot_position = 0
total_distance = 0

for waypoint in program:
    # Calculate trip(waypoint A to waypoint B) distance
    trip = 0
    if waypoint_map[waypoint] == robot_position:
        total_distance += size
    else:
        trip = ((waypoint_map[waypoint] - robot_position) % size)
        total_distance += trip

    # Update robot position
    robot_position = waypoint_map[waypoint]


print(total_distance)
