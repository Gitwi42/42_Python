
def ft_count_harvest_iterative():
    limit = int(input("Days until harvest: "))
    day = 1
    while day <= limit:
        print(f"Day {day}")
        day += 1
    print("Harvest time!")
