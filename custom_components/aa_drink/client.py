"""AA Drink API Client."""

from __future__ import annotations

import logging

from bs4 import BeautifulSoup
from requests import Session

from .const import (
    ALL_COINS_URL,
    ALL_FAILED_CODES_URL,
    BASE_HEADERS,
    CALLBACKS_URL,
    CLAIM_URL,
    DASHBOARD_URL,
    LOGIN_URL,
    REQUEST_TIMEOUT,
)
from .exceptions import AADrinkServiceException, BadCredentialsException
from .models import AADrinkItem

_LOGGER = logging.getLogger(__name__)


def _format_key(value: str) -> str:
    return (
        value.lower()
        .replace(" ", "_")
        .replace("-", "_")
        .replace("@", "_")
        .replace(".", "_")
        .replace("+", "_")
    )


class AADrinkClient:
    """AA Drink client."""

    def __init__(self, email: str, password: str) -> None:
        """Initialize AADrinkClient."""
        self.email = email
        self.password = password
        self.session = Session()
        self.session.headers.update(BASE_HEADERS)

    def login(self) -> dict:
        """Login and return user info dict."""
        self.session = Session()
        self.session.headers.update(BASE_HEADERS)

        r = self.session.get(LOGIN_URL, timeout=REQUEST_TIMEOUT)
        if r.status_code == 429 or r.status_code >= 500:
            raise AADrinkServiceException(
                f"Login page unavailable: HTTP {r.status_code}"
            )

        soup = BeautifulSoup(r.text, "html.parser")
        token_el = soup.find("input", {"name": "_token"})
        if not token_el:
            raise AADrinkServiceException("CSRF token not found on login page")

        r2 = self.session.post(
            LOGIN_URL,
            data={
                "_token": token_el.get("value"),
                "email": self.email,
                "password": self.password,
            },
            timeout=REQUEST_TIMEOUT,
            allow_redirects=True,
        )
        if r2.status_code == 429 or r2.status_code >= 500:
            raise AADrinkServiceException(
                f"Login request failed: HTTP {r2.status_code}"
            )

        if r2.url == LOGIN_URL:
            raise BadCredentialsException("Login failed: redirected back to login page")

        soup2 = BeautifulSoup(r2.text, "html.parser")
        section = soup2.find("section", id="account-user")
        if not section:
            raise BadCredentialsException("Login failed: account section not found")

        name_el = section.find("h1")
        points_el = section.find("span", class_="amount-points")

        return {
            "name": name_el.get_text(strip=True) if name_el else "",
            "boost_points": int(points_el.get_text(strip=True)) if points_el else 0,
        }

    def _get_json(self, url: str) -> dict | list:
        r = self.session.get(url, timeout=REQUEST_TIMEOUT)
        if r.status_code == 401:
            raise BadCredentialsException("Session expired")
        if r.status_code != 200:
            raise AADrinkServiceException(f"HTTP {r.status_code} for {url}")
        return r.json()

    def _get_csrf_token(self, url: str) -> str | None:
        """Fetch a page and extract the CSRF token."""
        r = self.session.get(url, timeout=REQUEST_TIMEOUT)
        soup = BeautifulSoup(r.text, "html.parser")
        token_el = soup.find("meta", {"name": "csrf-token"})
        if token_el:
            return token_el.get("content")
        token_el = soup.find("input", {"name": "_token"})
        return token_el.get("value") if token_el else None

    def claim_activities(self) -> list[dict]:
        """Claim all claimable activities. Returns list of claim results."""
        self.login()
        csrf_token = self._get_csrf_token(DASHBOARD_URL)
        _LOGGER.debug("[claim_activities] csrf_token found: %s", csrf_token is not None)
        callbacks = self._get_json(CALLBACKS_URL)
        claimable = [
            c for c in callbacks if not c.get("claimed") and not c.get("expired", False)
        ]
        results = []
        headers = {"X-CSRF-TOKEN": csrf_token} if csrf_token else {}
        for callback in claimable:
            r = self.session.post(
                CLAIM_URL,
                json={"callback_type": callback["type"], "callback_id": callback["id"]},
                headers=headers,
                timeout=REQUEST_TIMEOUT,
            )
            if r.status_code == 401:
                raise BadCredentialsException("Session expired")
            _LOGGER.debug(
                "[claim_activities] status=%s body=%s", r.status_code, r.text[:200]
            )
            try:
                results.append(r.json())
            except Exception:
                results.append({"status": r.status_code})
        return results

    def fetch_data(self) -> dict:
        """Fetch all AA Drink data."""
        user_info = self.login()

        device_key = _format_key(f"user_{self.email}")
        device_name = user_info.get("name", self.email)
        device_model = "AA Drink Account"

        name_key = _format_key(device_name)
        data = {}

        key = f"{name_key}_boost_points"
        data[key] = AADrinkItem(
            name="Boost Points",
            key=key,
            type="boost_points",
            translation_key="boost_points",
            device_key=device_key,
            device_name=device_name,
            device_model=device_model,
            state=user_info.get("boost_points", 0),
        )

        coins = self._get_json(ALL_COINS_URL)
        transactions = coins.get("data", [])
        key = f"{name_key}_transactions"
        data[key] = AADrinkItem(
            name="Transactions",
            key=key,
            type="transactions",
            translation_key="transactions",
            device_key=device_key,
            device_name=device_name,
            device_model=device_model,
            state=len(transactions),
            extra_attributes={"transactions": transactions[:50]},
        )

        failed_codes = self._get_json(ALL_FAILED_CODES_URL)
        pending = failed_codes.get("pending_failed_codes", [])
        valid = failed_codes.get("valid_failed_codes", [])
        invalid = failed_codes.get("invalid_failed_codes", [])

        key = f"{name_key}_codes_pending"
        data[key] = AADrinkItem(
            name="Codes pending",
            key=key,
            type="codes",
            translation_key="codes_pending",
            device_key=device_key,
            device_name=device_name,
            device_model=device_model,
            state=len(pending),
            extra_attributes={"codes": pending},
        )

        key = f"{name_key}_codes_valid"
        data[key] = AADrinkItem(
            name="Valid codes",
            key=key,
            type="codes",
            translation_key="codes_valid",
            device_key=device_key,
            device_name=device_name,
            device_model=device_model,
            state=len(valid),
            extra_attributes={"codes": valid},
        )

        key = f"{name_key}_codes_invalid"
        data[key] = AADrinkItem(
            name="Invalid codes",
            key=key,
            type="codes",
            translation_key="codes_invalid",
            device_key=device_key,
            device_name=device_name,
            device_model=device_model,
            state=len(invalid),
            extra_attributes={"codes": invalid},
        )

        callbacks = self._get_json(CALLBACKS_URL)
        claimable = [
            c for c in callbacks if not c.get("claimed") and not c.get("expired", False)
        ]
        claimed = [c for c in callbacks if c.get("claimed")]

        key = f"{name_key}_activities_claimable"
        data[key] = AADrinkItem(
            name="Claimable activities",
            key=key,
            type="activities",
            translation_key="activities_claimable",
            device_key=device_key,
            device_name=device_name,
            device_model=device_model,
            state=len(claimable),
            extra_attributes={"activities": claimable},
        )

        key = f"{name_key}_activities_claimed"
        data[key] = AADrinkItem(
            name="Claimed activities",
            key=key,
            type="activities",
            translation_key="activities_claimed",
            device_key=device_key,
            device_name=device_name,
            device_model=device_model,
            state=len(claimed),
        )

        _LOGGER.debug(f"[AADrinkClient|fetch_data] {len(data)} items fetched")
        return data
