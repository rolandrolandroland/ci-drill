"""Daily rainfall summaries for one weather station."""

import numpy as np


def load(path):
    """Read a CSV with a header row and one column of daily rainfall in mm."""
    return np.loadtxt(path, delimiter=",", skiprows=1)


def total(mm):
    return float(np.sum(mm))


def wettest_day(mm):
    """Index of the wettest day; the first one wins a tie."""
    return int(np.argmax(mm))
