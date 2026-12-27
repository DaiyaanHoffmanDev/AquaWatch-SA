"""dam level test data. No outside dependencies."""


def get_dam_data():
    """Return today dam information as a dictionary."""
    return {
        "date": "2026-12-15",
        "dam_level_percent": 58.3,   # how full the dams is
        "restriction_level": 3,     # current restriction lvl
    }