def total_usage(readings):
    """Add up a list of litre readings, e.g. [120, 80, 200] -> 400."""
    return sum(readings)


def usage_per_person(total_litres, number_of_people):
    """Litres used by each person on average."""
    if number_of_people <= 0:
        raise ValueError("number_of_people must be at least 1")
    if total_litres < 0:
        raise ValueError("total_litres cannot be negative")
    return total_litres / number_of_people


def percent_of_limit(litres_per_person, limit_per_person):
    """How much of the daily limit has been used, as a percentage."""
    if limit_per_person <= 0:
        raise ValueError("limit_per_person must be above 0")
    return litres_per_person / limit_per_person * 100