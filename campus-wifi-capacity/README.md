# How much room is left on the school Wi-Fi?

When a lesson starts, several classes can join at once. I wanted a quick way to see which areas deserve a closer look before assuming we need more access points.

This offline example compares busy-period client counts and estimated Mbps against planning limits for each zone. The limits represent the whole zone and are inputs you choose. The report marks either measure at 80% or more as **WATCH** and above its limit as **OVER**.

```sh
python3 campus-wifi-capacity/capacity.py campus-wifi-capacity/sample.csv
```

The classroom in the example is over its bandwidth budget even though it has spare client capacity. I’d check airtime utilisation, retries, channel overlap and uplink use before recommending a change. The fictional data and planning thresholds give me a shortlist to investigate. A site survey and measured busy-period performance would inform any purchase.
