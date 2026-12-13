# WG Ads Guard

A local Python 3.9+ tool for checking paid acquisition spend against qualified leads and unit economics. No dependencies, accounts, or network access.

Save this synthetic snapshot as `sample.json`, then run `python3 guard.py sample.json`.

```json
{
  "cap_minor": 30000,
  "spend_minor": 12000,
  "margin_per_sale_minor": 80000,
  "close_rate_bps": 1000,
  "allowed_margin_bps": 3000,
  "min_clicks": 50,
  "clicks": 65,
  "qualified_leads": 6,
  "tracking_verified": true
}
```

Use one currency in minor units and rates in basis points (1000 = 10%). The cost cap is contribution per sale × qualified-lead close rate × allowed margin share, rounded down. Here it is 24.00, compared with 20.00 observed. Use an attribution-mature, deduplicated click cohort. A clean signal and a sufficient sample are required before judging results. Staying within the cost limit is not a recommendation to scale. No automatic ad actions or forecasts.

Contributions: report reproducible cases with synthetic inputs only. Do not post real campaign exports, identities or credentials. MIT licensed.
