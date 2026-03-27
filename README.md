# Telegram Promo Code Detector

A real-time Telegram listener that detects likely promo codes from incoming messages using heuristic pattern matching.

Designed as a lightweight event-driven automation pipeline.

## Features

- Real-time Telegram message monitoring
- Regex-based promo candidate detection
- Heuristic filtering system
- Modular redemption pipeline
- Extensible automation architecture

## Architecture

listener → detector → action handler

## Technologies Used

- Python
- Telethon
- Regex filtering

## Setup

Change in config.py file:

API_ID = YOUR_API_ID
API_HASH = YOUR_API_HASH

Add Telegram channels to monitor:

TELEGRAM_CHANNELS = ["@channelname"]

Install dependencies:

pip install -r requirements.txt

Run:

python main.py

## Notes

The redeemer module currently prints detected codes but can be extended to trigger browser automation or API redemption workflows.

Possible extensions:

- Playwright-based browser redemption
- Selenium automation
- REST API integrations
- Discord/Telegram notification forwarding