"""Shared validation and lookup rules for native terminal forecast branches."""


TERMINAL_STATUSES = frozenset(("won", "lost", "bankrupt"))
BANKRUPTCY_MESSAGE = "Bankruptcy - treasury too low"
CHECKPOINT_INTERVAL = 800


def checkpoint_ticks(ticks):
    """Return reached regular checkpoints, never points after termination."""
    if type(ticks) is not int or ticks < 0:
        raise ValueError("Forecast ticks must be a non-negative integer")
    last = ticks - ticks % CHECKPOINT_INTERVAL
    return tuple(range(CHECKPOINT_INTERVAL, last + 1, CHECKPOINT_INTERVAL))


def classify_forecast_end(ticks, horizon, status, terminated, truncated, terminal_message=None):
    """Return ``completed`` or ``terminal`` for a valid forecast endpoint.

    A native win/loss or explicitly identified Gym bankruptcy may stop before
    the common maximum horizon. Every other short or interrupted forecast is
    invalid.
    """
    if (type(ticks) is not int or type(horizon) is not int or horizon <= 0
            or ticks <= 0 or ticks > horizon or type(status) is not str
            or type(terminated) is not bool or type(truncated) is not bool):
        raise ValueError("Malformed forecast endpoint")
    if truncated:
        raise ValueError("Truncated forecast is not a terminal outcome")
    if terminated:
        if status not in TERMINAL_STATUSES:
            raise ValueError("Unrecognized early forecast endpoint")
        if status == "bankrupt" and terminal_message != BANKRUPTCY_MESSAGE:
            raise ValueError("Bankruptcy endpoint lacks the exact Gym bridge message")
        return "terminal"
    if ticks != horizon or status != "completed":
        raise ValueError("Nonterminal forecast ended before the shared horizon")
    return "completed"


def resolve_horizon_point(checkpoints, terminal_endpoint, horizon):
    """Return an observed checkpoint or a terminal state held after its end."""
    if type(horizon) is not int or horizon <= 0:
        raise ValueError("Horizon must be a positive integer")
    point = checkpoints.get(horizon)
    if point is not None:
        return point
    if (type(terminal_endpoint) is dict
            and type(terminal_endpoint.get("ticks")) is int
            and terminal_endpoint["ticks"] <= horizon
            and terminal_endpoint.get("status") in TERMINAL_STATUSES):
        return terminal_endpoint
    raise ValueError("No observed state exists at the requested horizon")


def terminal_outcomes(branches):
    """Return ordered native terminal identifiers, ticks, and outcomes."""
    result = []
    for branch in branches:
        if branch.get("status") in TERMINAL_STATUSES:
            result.append({"id": branch["candidate_id"], "ticks": branch["ticks"],
                           "status": branch["status"]})
    return result
