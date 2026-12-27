# === Stage 22: Месячный отчёт ===
# Project: SpiceRack
from datetime import datetime, timedelta
from collections import defaultdict


class SpiceRackReport:
    def __init__(self, spices, mixtures, period):
        self.spices = spices
        self.mixtures = mixtures
        self.period = period

    def _last_period(self):
        start = self.period[0]
        end = self.period[1]
        last_start = start - timedelta(days=1)
        last_end = end - timedelta(days=1)
        return (last_start, last_end)

    def _in_period(self, date, start, end):
        return start <= date <= end

    def monthly_summary(self, reference_date=None):
        if reference_date is None:
            reference_date = datetime.now()
        start, end = self.period
        active_spices = [
            spice for spice in self.spices
            if self._in_period(spice.expiry, start, end)
        ]
        total_spices = len(active_spices)
        total_mixtures = len(self.mixtures)
        return {
            "period": (start, end),
            "active_spices": total_spices,
            "active_mixtures": total_mixtures,
            "reference_date": reference_date,
        }

    def compare_with_previous_month(self):
        current = self.monthly_summary()
        last_start, last_end = self._last_period()
        previous_spices = [
            spice for spice in self.spices
            if self._in_period(spice.expiry, last_start, last_end)
        ]
        previous_total = len(previous_spices)
        delta_spices = current["active_spices"] - previous_total
        delta_mixtures = current["active_mixtures"] - len(self.mixtures)
        return {
            "current_period": current["period"],
            "previous_period": (last_start, last_end),
            "spices_current": current["active_spices"],
            "spices_previous": previous_total,
            "spices_delta": delta_spices,
            "mixtures_current": current["active_mixtures"],
            "mixtures_previous": len(self.mixtures),
            "mixtures_delta": delta_mixtures,
        }
