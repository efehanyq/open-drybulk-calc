from dataclasses import dataclass
from typing import Dict


@dataclass
class VoyageInput:
    cargo_qty_mt: float
    freight_rate_usd: float
    sea_days: float
    port_days: float
    bunker_sea_mt_per_day: float
    bunker_price_sea_usd: float
    bunker_port_mt_per_day: float
    bunker_price_port_usd: float
    port_disbursements_usd: float
    address_comm_pct: float = 2.5
    brokerage_comm_pct: float = 1.25
    misc_expenses_usd: float = 0.0


def calculate_tce(voyage: VoyageInput) -> Dict[str, float]:
    """Calculate Net Freight, Voyage Expenses, and Time Charter Equivalent (TCE)."""
    total_days = voyage.sea_days + voyage.port_days
    if total_days <= 0:
        raise ValueError("Total voyage days must be greater than zero.")

    gross_freight = voyage.cargo_qty_mt * voyage.freight_rate_usd
    total_comm_rate = (voyage.address_comm_pct + voyage.brokerage_comm_pct) / 100.0
    net_freight = gross_freight * (1.0 - total_comm_rate)

    sea_bunker_cost = (
        voyage.sea_days * voyage.bunker_sea_mt_per_day * voyage.bunker_price_sea_usd
    )
    port_bunker_cost = (
        voyage.port_days * voyage.bunker_port_mt_per_day * voyage.bunker_price_port_usd
    )
    total_bunker_cost = sea_bunker_cost + port_bunker_cost

    total_expenses = (
        total_bunker_cost + voyage.port_disbursements_usd + voyage.misc_expenses_usd
    )
    net_voyage_result = net_freight - total_expenses
    tce_per_day = net_voyage_result / total_days

    return {
        "gross_freight_usd": round(gross_freight, 2),
        "net_freight_usd": round(net_freight, 2),
        "total_bunker_cost_usd": round(total_bunker_cost, 2),
        "total_expenses_usd": round(total_expenses, 2),
        "net_voyage_result_usd": round(net_voyage_result, 2),
        "total_days": round(total_days, 2),
        "tce_usd_per_day": round(tce_per_day, 2),
    }


def calculate_laytime(
    cargo_qty_mt: float,
    rate_mt_per_day: float,
    time_used_hours: float,
    demurrage_rate_usd_per_day: float,
    despatch_ratio: float = 0.5,
) -> Dict[str, object]:
    """Calculate allowed laytime and resulting demurrage or despatch."""
    if rate_mt_per_day <= 0:
        raise ValueError("Loading/discharging rate must be greater than zero.")

    allowed_days = cargo_qty_mt / rate_mt_per_day
    allowed_hours = allowed_days * 24.0
    diff_hours = time_used_hours - allowed_hours

    if diff_hours > 0:
        status = "demurrage"
        amount = (diff_hours / 24.0) * demurrage_rate_usd_per_day
    elif diff_hours < 0:
        status = "despatch"
        amount = (abs(diff_hours) / 24.0) * (demurrage_rate_usd_per_day * despatch_ratio)
    else:
        status = "even"
        amount = 0.0

    return {
        "allowed_hours": round(allowed_hours, 2),
        "time_used_hours": round(time_used_hours, 2),
        "difference_hours": round(diff_hours, 2),
        "status": status,
        "amount_usd": round(amount, 2),
    }
