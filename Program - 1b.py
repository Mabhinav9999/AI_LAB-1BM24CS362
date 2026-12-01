
rooms = {'A': 'Dirty', 'B': 'Dirty'}
location = 'A'

def simple_reflex_agent(location):
    if rooms[location] == 'Dirty':
        return 'Suck'
    elif location == 'A':
        return 'Right'
    else:
        return 'Left'

def goal_based_agent():
    for room in rooms:
        global location
        location = room
        if rooms[location] == 'Dirty':
            print("Cleaning room", location)
            rooms[location] = 'Clean'
    print("Goal achieved: All rooms are clean!")

print("Simple Reflex Agent:")
for _ in range(4):
    action = simple_reflex_agent(location)
    print("Location:", location, "| Action:", action)

    if action == 'Suck':
        rooms[location] = 'Clean'
    elif action == 'Right':
        location = 'B'
    else:
        location = 'A'

print("\nGoal-Based Agent:")
goal_based_agent()
print("Final Room Status:", rooms)
