import json
import os
import sys
import time
from datetime import UTC, datetime, timedelta
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE_URL = os.getenv(
    "BASE_URL",
    "http://localhost:8080",
).rstrip("/")

TIMEOUT = 5


def request_json(method, path, payload=None):
    data = None

    if payload is not None:
        data = json.dumps(payload).encode("utf-8")

    req = Request(
        f"{BASE_URL}{path}",
        data=data,
        headers={"Content-Type": "application/json"},
        method=method,
    )

    with urlopen(req, timeout=TIMEOUT) as response:
        return response.status, json.load(response)


def main():
    start = time.perf_counter()
    appointment_id = None

    try:
        future_date = datetime.now(UTC) + timedelta(days=7)

        appointment = {
            "customer_name": "SRE Synthetic Test",
            "customer_email": "synthetic@example.com",
            "appointment_date": future_date.isoformat(),
            "service_type": "consultation",
        }

        status, created = request_json(
            "POST",
            "/appointments",
            appointment,
        )

        if status != 201:
            raise RuntimeError(
                f"Appointment creation failed: HTTP {status}"
            )

        appointment_id = created["id"]

        status, retrieved = request_json(
            "GET",
            f"/appointments/{appointment_id}",
        )

        if status != 200:
            raise RuntimeError(
                f"Appointment retrieval failed: HTTP {status}"
            )

        if retrieved["status"] != "confirmed":
            raise RuntimeError(
                "Appointment was not confirmed"
            )

        status, cancelled = request_json(
            "DELETE",
            f"/appointments/{appointment_id}",
        )

        if status != 200:
            raise RuntimeError(
                f"Appointment cancellation failed: HTTP {status}"
            )

        if cancelled["status"] != "cancelled":
            raise RuntimeError(
                "Appointment cancellation was not confirmed"
            )

        status, verified = request_json(
            "GET",
            f"/appointments/{appointment_id}",
        )

        if status != 200 or verified["status"] != "cancelled":
            raise RuntimeError(
                "Appointment cancellation verification failed"
            )

        duration = time.perf_counter() - start

        print(
            f"PASS: Booking journey completed successfully "
            f"({duration:.3f} seconds)"
        )

        return 0

    except (HTTPError, URLError, RuntimeError, ValueError, KeyError) as error:
        print(f"FAIL: Booking journey failed: {error}")
        return 1

    finally:
        if appointment_id:
            try:
                request_json(
                    "DELETE",
                    f"/appointments/{appointment_id}",
                )
            except (HTTPError, URLError, ValueError):
                pass


if __name__ == "__main__":
    sys.exit(main())