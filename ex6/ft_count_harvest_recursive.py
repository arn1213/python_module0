def count_days(current_day, harvest_days):
    print("Day", current_day)
    if current_day == harvest_days:
        print("Harvest time!")
    else:
        count_days(current_day + 1, harvest_days)


def ft_count_harvest_recursive():
    harvest_days = int(input("Days until harvest: "))
    count_days(1, harvest_days)
