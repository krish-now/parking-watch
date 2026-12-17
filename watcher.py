import os
import requests

FORM = "https://docs.google.com/forms/d/e/1FAIpQLSeOV9K5lxplj-G8YciXvYOqiHPdCDoO7YVOrvOYUSm1W0JCCw/viewform"
TOPIC = os.environ["NTFY_TOPIC"]

r = requests.get(FORM, timeout=15, allow_redirects=True)
closed = "closedform" in r.url or "no longer accepting responses" in r.text
is_open = r.status_code == 200 and not closed
print(f"status={r.status_code} final_url={r.url} open={is_open}")

if is_open:
    requests.post(
        f"https://ntfy.sh/{TOPIC}",
        data="The junior parking permit form just opened. Go go go!".encode("utf-8"),
        headers={"Title": "Parking form is OPEN", "Priority": "urgent", "Click": FORM},
        timeout=15,
    )
    with open(os.environ["GITHUB_OUTPUT"], "a") as f:
        f.write("open=true\n")
else:
    requests.post(
        f"https://ntfy.sh/{TOPIC}",
        data="Checked the parking form: still closed.".encode("utf-8"),
        headers={"Title": "Parking form still closed", "Priority": "low"},
        timeout=15,
    )
