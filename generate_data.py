"""Rebuild the fictional roster with a fixed random seed."""
from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
rows = []
for day in pd.bdate_range("2024-01-01", "2025-12-31"):
    for team, size in [("Support", 85), ("Dispatch", 55), ("Warehouse", 110)]:
        roster = size + rng.integers(-5, 6)
        leave_rate = 0.12 if day.month == 12 else 0.05
        leave = rng.binomial(roster, leave_rate)
        available = roster - leave
        risk = 0.03 + 0.035 * (day.weekday() == 0) + 0.025 * (day.month in [6, 7, 8])
        risk += 0.013 * (team == "Warehouse")
        absent = rng.binomial(available, risk)
        rows.append((day.date(), team, roster, leave, absent))

columns = ["date", "team", "roster", "approved_leave", "unplanned_absences"]
output = Path(__file__).parent / "data" / "team_days.csv"
pd.DataFrame(rows, columns=columns).to_csv(output, index=False)
