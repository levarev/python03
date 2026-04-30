from typing import Generator
import random


players = ["alice", "bob", "charlie", "dylan"]
actions = ["run", "move", "swim", "climb", "grab",
           "release", "eat", "sleep", "use"]


def gen_event(players: list[str], actions:
              list[str]) -> Generator[list[str], None, None]:
    while True:
        a = [random.choice(players), random.choice(actions)]
        yield a


def consume_event(a: list[list[str]]) -> Generator[list[str], None, None]:
    while a:
        yield a.pop(random.randint(0, len(a) - 1))


g = gen_event(players, actions)
a: list[list[str]] = []
for n in range(1, 1001):
    event = next(g)
    print(f"Event {n}: Player {event[0]} did action {event[1]}")
for n in range(10):
    a.append(next(g))
d = consume_event(a)
print(f'Built list of 10 events: {a}')
for n in range(10):
    print(f"Got event from list: {next(d)}")
    print(f"Remains in list: {a}")
