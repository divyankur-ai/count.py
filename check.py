bhai = {
    "dost" : 3,
    "yaar" : 2,
    "pyar" : 2,
    "bhaichara" : 2,
}
friend_ship = 2
count = 0
for value in bhai:
    if bhai[value] == friend_ship:
        count += 1

print(f"Frequency of {friend_ship} is: {count}")