import json
import os
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

BASE_URL = os.getenv(
    "BASE_URL",
    "http://localhost:8080",
).rstrip("/")

TIMEOUT = 5


def main():
    url = f"{BASE_URL}/health"
    start = time.perf_counter()

    try:
        with urlopen(url, timeout=TIMEOUT) as response:
            status_code = response.status
            payload = json.load(response)

        duration = time.perf_counter() - start

        if status_code != 200:
            raise RuntimeError(
                f"Unexpected HTTP status: {status_code}"
            )

        if payload.get("status") != "healthy":
            raise RuntimeError(
                "Application reported unhealthy status"
            )

        print(
            f"PASS: Health check successful "
            f"({duration:.3f} seconds)"
        )

        return 0

    except (HTTPError, URLError, RuntimeError, ValueError) as error:
        print(f"FAIL: Health check failed: {error}")
        return 1


if __name__ == "__main__":
    sys.exit(main())