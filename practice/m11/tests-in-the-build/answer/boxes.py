"""How many boxes an order of glasses needs."""

PER_BOX = 6


def boxes(glasses):
    """A box that is not full still counts as one box."""
    return -(-glasses // PER_BOX)
