import random
import string

ALLOWED_DEPARTMENTS = {
    "marketing": "Marketing",
    "accounting": "Accounting",
    "finops": "FinOps"
}

def generate_random_suffix(length=6):
    """
    Generate a random string of lowercase letters and digits.
    Example: '0xa9f3'
    """
    chars = string.ascii_lowercase + string.digits
    result = ""
    for _ in range(length):
        result += random.choice(chars)
    return result

def generate_ec2_names():
    """
    Ask the user for input and print unique EC2 instance names following the department naming rules.
    """
    # 1) Ask how many names are needed
    raw_count = input("How many EC2 instance names do you need? ")
    
    try:
        count = int(raw_count)
    except ValueError:
        print("Please run the script again and enter a whole number (e.g., 3, 10, 25).")
        return
    
    if count <= 0:
        print("Please run the script again and enter a number greater than 0.")
        return
    
    # 2) Ask for department validate
    department_input = input("Enter your department (Marketing, Accounting or FinOps): ").strip()
    department_key = department_input.lower()
    
    if department_key not in ALLOWED_DEPARTMENTS:
        print("\nThis EC2 name generator is only for the Marketing, Accounting or FinOps departments.")
        print(f"You entered: '{department_input}'.")
        print("Please contact the Cloud team for a different naming solution.")
        return
    
    department = ALLOWED_DEPARTMENTS[department_key]
    
    # 3) Generate unique names
    unique_names = set()
    
    while len(unique_names) < count:
        suffix = generate_random_suffix()
        ec2_name = f"{department}-ec2-{suffix}"
        unique_names.add(ec2_name)
    
    # 4) Print results
    print("\nHere are your EC2 instance names:")
    for name in unique_names:
        print(name)
        
if __name__ == "__main__":
    generate_ec2_names()    