"""paarths file but just using it for testing purposes""" 

DAILY_LIMITS = {
    1: 150,
    2: 130,
    3: 100,
    4: 85,
    5: 70,
    6: 50,
}


def get_daily_limit_per_person(level):
    if level == 1:
        return 150

    elif level == 2:
        return 130

    elif level == 3:
        return 100

    elif level == 4:
        return 85

    elif level == 5:
        return 70

    elif level == 6:
        return 50

    else:
        raise ValueError(f"Unknown restriction level: {level}")
        #return DAILY_LIMITS[level]