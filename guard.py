"""Deterministic acquisition budget decisions; all monetary inputs in minor units."""
import argparse
import json
import sys

FIELDS = ("cap_minor", "spend_minor", "margin_per_sale_minor", "close_rate_bps",
          "allowed_margin_bps", "min_clicks", "clicks", "qualified_leads")

def evaluate(d):
    for field in FIELDS:
        if type(d.get(field)) is not int or d[field] < 0:
            raise ValueError(f"{field}: expected a nonnegative integer")
    cap, spend, margin, rate, share, minimum, clicks, leads = [d[k] for k in FIELDS]
    if not (cap and margin and minimum and 0 < rate <= 10000 and 0 < share <= 10000):
        raise ValueError("cap, margin and sample must be positive; rates must be 1–10000 bps")
    if leads > clicks:
        raise ValueError("qualified_leads cannot exceed clicks; deduplicate and match attribution")
    if type(d.get("tracking_verified")) is not bool:
        raise ValueError("tracking_verified: expected true or false")
    max_cpa = margin * rate * share // 100_000_000
    if spend >= cap:
        decision = "STOP_BUDGET"
    elif not d["tracking_verified"]:
        decision = "HOLD_TRACKING"
    elif max_cpa == 0:
        decision = "HOLD_ECONOMICS"
    elif clicks < minimum:
        decision = "COLLECT_WITHIN_CAP"
    elif not leads or spend > max_cpa * leads:
        decision = "STOP_REVIEW_CPA"
    else:
        decision = "WITHIN_CPA_LIMIT"
    return {"decision": decision, "remaining_minor": max(0, cap-spend),
            "max_cost_per_qualified_lead_minor": max_cpa,
            "observed_cost_per_qualified_lead_minor_rounded_up":
                (spend + leads - 1) // leads if leads else None}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="path to a JSON snapshot, or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin)
        else:
            with open(args.input, encoding="utf-8") as f:
                data = json.load(f)
        if not isinstance(data, dict):
            raise ValueError("expected a JSON object")
        print(json.dumps(evaluate(data), indent=2))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")

if __name__ == "__main__":
    main()
