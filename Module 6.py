BASE_RATE = 5.00
TIER1_LIMIT = 100
TIER2_LIMIT = 300
TIER1_RATE = 0.03
TIER2_RATE = 0.02
TAX_RATE = 0.14
BILL_THRESHOLD = 10.00
QUIT = 0


def calculate_bill(messages_sent):
    if messages_sent <= TIER1_LIMIT:
        pre_tax_bill = BASE_RATE
    elif messages_sent <= TIER2_LIMIT:
        pre_tax_bill = BASE_RATE + ((messages_sent - TIER1_LIMIT) * TIER1_RATE)
    else:
        pre_tax_bill = (
            BASE_RATE
            + ((TIER2_LIMIT - TIER1_LIMIT) * TIER1_RATE)
            + ((messages_sent - TIER2_LIMIT) * TIER2_RATE)
        )

    total_bill = pre_tax_bill + (pre_tax_bill * TAX_RATE)
    return pre_tax_bill, total_bill


def display_details(area_code, phone_number, messages_sent, pre_tax_bill, total_bill):
    print(f"\nPhone Number: ({area_code}) {phone_number}")
    print(f"Messages Sent: {messages_sent}")
    print(f"Bill Before Taxes: ${pre_tax_bill:.2f}")
    print(f"Total Bill After Taxes: ${total_bill:.2f}\n")


def part_a():
    print("\n--- PART A: Single Customer ---")
    area_code = int(input("Enter 3-digit area code: "))
    phone_number = input("Enter 7-digit phone number: ")
    messages_sent = int(input("Enter number of text messages sent: "))

    pre_tax_bill, total_bill = calculate_bill(messages_sent)
    display_details(area_code, phone_number, messages_sent, pre_tax_bill, total_bill)


def part_b():
    print("\n--- PART B: All Customers (Sentinel Loop) ---")
    area_code = int(input(f"Enter 3-digit area code or {QUIT} to quit: "))

    while area_code != QUIT:
        phone_number = input("Enter 7-digit phone number: ")
        messages_sent = int(input("Enter number of text messages sent: "))

        pre_tax_bill, total_bill = calculate_bill(messages_sent)
        display_details(area_code, phone_number, messages_sent, pre_tax_bill, total_bill)

        area_code = int(input(f"Enter 3-digit area code or {QUIT} to quit: "))

    print("End of Part B.")


def part_c():
    print("\n--- PART C: More Than 100 Messages ---")
    area_code = int(input(f"Enter 3-digit area code or {QUIT} to quit: "))

    while area_code != QUIT:
        phone_number = input("Enter 7-digit phone number: ")
        messages_sent = int(input("Enter number of text messages sent: "))

        if messages_sent > TIER1_LIMIT:
            pre_tax_bill, total_bill = calculate_bill(messages_sent)
            display_details(area_code, phone_number, messages_sent, pre_tax_bill, total_bill)

        area_code = int(input(f"Enter 3-digit area code or {QUIT} to quit: "))

    print("End of Part C.")


def part_d():
    print("\n--- PART D: Total Bill Over $10 ---")
    area_code = int(input(f"Enter 3-digit area code or {QUIT} to quit: "))

    while area_code != QUIT:
        phone_number = input("Enter 7-digit phone number: ")
        messages_sent = int(input("Enter number of text messages sent: "))

        pre_tax_bill, total_bill = calculate_bill(messages_sent)

        if total_bill > BILL_THRESHOLD:
            display_details(area_code, phone_number, messages_sent, pre_tax_bill, total_bill)

        area_code = int(input(f"Enter 3-digit area code or {QUIT} to quit: "))

    print("End of Part D.")


def part_e():
    print("\n--- PART E: Filter by Target Area Code ---")
    target_area_code = int(input("Enter the 3-digit area code to search for: "))
    area_code = int(input(f"Enter customer 3-digit area code or {QUIT} to quit: "))

    while area_code != QUIT:
        phone_number = input("Enter 7-digit phone number: ")
        messages_sent = int(input("Enter number of text messages sent: "))

        if area_code == target_area_code:
            pre_tax_bill, total_bill = calculate_bill(messages_sent)
            display_details(area_code, phone_number, messages_sent, pre_tax_bill, total_bill)

        area_code = int(input(f"Enter customer 3-digit area code or {QUIT} to quit: "))

    print("End of Part E.")


def main():
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    print("\nAll exercises complete.")


if __name__ == "__main__":
    main()
