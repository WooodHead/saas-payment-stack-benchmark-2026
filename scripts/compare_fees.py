#!/usr/bin/env python3
"""Compare 2026 SaaS & AI payment provider fees (zero dependencies)."""

import argparse
import csv
import os

DATA_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data",
    "provider_fee_schedules.csv",
)


def load_providers():
    with open(DATA_PATH, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def calc_row(row, price, orders, intl_share, recurring, include_sunset):
    if not include_sunset and row["status_2026"] == "sunsetting":
        return None
    gross = price * orders
    monthly_fee = float(row["monthly_fee_usd"])
    base_pct = float(row["base_pct"]) / 100.0
    fixed = float(row["fixed_fee_usd"])
    intl_pct = (float(row["intl_surcharge_pct"]) / 100.0) * intl_share
    sub_pct = (float(row["subscription_surcharge_pct"]) / 100.0) if recurring else 0.0

    total_pct_rate = base_pct + intl_pct + sub_pct
    var_fee = gross * total_pct_rate + fixed * orders
    total_fee = var_fee + monthly_fee
    net = gross - total_fee
    eff_pct = (total_fee / gross * 100.0) if gross > 0 else 0.0
    return {
        "provider": row["provider"],
        "model": row["model"].upper(),
        "status": row["status_2026"],
        "total_fee": total_fee,
        "eff_pct": eff_pct,
        "net": net,
        "caveat": row["key_caveat"],
    }


def main():
    parser = argparse.ArgumentParser(
        description="Compare effective 2026 fees across Stripe and Merchant of Record platforms."
    )
    parser.add_argument("--price", type=float, default=29.0, help="Average order / plan price in USD (default: 29)")
    parser.add_argument("--orders", type=int, default=100, help="Monthly successful orders (default: 100)")
    parser.add_argument(
        "--intl-share",
        type=float,
        default=0.5,
        help="Fraction of non-US cards from 0.0 to 1.0 (default: 0.5)",
    )
    parser.add_argument("--recurring", action="store_true", help="Include subscription surcharges where applicable")
    parser.add_argument("--include-sunset", action="store_true", help="Include sunsetting providers (Lemon Squeezy)")
    args = parser.parse_args()

    if args.price <= 0 or args.orders <= 0:
        raise SystemExit("Error: --price and --orders must be positive numbers.")
    if not (0.0 <= args.intl_share <= 1.0):
        raise SystemExit("Error: --intl-share must be between 0.0 and 1.0.")

    gross = args.price * args.orders
    rows = []
    for r in load_providers():
        res = calc_row(r, args.price, args.orders, args.intl_share, args.recurring, args.include_sunset)
        if res:
            rows.append(res)
    rows.sort(key=lambda x: x["total_fee"])

    mode = "Recurring subscription" if args.recurring else "One-time purchase"
    print(f"Scenario: ${args.price:.2f} x {args.orders} orders = ${gross:,.2f}/mo gross | {int(args.intl_share*100)}% non-US | {mode}")
    print("-" * 92)
    print(f"{'Provider':<24} {'Type':<10} {'Total Fees':>12} {'Eff. %':>8} {'Net Kept':>12}  Status")
    print("-" * 92)
    for r in rows:
        status = "active" if r["status"] == "active" else "SUNSETTING"
        print(
            f"{r['provider']:<24} {r['model']:<10} "
            f"${r['total_fee']:>10,.2f} {r['eff_pct']:>7.2f}% "
            f"${r['net']:>10,.2f}  {status}"
        )
    print("-" * 92)
    print("Note: Processor (Stripe) excludes global VAT/sales tax filing and compliance costs.")
    print("Full 2026 SaaS pricing benchmark: https://audit.windtask.com/pricing-data")
    print("Lemon Squeezy 2027 migration calculator: https://audit.windtask.com/lemon-squeezy-migration")
    print("500 paid micro-SaaS pricing dataset ($9): https://windseed.app/niche-database")


if __name__ == "__main__":
    main()
