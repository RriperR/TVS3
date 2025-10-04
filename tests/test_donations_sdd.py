import datetime as dt
from donations import DonationTracker, Donation

EXAMPLES = [
    {"donor":"Alice","amount":50.0,"currency":"USD","ts":"2025-10-01T10:00","campaign":"School"},
    {"donor":"Bob",  "amount":20.0,"currency":"USD","ts":"2025-10-01T11:00","campaign":""},
    {"donor":"Bob",  "amount":40.0,"currency":"USD","ts":"2025-10-01T12:00","campaign":""},
]

EXPECTED_DONORS = [
    {"donor":"Bob",   "total":60.0, "count":2},
    {"donor":"Alice", "total":50.0, "count":1},
]

def test_spec_by_example_donor_summary():
    tr = DonationTracker()
    for r in EXAMPLES:
        tr.log(Donation(r["donor"], r["amount"], r["currency"], dt.datetime.fromisoformat(r["ts"]),
                        campaign=(r["campaign"] or None)))
    # проверяем по множеству (на случай сортировки)
    got = [{ "donor": x["donor"], "total": x["total"], "count": x["count"] } for x in tr.list_donors()]
    assert sorted(got, key=lambda x:(-x["total"], x["donor"])) == EXPECTED_DONORS
