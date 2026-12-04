# open-drybulk-calc
Lightweight, zero-dependency Python toolkit for dry bulk TCE voyage estimation and laytime/demurrage calculations.
## Why This Exists
Commercial dry bulk chartering still relies heavily on fragile spreadsheets or closed enterprise software. `open-drybulk-calc` aims to offer a clean, open-source calculation core that anyone in shipping can inspect, verify, and extend.

## Quick Start

```python
from calculator import VoyageInput, calculate_tce, calculate_laytime

voyage = VoyageInput(
    cargo_qty_mt=50000,
    freight_rate_usd=25.0,
    sea_days=20,
    port_days=5,
    bunker_sea_mt_per_day=28,
    bunker_price_sea_usd=600,
    bunker_port_mt_per_day=4,
    bunker_price_port_usd=800,
    port_disbursements_usd=65000,
)

print(calculate_tce(voyage))
# Output: {'tce_usd_per_day': 31245.0, ...}

laytime = calculate_laytime(
    cargo_qty_mt=50000,
    rate_mt_per_day=10000,
    time_used_hours=144,
    demurrage_rate_usd_per_day=15000,
)
print(laytime)
# Output: {'status': 'demurrage', 'amount_usd': 15000.0, ...}
