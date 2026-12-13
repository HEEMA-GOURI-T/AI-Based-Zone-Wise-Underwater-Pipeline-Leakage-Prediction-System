"""Stands in for the hardware: sends readings for 4 zones; one zone leaks at a time."""
import base64, itertools, json, random, time, urllib.request

AUTH = "Basic " + base64.b64encode(b"admin:admin123").decode()

for tick in itertools.count():
    leaking = (tick // 10) % 4 + 1
    for zone in range(1, 5):
        s = 0.8 if zone == leaking else 0
        data = {"zone": zone, "inletPressure": 10,
                "outletPressure": 8 - 3 * s + random.gauss(0, 0.2),
                "inflow": 100, "outflow": 99.5 - 8 * s + random.gauss(0, 0.4),
                "acoustic": 40 + 30 * s + random.gauss(0, 3)}
        req = urllib.request.Request("http://localhost:3000/api/readings", json.dumps(data).encode(),
                                     {"Content-Type": "application/json", "Authorization": AUTH})
        try:
            urllib.request.urlopen(req, timeout=10)
        except OSError as e:
            print("Waiting for backend:", e)
    time.sleep(3)
