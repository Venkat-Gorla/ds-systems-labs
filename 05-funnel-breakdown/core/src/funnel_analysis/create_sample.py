import pandas as pd


def has_ordered_funnel(time_ordered_user_item_events):
    """
    Check whether time-ordered events for one user-item pair contain
    view → addtocart → transaction.
    """
    required_events = ["view", "addtocart", "transaction"]

    position = 0

    for event in time_ordered_user_item_events:
        if event == required_events[position]:
            position += 1

            if position == len(required_events):
                return True

    return False


def get_time_ordered_user_item_events(bucket_events):
    """
    Group bucket events by user-item pair and return time-ordered
    event names for each pair.
    """
    ordered_events = bucket_events.sort_values(
        ["visitorid", "itemid", "timestamp"]
    )

    return (
        ordered_events
        .groupby(["visitorid", "itemid"])["event"]
        .apply(list)
        .to_dict()
    )


def find_users_with_ordered_funnel(
    bucket_events: pd.DataFrame,
) -> set[int]:
    """
    Find users with at least one same-item, time-ordered
    view → addtocart → transaction journey.
    """
    time_ordered_user_item_events = get_time_ordered_user_item_events(
        bucket_events
    )

    users_with_funnel = set()

    for (visitorid, itemid), event_names in time_ordered_user_item_events.items():
        if has_ordered_funnel(event_names):
            users_with_funnel.add(visitorid)

    return users_with_funnel
