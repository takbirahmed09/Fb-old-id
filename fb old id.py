import time
import random

def print_animation(text, delay=0.1):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def get_user_input(prompt):
    return input(prompt)

def generate_random_id():
    base = random.choice(['1000', '2000', '3000', '4000', '5000', '6000', '7000', '8000', '9000'])
    suffix = random.randint(1000000000000, 9999999999999)
    return f"{base}{suffix}"

def main():
    print_animation("FB Old ID Figlet")
    print("\nFollow me on TikTok: tiktok.com/@takbirahmed0099")
    follow = get_user_input("\n1. next\n2. exit\nEnter your choice: ")
    if follow == '2':
        print("Exiting...")
        return

    print("\n1. 2007\n2. 2008\n3. 2009\n4. 2010")
    year_choice = get_user_input("Enter your choice: ")

    if year_choice == '1':
        year = 2007
    elif year_choice == '2':
        year = 2008
    elif year_choice == '3':
        year = 2009
    elif year_choice == '4':
        year = 2010
    else:
        print("Invalid choice. Exiting...")
        return

    print(f"\nExample: 1000 3000 5000 9999")
    print("Loading...")
    time.sleep(2)  # Simulate loading time
    print("\nGenerated IDs:")

    for _ in range(10):  # Generate 10 random IDs as an example
        random_id = generate_random_id()
        print(f"{random_id}|123456")

if __name__ == "__main__":
    main()
