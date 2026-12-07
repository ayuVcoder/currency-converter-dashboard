# Currency Converter & Exchange Rate Dashboard

A command-line currency converter built in Python that fetches live exchange rates from a free public API, converts amounts between currencies, and falls back to a local cache when offline.

Built for the **CodeNova Python Programming Internship — Batch 02 (Task 4)**.

## Features

- Convert any amount between 160+ world currencies
- Fetches live exchange rates from a free public API (no API key required)
- Automatically caches the latest rates locally in a JSON file
- Falls back to cached rates when there's no internet connection, with a clear notice showing the data source and last-updated time
- Validates currency codes against the live/cached rate list (not just format)
- Validates numeric input and rejects invalid or negative amounts
- Handles network timeouts, connection errors, and invalid API responses gracefully
- Clean, modular architecture — separate modules for API calls, caching, and conversion logic
- Menu-driven CLI with formatted, easy-to-read output

## Tech Stack

- Python 3.x
- urllib.request — for HTTP requests to the exchange rate API
- json — for parsing API responses and reading/writing the cache file
- os — for file existence checks and terminal clearing

No external/third-party libraries required — runs with a standard Python 3 installation.

## Project Structure

    currency-converter-dashboard/
    ├── main.py             # Entry point — CLI menu and program flow
    ├── api_client.py        # Fetches live exchange rates from the API
    ├── cache_manager.py     # Reads/writes the local rates cache file
    ├── converter.py         # Currency conversion math and input validation
    ├── rates_cache.json     # Sample cached rates (auto-generated on first run)
    └── README.md

## How It Works

1. On startup, the program tries to fetch the latest exchange rates from open.er-api.com.
2. If the fetch succeeds, the rates are saved to rates_cache.json for future offline use.
3. If the fetch fails (no internet, timeout, etc.), the program automatically loads the last saved rates from rates_cache.json instead, and clearly labels the result as using cached data.
4. The user can convert currencies, view all supported currency codes, or manually refresh the rates at any time from the menu.

## Setup & Usage

### Requirements

- Python 3.x installed
- Internet connection (for live rates; cached rates work offline after first run)

### Running the program

1. Clone or download this repository.
2. Make sure all four .py files are in the same folder.
3. Run the program:

       python main.py

4. Follow the on-screen menu:

       1. Convert currency
       2. View all supported currency codes
       3. Refresh exchange rates
       4. Exit

### Example

    Enter amount: 10
    Convert from (e.g. USD): USD
    Convert to (e.g. INR): INR

    +---------------------------------------------+
    | 10.00 USD  ->  930.98 INR                    |
    +---------------------------------------------+
    Source: LIVE  |  Last updated: Sun, 06 Dec 2026 00:02:31 +0000

## Error Handling

The program handles the following gracefully, without crashing:

- No internet connection
- API request timeout
- Invalid/unexpected API response
- Invalid or unrecognized currency codes
- Non-numeric or negative amount input
- Missing or corrupted cache file

## Screenshots

<!--
  Add your terminal screenshots below. Steps to do this on GitHub mobile/web:
  1. Open this README.md file in the GitHub app or website in Edit mode.
  2. Tap/click inside this section, then use the "Add files" or drag-and-drop
     image option (GitHub lets you attach an image directly while editing
     a file, and it auto-generates the markdown line for it).
  3. Alternatively, upload your screenshot images into an "images" or
     "screenshots" folder in this repo first, then reference them manually
     using: ![Description](screenshots/filename.png)

  Recommended screenshots to include:
  - Main menu
  - A successful currency conversion (live rates)
  - Viewing the list of supported currency codes
  - An example of offline/cached fallback in action
  - An example of error handling (invalid currency code or invalid amount)
-->

### Main Menu


### Currency Conversion (Live Rates)


### Supported Currency Codes


### Offline / Cached Fallback


### Error Handling Example


## Screenshots

Place the screenshot image files inside a folder named `screenshots` in the root of this repository, using the exact file names below. Once uploaded, these images will display automatically here.

### Program Demo (Menu, Conversion, Currency Codes, Refresh)

![Program Demo](screenshots/program-demo.png)

### Error Handling & Offline Cached Fallback

![Error and Offline Demo](screenshots/error-and-offline-demo.png)

## Author

Ayushman Verma
CodeNova Python Programming Internship — Batch 02
