import pandas as pd


def has_ordered_events(ordered_events, required_events):
    position = 0

    for event in ordered_events:
        if event == required_events[position]:
            position += 1

            if position == len(required_events):
                return True

    return False


def has_ordered_funnel(time_ordered_user_item_events):
    """
    Check whether time-ordered events for one user-item pair contain
    view → addtocart → transaction.
    """
    required_events = ["view", "addtocart", "transaction"]

    return has_ordered_events(
        time_ordered_user_item_events,
        required_events,
    )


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
    user_funnel_counts = count_ordered_funnels_per_user(bucket_events)

    return set(user_funnel_counts.keys())


def get_ordered_funnel_user_events(
    df: pd.DataFrame,
    user_buckets: dict[int, str],
) -> pd.DataFrame:
    """
    Return all event history for users with a valid same-item,
    time-ordered view → addtocart → transaction journey.
    """
    target_bucket = "view_addtocart_transaction"

    target_users = {
        visitorid
        for visitorid, bucket in user_buckets.items()
        if bucket == target_bucket
    }

    bucket_events = df[df["visitorid"].isin(target_users)]

    users_with_ordered_funnel = find_users_with_ordered_funnel(
        bucket_events
    )

    ordered_funnel_events = df[
        df["visitorid"].isin(users_with_ordered_funnel)
    ].copy()

    ordered_funnel_events["selection_bucket"] = target_bucket
    ordered_funnel_events["ordered_funnel"] = True

    return ordered_funnel_events


def count_ordered_funnels_per_user(
    bucket_events: pd.DataFrame,
) -> dict[int, int]:
    """
    Count valid same-item, time-ordered funnel journeys per user.
    """
    time_ordered_user_item_events = get_time_ordered_user_item_events(
        bucket_events
    )

    user_funnel_counts = {}

    for (visitorid, itemid), event_names in time_ordered_user_item_events.items():
        if has_ordered_funnel(event_names):
            user_funnel_counts[visitorid] = (
                user_funnel_counts.get(visitorid, 0) + 1
            )

    return user_funnel_counts


def count_users_at_funnel_stage(
    bucket_events: pd.DataFrame,
    required_events: list[str],
) -> int:
    """
    Count unique users who complete an ordered event sequence
    for the same item.
    """
    time_ordered_user_item_events = get_time_ordered_user_item_events(
        bucket_events
    )

    qualifying_users = set()

    for (visitorid, itemid), event_names in time_ordered_user_item_events.items():
        if has_ordered_events(event_names, required_events):
            qualifying_users.add(visitorid)

    return len(qualifying_users)


def sample_user_events(
    df: pd.DataFrame,
    sample_size: int = 10_000,
    random_seed: int = 42,
) -> pd.DataFrame:
    """
    Randomly select users and retain all their event records.
    """
    user_ids = df["visitorid"].drop_duplicates()

    selected_users = user_ids.sample(
        n=min(sample_size, len(user_ids)),
        random_state=random_seed,
    )

    return df[df["visitorid"].isin(selected_users)].copy()
