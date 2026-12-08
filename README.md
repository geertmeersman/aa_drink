<img src="https://github.com/geertmeersman/aa_drink/raw/main/custom_components/aa_drink/brand/logo.png"
     alt="AA Drink Logo"
     align="right"
     style="width: 200px; margin-right: 10px;" />

# AA Drink for Home Assistant

A Home Assistant integration to monitor your **AA Drink Boost Club** account.

Make sure you use the credentials from the website https://aa-drink.com/user/login

## Features

- ⭐ Boost Points sensor
- 📊 Transaction history
- 🏃 Sport activity tracking (Strava)
- 🔖 Bottle code status (pending / valid / invalid)

---

[![Maintainer](https://img.shields.io/badge/maintainer-Geert%20Meersman-green?style=for-the-badge&logo=github)](https://github.com/geertmeersman)
[![Buy me an Omer](https://img.shields.io/badge/Buy%20me%20an%20Omer-donate-yellow?style=for-the-badge&logo=buymeacoffee)](https://www.buymeacoffee.com/geertmeersman)

[![MIT License](https://img.shields.io/github/license/geertmeersman/aa_drink?style=flat-square)](https://github.com/geertmeersman/aa_drink/blob/master/LICENSE)
[![HACS Default](https://img.shields.io/badge/HACS-Default-41BDF5.svg?style=flat-square)](https://github.com/hacs/integration)
[![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg?style=flat-square)](https://my.home-assistant.io/redirect/hacs_repository/?owner=geertmeersman&repository=aa_drink&category=integration)

[![GitHub Issues](https://img.shields.io/github/issues/geertmeersman/aa_drink)](https://github.com/geertmeersman/aa_drink/issues)
[![Resolve Time](http://isitmaintained.com/badge/resolution/geertmeersman/aa_drink.svg)](http://isitmaintained.com/project/geertmeersman/aa_drink)
[![Open Issues](http://isitmaintained.com/badge/open/geertmeersman/aa_drink.svg)](http://isitmaintained.com/project/geertmeersman/aa_drink)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen.svg)](https://github.com/geertmeersman/aa_drink/pulls)

[![Validation Status](https://github.com/geertmeersman/aa_drink/actions/workflows/validate.yml/badge.svg)](https://github.com/geertmeersman/aa_drink/actions/workflows/validate.yml)
[![Python](https://img.shields.io/badge/Python-FFD43B?logo=python)](https://github.com/geertmeersman/aa_drink/search?l=python)
[![Latest Release](https://img.shields.io/github/v/release/geertmeersman/aa_drink?logo=github)](https://github.com/geertmeersman/aa_drink/releases)
[![Downloads (latest release)](https://img.shields.io/github/downloads/geertmeersman/aa_drink/latest/total)](https://github.com/geertmeersman/aa_drink/releases/latest)
[![Last Commit](https://img.shields.io/github/last-commit/geertmeersman/aa_drink)](https://github.com/geertmeersman/aa_drink/commits)

---

## Table of contents

- [AA Drink for Home Assistant](#aa-drink-for-home-assistant)
  - [Features](#features)
  - [Table of contents](#table-of-contents)
  - [Sensors](#sensors)
  - [Installation](#installation)
    - [Using the Home Assistant Marketplace (recommended)](#using-the-home-assistant-marketplace-recommended)
    - [Manual](#manual)
  - [Contributions are welcome!](#contributions-are-welcome)
  - [Troubleshooting](#troubleshooting)
    - [Enable debug logging](#enable-debug-logging)
    - [Disable debug logging and download logs](#disable-debug-logging-and-download-logs)
  - [Code origin](#code-origin)

## Sensors

| Sensor | Description |
|--------|-------------|
| `boost_points` | Current Boost Points balance |
| `transactions` | Total number of transactions (last 50 in attributes) |
| `codes_pending` | Number of bottle codes in behandeling |
| `codes_valid` | Number of valid bottle codes |
| `codes_invalid` | Number of invalid bottle codes |
| `activities_claimable` | Number of sport activities ready to claim |
| `activities_claimed` | Number of claimed sport activities |

## Installation

### Using the [Home Assistant Marketplace](https://www.home-assistant.io/integrations/marketplace/) (recommended)

**Click on this button:**

[![Open your Home Assistant instance and open the repository inside the Home Assistant Marketplace.](https://my.home-assistant.io/badges/hacs_repository.svg?style=flat-square)](https://my.home-assistant.io/redirect/hacs_repository/?owner=geertmeersman&repository=aa_drink&category=integration)

**or follow these steps:**

1. Simply search for `AA Drink` in the Home Assistant Marketplace and install it easily.
2. Restart Home Assistant
3. Go to **Settings > Devices & Services > Integrations** and add `AA Drink`.
4. Enter your AA Drink email and password.

### Manual Installation

1. Copy the `custom_components/aa_drink` directory to `config/custom_components/aa_drink` in your Home Assistant setup.
2. Restart Home Assistant.
3. Follow steps 3 and 4 from the Marketplace installation.

---

## Contributions

Contributions are welcome! Please read the [Contribution Guidelines](CONTRIBUTING.md) before submitting a PR.

---

## Troubleshooting

### Enable Debug Logging

1. Go to **Settings > Devices & Services**.
2. Click the three dots for the AA Drink integration.
3. Select **Enable Debug Logging**.

![Enable Debug Logging](https://raw.githubusercontent.com/geertmeersman/robonect/main/images/screenshots/enable-debug-logging.gif)

### Disable Debug Logging & Download Logs

1. Follow the same steps as enabling, but select **Disable Debug Logging**.
2. You will be prompted to download the log file. Please provide this when reporting issues.

![Disable Debug Logging](https://raw.githubusercontent.com/geertmeersman/robonect/main/images/screenshots/disable-debug-logging.gif)

---

## Code Origin

This integration was developed by analyzing network requests made by the AA Drink website. The goal is to monitor your Boost Points and sport activities directly in Home Assistant.

🚨 **Disclaimer:** This project is not affiliated with AA Drink.
