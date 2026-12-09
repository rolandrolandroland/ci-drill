from pathlib import Path

import pytest

import raingauge

STATION = Path(__file__).parent / "data" / "station.csv"


def test_total_adds_every_day():
    assert raingauge.total([0.0, 2.5, 1.5]) == 4.0


def test_wettest_day_picks_the_first_of_a_tie():
    assert raingauge.wettest_day([0.0, 3.0, 3.0, 1.0]) == 1


@pytest.mark.skipif(not STATION.exists(), reason="tests/data/station.csv not available")
def test_load_reads_a_week_of_station_data():
    mm = raingauge.load(STATION)
    assert mm.shape == (7,)
    assert raingauge.total(mm) == pytest.approx(9.4)
