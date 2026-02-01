from random import randint

def roll_dice(sides):
    return randint(1,sides)

def stat_roll():
    roll_1 = roll_dice(6)
    roll_2 = roll_dice(6)
    roll_3 = roll_dice(6)
    roll_4 = roll_dice(6)

    four_rolls = [roll_1, roll_2, roll_3, roll_4]
    four_rolls = sorted(four_rolls)
    four_rolls = four_rolls[1:4]

    return four_rolls


for i in range(0,6):
    stats = sorted(stat_roll())
    stats_total = 0

    for stat in stats:
        stats_total += stat

    print(f"Stat roll #{i+1} {stats_total}")