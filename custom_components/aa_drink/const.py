"""Constants used by AA Drink."""

import json
from datetime import timedelta
from pathlib import Path
from typing import Final

from homeassistant.const import Platform

PLATFORMS: Final = [Platform.SENSOR, Platform.BUTTON]

ATTRIBUTION: Final = "Data provided by AA Drink"

BASE_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36",
}

BASE_URL = "https://aa-drink.com"
LOGIN_URL = f"{BASE_URL}/user/login"
DASHBOARD_URL = f"{BASE_URL}/user/dashboard"
ALL_COINS_URL = f"{BASE_URL}/user/all-coins"
ALL_FAILED_CODES_URL = f"{BASE_URL}/user/all-failed-codes"
CALLBACKS_URL = f"{BASE_URL}/user/callbacks"
CLAIM_URL = f"{BASE_URL}/user/callbacks/claim"

COORDINATOR_UPDATE_INTERVAL = timedelta(minutes=30)
CONNECTION_RETRY = 3
REQUEST_TIMEOUT = 20

manifestfile = Path(__file__).parent / "manifest.json"
with open(manifestfile) as json_file:
    manifest_data = json.load(json_file)

DOMAIN = manifest_data.get("domain")
NAME = manifest_data.get("name")
VERSION = manifest_data.get("version")
ISSUEURL = manifest_data.get("issue_tracker")
