import asyncio import random import time import os import requests from playwright.async_api import async_playwright

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN") CHAT_ID = os.getenv("CHAT_ID")

USER_AGENTS = [ "Mozilla/5.0 (Windows NT 10.0; Win64; x64)", "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)", "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:89.0)" ]

FLIGHT_PARAMS = { "origin": "TLV", "destinations": ["HER", "CHQ"], "depart_date": "2026-08-16", "return_date": "2026-08-24", "passengers": 5 }

THRESHOLDS = { "roundtrip": 320, "oneway_depart": 150, "oneway_return": 150 }

def send_telegram(msg): url = f"
api.telegram.org
" requests.post(url, json={"chat_id": CHAT_ID, "text": msg})

async def fetch_price_google_flights(page, url): await page.goto(url) await page.wait_for_timeout(5000) try: el = await page.query_selector("span[jscontroller] span") p = await el.inner_text() p = p.replace("$", "").replace(",", "") return float(p) except: return None

async def get_roundtrip_price(page, dest): base = "
google.com
" url = ( f"{base}Flights from {FLIGHT_PARAMS['origin']} to {dest} " f"on {FLIGHT_PARAMS['depart_date']} returning {FLIGHT_PARAMS['return_date']} " f"for {FLIGHT_PARAMS['passengers']} passengers" ) return await fetch_price_google_flights(page, url)

async def get_oneway_price(page, dest, date, direction="to"): base = "
google.com
" if direction == "to": url = ( f"{base}Flights from {FLIGHT_PARAMS['origin']} to {dest} " f"on {date} for {FLIGHT_PARAMS['passengers']} passengers" ) else: url = ( f"{base}Flights from {dest} to {FLIGHT_PARAMS['origin']} " f"on {date} for {FLIGHT_PARAMS['passengers']} passengers" ) return await fetch_price_google_flights(page, url)

async def run_check(): ua = random.choice(USER_AGENTS)
