"""
main.py
Currency Converter & Exchange Rate Dashboard - CodeNova Task 4
Entry point: run this file. Ties together api_client, cache_manager,
and converter into an interactive CLI menu.
"""

import os
import api_client
import cache_manager
import converter


def clear_screen():
    """
    Attempts to clear the terminal screen for a cleaner look.
    Safe no-op if the terminal doesn't support it (e.g. some
    Acode/Termux configurations).
    """
    try:
        os.system("cls" if os.name == "nt" else "clear")
    except Exception:
        pass


def format_number(value):
    """
    Formats a number with thousands separators and 2 decimal places.
    e.g. 12345.6 -> "12,345.60"
    """
    return f"{value:,.2f}"


def get_rates():
    """
    Tries to fetch fresh rates from the API. Falls back to cached
    rates if the API is unreachable. Returns None only if both fail.

    Returns:
        dict: {'rates': {...}, 'last_update': '...', 'source': 'live'/'cache'}
        None: if no rates are available from either source.
    """
    fresh_data = api_client.fetch_latest_rates()

    if fresh_data is not None:
        cache_manager.save_rates_to_cache(fresh_data["rates"], fresh_data["last_update"])
        fresh_data["source"] = "live"
        return fresh_data

    print("Falling back to cached rates...")
    cached_data = cache_manager.load_rates_from_cache()

    if cached_data is not None:
        cached_data["source"] = "cache"
        return cached_data

    return None


def print_banner():
    print("\n" + "=" * 55)
    print("     CURRENCY CONVERTER & EXCHANGE RATE DASHBOARD")
    print("=" * 55)


def print_menu():
    print_banner()
    print("  1. Convert currency")
    print("  2. View all supported currency codes")
    print("  3. Refresh exchange rates")
    print("  4. Exit")
    print("-" * 55)


def print_result_box(amount, from_code, to_code, result, rate_data):
    width = 45
    print("\n" + "+" + "-" * width + "+")
    line1 = f"{format_number(amount)} {from_code.upper()}  ->  {format_number(result)} {to_code.upper()}"
    print("| " + line1.ljust(width - 1) + "|")
    print("+" + "-" * width + "+")
    print(f"Source: {rate_data['source'].upper()}  |  Last updated: {rate_data['last_update']}")


def handle_convert(rate_data):
    rates = rate_data["rates"]

    while True:
        amount_str = input("Enter amount: ").strip()
        if not converter.is_valid_amount(amount_str):
            print("Invalid amount. Please enter a positive number. Try again.")
            continue

        from_code = input("Convert from (e.g. USD): ").strip()
        if not converter.is_valid_currency_code(from_code, rates):
            print(f"'{from_code}' is not a recognized currency code. Try again.")
            continue

        to_code = input("Convert to (e.g. INR): ").strip()
        if not converter.is_valid_currency_code(to_code, rates):
            print(f"'{to_code}' is not a recognized currency code. Try again.")
            continue

        amount = float(amount_str)
        result = converter.convert_currency(amount, from_code, to_code, rates)
        print_result_box(amount, from_code, to_code, result, rate_data)
        break


def handle_view_codes(rate_data):
    codes = sorted(rate_data["rates"].keys())
    print(f"\nSupported currency codes ({len(codes)} total):")
    for i in range(0, len(codes), 8):
        print("  ".join(codes[i:i + 8]))


def main():
    clear_screen()
    print_banner()
    print("Fetching exchange rates, please wait...")
    rate_data = get_rates()

    if rate_data is None:
        print("No internet connection and no cached data available.")
        print("Please connect to the internet and try again.")
        return

    print(f"Rates ready (source: {rate_data['source']}, last updated: {rate_data['last_update']})")

    while True:
        print_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            handle_convert(rate_data)
        elif choice == "2":
            handle_view_codes(rate_data)
        elif choice == "3":
            print("Refreshing rates...")
            new_data = get_rates()
            if new_data is not None:
                rate_data = new_data
                print(f"Rates refreshed (source: {rate_data['source']}, last updated: {rate_data['last_update']})")
            else:
                print("Could not refresh — keeping existing rates.")
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()