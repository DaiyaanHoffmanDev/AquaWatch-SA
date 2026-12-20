from dam_restrictions_data import get_dam_data
from restriction_rules import get_daily_limit_per_person
from usage_calculator import usage_per_person, percent_of_limit
from notifier import send_alert

WARNING_PERCENT = 80  # give a warning if user uses more than 80% of the limit


def check_usage(total_litres, number_of_people, restriction_level):
    """Compare usage with the limit"""
    limit = get_daily_limit_per_person(restriction_level)
    per_person = usage_per_person(total_litres, number_of_people)
    percent = percent_of_limit(per_person, limit)

    if percent > 100:
        status = "OVER"
    elif percent >= WARNING_PERCENT:
        status = "WARNING"
    else:
        status = "OK"

    return {
        "status": status,
        "litres_per_person": round(per_person, 1),
        "limit_per_person": limit,
        "percent_of_limit": round(percent, 1),
        "restriction_level": restriction_level,
    }


def run(total_litres, number_of_people):
    """Get today's data, check usage  and send an alert if necessary."""
    dam = get_dam_data()
    result = check_usage(total_litres, number_of_people, dam["restriction_level"])

    if result["status"] != "OK":
        message = (
            f"{result['status']}: using {result['litres_per_person']} L per person "
            f"({result['percent_of_limit']}% of the {result['limit_per_person']} L "
            f"limit at restriction level {result['restriction_level']})."
        )
        send_alert(message)

    return result


if __name__ == "__main__":
    # test data for a house hold of 4 people 
    for litres in (200, 340, 500):
        print(litres, "litres ->", run(litres, 4))