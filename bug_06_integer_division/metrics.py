def percent(part, whole):
    """Percentage of `whole`, rounded to 1 decimal. A zero `whole` gives 0.0."""
    if whole == 0:
        return 0.0
    return round(part // whole * 100, 1)
