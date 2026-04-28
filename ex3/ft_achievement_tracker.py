import random


achievements = {'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner', 'Survivor',
                    'Master Explorer', 'Treasure Hunter', 'Unstoppable', 'First Steps', 'Collector Supreme',
                    'Untouchable', 'Sharp Mind', 'Boss Slayer'}


def gen_player_achievements(achievements):
    num = random.randint(1, len(achievements))
    person = random.sample(list(achievements), num)
    return set(person)


print('=== Achievement Tracker System ===')
print('Player Alice: ', end='')
alice = gen_player_achievements(achievements)
print(alice)
print('Player Bob: ', end='')
bob = gen_player_achievements(achievements)
print(bob)
print('Player Charlie: ', end='')
charlie = gen_player_achievements(achievements)
print(charlie)
print('Player Dylan: ', end='')
dylan = gen_player_achievements(achievements)
print(dylan)
print()
print(f'All distinct achievements: {alice | bob | charlie | dylan}')
print()
print(f'Common achievements: {alice & bob & charlie & dylan}')
print()
print(f'Only Alice has: {alice.difference(bob, charlie, dylan)}')
print(f'Only Bob has: {bob.difference(alice, charlie, dylan)}')
print(f'Only Charlie has: {charlie.difference(bob, alice, dylan)}')
print(f'Only Dylan has: {dylan.difference(bob, charlie, alice)}')
print()
print(f'Alice is missing: {achievements.difference(alice)}')
print(f'Bob is missing: {achievements.difference(bob)}')
print(f'Charlie is missing: {achievements.difference(charlie)}')
print(f'Dylan is missing: {achievements.difference(dylan)}')
