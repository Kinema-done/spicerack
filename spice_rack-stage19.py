# === Stage 19: Смена статуса ===
# Project: SpiceRack
from dataclasses import dataclass, field
from datetime import date
from enum import Enum
from typing import Optional


class SpiceStatus(Enum):
    ACTIVE = "active"
    EXPIRED = "expired"
    ON_HOLD = "on_hold"


@dataclass
class TransitionRule:
    from_status: SpiceStatus
    to_status: SpiceStatus
    allowed_reasons: tuple


RULES = [
    TransitionRule(SpiceStatus.ACTIVE, SpiceStatus.EXPIRED, ("near_expiry", "confirmed_expired")),
    TransitionRule(SpiceStatus.ACTIVE, SpiceStatus.ON_HOLD, ("quality_check", "complaint")),
    TransitionRule(SpiceStatus.EXPIRED, SpiceStatus.ACTIVE, ("retested_ok")),
    TransitionRule(SpiceStatus.ON_HOLD, SpiceStatus.ACTIVE, ("release_approved")),
    TransitionRule(SpiceStatus.ON_HOLD, SpiceStatus.EXPIRED, ("failed_check")),
]


@dataclass
class SpiceStatusChange:
    spice_id: str
    from_status: SpiceStatus
    to_status: SpiceStatus
    reason: str
    changed_by: str
    changed_at: date


def is_transition_allowed(from_status: SpiceStatus, to_status: SpiceStatus) -> bool:
    return any(rule.from_status == from_status and rule.to_status == to_status for rule in RULES)


def get_allowed_reasons(from_status: SpiceStatus, to_status: SpiceStatus) -> tuple:
    for rule in RULES:
        if rule.from_status == from_status and rule.to_status == to_status:
            return rule.allowed_reasons
    return ()


def record_status_change(spice_id: str, from_status: SpiceStatus, to_status: SpiceStatus,
                         reason: str, changed_by: str, changed_at: Optional[date] = None) -> SpiceStatusChange:
    if not is_transition_allowed(from_status, to_status):
        raise ValueError(f"Недопустимый переход: {from_status.value} -> {to_status.value}")
    if reason not in get_allowed_reasons(from_status, to_status):
        raise ValueError(f"Причина '{reason}' не допустима для перехода {from_status.value} -> {to_status.value}. "
                         f"Допустимые: {', '.join(r.value for r in get_allowed_reasons(from_status, to_status))}")
    if changed_at is None:
        changed_at = date.today()
    return SpiceStatusChange(spice_id, from_status, to_status, reason, changed_by, changed_at)
