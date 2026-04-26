import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        try:
            a = (input("Enter new coordinates as floats in" +
                 "format 'x,y,z': ").split(','))
            if len(a) != 3:
                raise ValueError('syntax')
            return (float(a[0]), float(a[1]), float(a[2]))
        except ValueError as e:
            if 'syntax' in str(e):
                print("Invalid syntax")
            else:
                print(f"Error on parameter 'abc': {e}")


print("=== Game Coordinate System ===")
print("Get a first set of coordinates")
first = get_player_pos()
print(f"Got a first tuple: {first}")
print(f"It includes: X={first[0]}, Y={first[1]}, Z={first[2]}")
sqrt1 = math.sqrt((first[0]-0)**2 + (first[1]-0)**2 + (first[2]-0)**2)
sqrt1 = round(sqrt1, 4)
print(f"Distance to center: {sqrt1}")
print()
print("Get a second set of coordinates")
second = get_player_pos()
sqrt2 = math.sqrt(
      (second[0]-first[0])**2 +
      (second[1]-first[1])**2 + (second[2]-first[2])**2)
sqrt2 = round(sqrt2, 4)
print(f"Distance between the 2 sets of coordinates: {sqrt2}")
