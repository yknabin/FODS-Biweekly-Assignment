'''
Program: tax_calculator_logger.py
Description: Repeatedly accepts a floating-point price from the user,
calculates a 15% tax and final price, and logs the original price,
tax amount, final price, and current date/time to 'tax_log.txt'. The
loop continues until the user types 'finished', at which point the
total tax processed during the session is displayed.
'''

from datetime import datetime

TAX_RATE = 0.15


def process_prices(log_filename="tax_log.txt"):
    """Loops taking prices, calculates tax, and logs each transaction."""

    total_tax = 0.0

    with open(log_filename, "a", encoding="utf-8") as log_file:
        while True:
            user_input = input("\nEnter a price (or type 'finished' to stop): ").strip()

            if user_input.lower() == "finished":
                break

            try:
                price = float(user_input)
            except ValueError:
                print("Invalid entry. Please enter a valid number or 'finished'.")
                continue

            tax_amount = price * TAX_RATE
            final_price = price + tax_amount
            total_tax += tax_amount

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            print(f"Original Price: £{price:.2f} | Tax (15%): £{tax_amount:.2f} "
                  f"| Final Price: £{final_price:.2f}")

            log_file.write(
                f"{timestamp} | Original: £{price:.2f} | "
                f"Tax: £{tax_amount:.2f} | Final: £{final_price:.2f}\n"
            )

    print(f"\nSession finished. Total tax processed: £{total_tax:.2f}")


if __name__ == "__main__":
    process_prices()
