import datetime as dt
from behave import given, when, then
from donations import DonationTracker, Donation

@given("donation is recorded:")
def step_impl(context):
    context.tracker = DonationTracker()
    for row in context.table:
        d = Donation(
            donor=row["donor"],
            amount=float(row["amount"]),
            currency=row["currency"],
            ts=dt.datetime.fromisoformat(row["ts"]),
            message=row.get("message",""),
            campaign=row.get("campaign") or None
        )
        context.tracker.log(d)

@when("I request donors history")
def step_impl(context):
    context.view = context.tracker.list_donors()

@then("I should see donors:")
def step_impl(context):
    expected = [{k: (float(v) if k in ("total",) else int(v) if k=="count" else v)
                for k, v in row.items()} for row in context.table]
    actual = [{ "donor": r["donor"], "total": r["total"], "count": r["count"] } for r in context.view]
    assert actual == expected
