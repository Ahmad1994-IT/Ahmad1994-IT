# BigBlueButton deployment and troubleshooting lab

[Back to portfolio](../README.md)

While working on the school learning system, I could create a BigBlueButton meeting through the API, but users still had trouble joining in the browser. I built this lab around that gap. It uses fictional observations to show where I’d look next.

```sh
python3 check.py join-failure.json
python3 -m unittest discover -s tests -v
```

The example reports a failed HTML5 join and two unverified checks. The CLI returns 0 for ready, 1 for failed, and 2 for incomplete evidence or command errors. It reads local observations and makes no network requests.

## Deployment and verification runbook

| Check | Evidence to collect |
| --- | --- |
| TLS and routing | Verify the public hostname and certificate. Confirm the reverse proxy sends the virtual classroom hostname to the intended backend. |
| Meeting API | Record the return code from a controlled test meeting. Store API signing credentials on the application server and keep signed URLs out of reports. |
| HTML5 join | Follow the browser redirect in a dedicated test account. Record failed status codes and paths with tokens removed. |
| WebSocket signalling | Verify that the browser connects to the expected secure endpoint and the proxy preserves the upgrade. |
| Media | Test microphone and audio between two clients on representative networks. Check ICE and TURN when signalling works but media fails. |

If a proxy change breaks the join, restore the last known working configuration and repeat the API, browser and media checks. A successful API call and a working browser join are separate release checks.

[BigBlueButton API reference](https://docs.bigbluebutton.org/development/api/)
