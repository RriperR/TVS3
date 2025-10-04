from dataclasses import dataclass
from typing import Optional, List, Dict
import datetime as dt
import io, csv
from collections import defaultdict

@dataclass(frozen=True)
class Donation:
    donor: str
    amount: float
    currency: str
    ts: dt.datetime
    message: str = ""
    campaign: Optional[str] = None

class DonationTracker:
    def __init__(self):
        self._items: List[Donation] = []

    def log(self, d: Donation) -> None:
        if d.amount <= 0:
            raise ValueError("amount must be positive")
        if not d.donor or not d.currency or not isinstance(d.ts, dt.datetime):
            raise ValueError("invalid donation")
        self._items.append(d)

    def count(self) -> int:
        return len(self._items)

    def total_amount(self, currency: Optional[str] = None) -> float:
        items = self._items if currency is None else [x for x in self._items if x.currency == currency]
        return float(sum(x.amount for x in items))

    def list_donors(self) -> List[Dict]:
        agg = defaultdict(lambda: {"total": 0.0, "count": 0, "last_ts": None})
        for d in self._items:
            a = agg[d.donor]
            a["total"] += d.amount
            a["count"] += 1
            a["last_ts"] = d.ts if a["last_ts"] is None or d.ts > a["last_ts"] else a["last_ts"]
        rows = [{"donor": k, **v} for k, v in agg.items()]
        # сортировка: по сумме desc, при равенстве — по имени донорa asc
        rows.sort(key=lambda r: (-r["total"], r["donor"]))
        return rows

    def report_csv(self, group_by: str = "donor") -> str:
        if group_by != "donor":
            raise NotImplementedError("only donor grouping in MVP")
        buf = io.StringIO()
        writer = csv.DictWriter(buf, fieldnames=["donor", "total", "count"])
        writer.writeheader()
        for row in self.list_donors():
            writer.writerow({
                "donor": row["donor"],
                "total": f"{row['total']:.1f}",
                "count": str(row["count"]),
            })
        return buf.getvalue()
