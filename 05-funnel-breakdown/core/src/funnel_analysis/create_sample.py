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
