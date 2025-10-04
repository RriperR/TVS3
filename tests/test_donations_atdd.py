import datetime as dt
from donations import DonationTracker, Donation

def test_acceptance_donor_history_view():
    """
    Предусловие: есть пожертвования разных доноров и времен.
    Действие: запрашиваем "историю доноров" (агрегированный список).
    Ожидаемое: видим доноров, отсортированных по сумме desc,
               у каждого total/count/last_ts в корректных значениях и ISO-формате.
    """
    tr = DonationTracker()
    base = dt.datetime(2025, 10, 2, 9, 0)
    tr.log(Donation("Alice", 100, "USD", base))
    tr.log(Donation("Bob",    40, "USD", base))
    tr.log(Donation("Bob",    20, "USD", base + dt.timedelta(hours=1)))

    view_rows = tr.list_donors()
    assert [r["donor"] for r in view_rows] == ["Alice", "Bob"]
    assert view_rows[0]["total"] == 100
    assert view_rows[0]["count"] == 1
    assert view_rows[1]["total"] == 60 and view_rows[1]["count"] == 2
    assert view_rows[1]["last_ts"].isoformat().startswith("2025-10-02T10:00")
