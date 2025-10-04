import datetime as dt
import io
import csv
import pytest
from donations import DonationTracker, Donation

def test_log_donation_happy_path():
    tr = DonationTracker()
    d = Donation(donor="Alice", amount=50.0, currency="USD",
                 ts=dt.datetime(2025, 10, 1, 10, 0), message="ty!", campaign="School")
    tr.log(d)
    assert tr.total_amount() == 50.0
    assert tr.count() == 1

@pytest.mark.parametrize("bad_amount", [0, -1, -0.01])
def test_log_donation_validates_amount(bad_amount):
    tr = DonationTracker()
    with pytest.raises(ValueError):
        tr.log(Donation(donor="Bob", amount=bad_amount, currency="USD",
                        ts=dt.datetime(2025, 10, 1, 11, 0), message="", campaign=None))

def test_list_donors_aggregates_and_sorts_desc():
    tr = DonationTracker()
    base = dt.datetime(2025, 10, 1, 12, 0)
    tr.log(Donation("Bob",   30, "USD", base,   "", None))
    tr.log(Donation("Alice", 50, "USD", base,   "", None))
    tr.log(Donation("Bob",   20, "USD", base+dt.timedelta(hours=1), "", None))
    donors = tr.list_donors()
    # формат: {donor, total, count, last_ts}
    assert [d["donor"] for d in donors] == ["Alice", "Bob"]
    assert donors[1]["total"] == 50
    assert donors[1]["count"] == 2
    assert donors[1]["last_ts"] == base + dt.timedelta(hours=1)

def test_report_csv_by_donor():
    tr = DonationTracker()
    tr.log(Donation("Alice", 50, "USD", dt.datetime(2025,10,1,10), "", None))
    tr.log(Donation("Bob",   20, "USD", dt.datetime(2025,10,1,11), "", None))
    csv_text = tr.report_csv(group_by="donor")
    rows = list(csv.DictReader(io.StringIO(csv_text)))
    assert rows == [
        {"donor": "Alice", "total": "50.0", "count": "1"},
        {"donor": "Bob",   "total": "20.0", "count": "1"},
    ]
