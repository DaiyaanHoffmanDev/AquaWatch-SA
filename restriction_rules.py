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
    if level not in DAILY_LIMITS:
        raise ValueError(f"Unknown restriction level: {level}")
    return DAILY_LIMITS[level]