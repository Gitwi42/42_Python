
def ft_count_harvest_recursive(day=1, limit=None):
    if day == 1:
        limit = int(input("Days until harvest: "))
    if day <= limit:
        print(f"Day {day}")
        ft_count_harvest_recursive(day + 1, limit)
    else:
        print("Harvest time!")
