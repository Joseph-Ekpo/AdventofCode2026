# Waypoints appear in a repeating pattern of six colors:
# red (r)
# orange (o)
# yellow (y)
# green (g)
# blue (b)
# violet (v)

wps = ['r', 'o', 'y', 'g', 'b', 'v']
waypoint_map = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

total_distance = 0

with open("daytwoinput.txt", 'r', encoding='utf-8') as file:
    for line in file:
        program = list(line.strip())

# Get frequency count
waypoint_frequency = {}

for waypoint in program:
    waypoint_frequency[waypoint] = waypoint_frequency.get(waypoint, 0) + 1

# Initialize variables
current = 0
distance = 6
total_distance = 0

while len(waypoint_frequency) > 0:

    if wps[current] in waypoint_frequency:

        # Exhaust the current color
        total_distance += distance + 6 * (waypoint_frequency[wps[current]] - 1)

        # Remove the exhausted color
        del waypoint_frequency[wps[current]]

        # Examine the next furthest color
        current = (current - 1) % 6
        distance = 5

    else:

        # Skip unavailable color
        current = (current - 1) % 6
        distance -= 1

print(total_distance)


def calculate_distance(program):
    size = len(program)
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

    return total_distance


