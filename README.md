# Track 5 - Day 13: AI-First Observation

**Date:** 2026-12-31
**Owner:** Ashwin Sriramoju (GitHub ashwinsriramoju296)

## 3 observation proofs

| # | Domain | Country | Live reading | Threshold | Alert fires? | Decision |
|---|--------|---------|--------------|-----------|--------------|----------|
| 1 | Health & Safety (heat stress) | Kuwait | max hourly temp 20.0 C at 2026-12-31T12:00 UTC | max hourly temp >= 45.0 C | NO | no heat alert; standard ops; re-check 12:00 UTC |
| 2 | Insurance (seismic risk) | Bahrain | 0 earthquakes M>=? within 500 km in 7 days (USGS) | any M>=4.0 within 500 km | NO | no seismic alert; standard premiums hold |
| 3 | Tourism (air quality) | Monaco | max hourly PM2.5 7.7 ug/m3 at 2026-12-31T00:00 UTC | max hourly PM2.5 >= 25.0 ug/m3 | NO | no air alert; normal tourism ops |

## Live data and cached files

All readings pulled on 2026-12-31T04:35:14Z. Raw responses cached in `data/`.

| Proof | Source | File | Fetch UTC | Units |
|-------|--------|------|-----------|-------|
| 1 | https://api.open-meteo.com/v1/forecast?latitude=29.3759&longitude=47.9774&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m&forecast_days=1&timezone=UTC | data/openmeteo_kuwait.json | 2026-12-31T04:35:14Z | C, %, km/h |
| 2 | https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&latitude=26.0667&longitude=50.5577&maxradiuskm=500&starttime=2026-12-24&endtime=2026-12-31 | data/usgs_bahrain.json | 2026-12-31T04:35:14Z | count, magnitude |
| 3 | https://air-quality-api.open-meteo.com/v1/air-quality?latitude=43.7384&longitude=7.4246&hourly=pm2_5,pm10,nitrogen_dioxide&forecast_days=1&timezone=UTC | data/openmeteo_monaco_aq.json | 2026-12-31T04:35:14Z | ug/m3 |

`data/fetch_log.json` holds the fetch record.

## Tests

```
python3 tests/test_observations.py
```

Result: 14 passed, 0 failed.

## Grafana Cloud

Alert rules specified above and implemented in `src/observe.py`, tested offline. Grafana Cloud create-rule/create-dashboard actions were not available in the connected toolset; logged as FAIL once (see report). No Grafana rule was claimed that does not exist.

## Pricing (per country)

- Kuwait: KWD 1,200 setup + KWD 4,800/year. Buyer: facility safety lead. Channel: EPC service contract via Kuwait developer.
- Bahrain: BHD 1,200 setup + BHD 2,400/year. Buyer: insurance underwriter. Channel: reinsurance broker.
- Monaco: EUR 3,000 setup + EUR 6,000/year. Buyer: tourism board / hospitality. Channel: direct subscription.