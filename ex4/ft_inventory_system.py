import sys

max1 = None
min1 = None
maxname = None
minname = None
print('=== Inventory System Analysis ===')
dictionary: dict[str, int] = {}


def pars(dictionary: dict[str, int]) -> None:
    for n in sys.argv[1:]:
        try:
            a = n.split(':')
            if len(a) != 2:
                raise ValueError('invalid')
            key: str = a[0]
            value: int = int(a[1])
            for check in list(dictionary.keys()):
                if key == check:
                    raise ValueError("redundant")
            dictionary.update({key: value})
        except ValueError as e:
            if e.args[0] == 'redundant':
                print(f"Redundant item '{key}' - discarding")
            elif e.args[0] == 'invalid':
                print(f"Error - invalid parameter '{n}'")
            else:
                print(f"Quantity error for '{key}': {e}")


pars(dictionary)
for keys in dictionary.keys():
    if max1 is None or dictionary[keys] > max1:
        max1 = dictionary[keys] 
        maxname = keys
for keys in dictionary.keys():
    if min1 is None or dictionary[keys] < min1:
        min1 = dictionary[keys]
        minname = keys
print(f"Got inventory: {dictionary}")
print(f"Item list: {list(dictionary.keys())}")
print(f'Total quantity of the {len(list(dictionary.values()))}'
      f'items: {sum(dictionary.values())}')
for n in dictionary:
    print(f"Item {n} represents {round(dictionary[n]
          / sum(dictionary.values()) * 100, 1)}%")
print(f"Item most abundant: {maxname} with quantity {max1}")
print(f"Item least abundant: {minname} with quantity {min1}")
dictionary.update({'magic_item': 1})
print(f'Updated inventory: {dictionary}')
