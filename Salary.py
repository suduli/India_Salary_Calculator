import math

# Constants
BASIC_MULTIPLIER = 2
PF_MULTIPLIER = 12 / 100
HRA_MULTIPLIER = 40 / 100
GRATUITY_MULTIPLIER = 4.81 / 100

# Every function takes the ANNUAL amount of its component; main() annualizes
# monthly input once, so no function may multiply by 12 again (issue #1).
def calculate_annual_salary_based_on_basic(annual_basic):
    return annual_basic * BASIC_MULTIPLIER

def calculate_annual_salary_based_on_pf(annual_pf):
    annual_basic = annual_pf / PF_MULTIPLIER
    return annual_basic * BASIC_MULTIPLIER

def calculate_annual_salary_based_on_hra(annual_hra):
    annual_basic = annual_hra / HRA_MULTIPLIER
    return annual_basic * BASIC_MULTIPLIER

def calculate_annual_salary_based_on_gratuity(annual_gratuity):
    annual_basic = annual_gratuity / GRATUITY_MULTIPLIER
    return annual_basic * BASIC_MULTIPLIER

def parse_amount(text):
    """Return a finite, non-negative amount, or None if the input is not one."""
    try:
        value = float(text)
    except ValueError:
        return None
    if not math.isfinite(value) or value < 0:
        return None
    return value

def main():
    # User Input
    user_data = input("Choose component:\n1.Basic\n2.PF\n3.HRA\n4.Gratuity\nEnter your Option: ")
    user_input_data_type = input("1.Monthly\n2.Annually\nEnter your Option: ")

    if user_input_data_type == "1":
        amount = parse_amount(input("Enter Monthly Amount: "))
        data = None if amount is None else amount * 12
    elif user_input_data_type == "2":
        data = parse_amount(input("Enter Annually Amount: "))
    else:
        print("Please Enter Valid Input!!!")
        return

    if data is None:
        print("Please enter a number that is 0 or more.")
        return

    # Calculate CTC based on user input
    if user_data == "1":
        ctc = calculate_annual_salary_based_on_basic(data)
    elif user_data == "2":
        ctc = calculate_annual_salary_based_on_pf(data)
    elif user_data == "3":
        ctc = calculate_annual_salary_based_on_hra(data)
    elif user_data == "4":
        ctc = calculate_annual_salary_based_on_gratuity(data)
    else:
        print("Please Enter Valid Input!!!")
        return

    print(f"Estimated annual CTC: {ctc:.2f}")

    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
