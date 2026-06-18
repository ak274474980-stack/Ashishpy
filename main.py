import random
import string

class PasswordGenerator:
    """A simple password generator with customizable options."""
    
    def __init__(self):
        self.uppercase = string.ascii_uppercase
        self.lowercase = string.ascii_lowercase
        self.digits = string.digits
        self.special = string.punctuation
    
    def generate(self, length=12, use_uppercase=True, use_lowercase=True, 
                 use_digits=True, use_special=True):
        """
        Generate a random password.
        
        Args:
            length (int): Password length (default: 12)
            use_uppercase (bool): Include uppercase letters
            use_lowercase (bool): Include lowercase letters
            use_digits (bool): Include digits
            use_special (bool): Include special characters
        
        Returns:
            str: Generated password
        """
        characters = ""
        
        if use_uppercase:
            characters += self.uppercase
        if use_lowercase:
            characters += self.lowercase
        if use_digits:
            characters += self.digits
        if use_special:
            characters += self.special
        
        if not characters:
            raise ValueError("At least one character type must be selected")
        
        password = "".join(random.choice(characters) for _ in range(length))
        return password
    
    def generate_multiple(self, count=5, length=12, **kwargs):
        """Generate multiple passwords."""
        return [self.generate(length, **kwargs) for _ in range(count)]
    
    def generate_pronounceable(self, length=12):
        """Generate a more pronounceable password using common patterns."""
        vowels = "aeiou"
        consonants = "bcdfghjklmnprstvwxyz"
        password = ""
        
        for i in range(length):
            if i % 2 == 0:
                password += random.choice(consonants).upper() if i % 4 == 0 else random.choice(consonants)
            else:
                password += random.choice(vowels)
        
        return password


def main():
    """Command-line interface for the password generator."""
    generator = PasswordGenerator()
    
    print("=" * 50)
    print("PASSWORD GENERATOR")
    print("=" * 50)
    
    while True:
        print("\nOptions:")
        print("1. Generate standard password")
        print("2. Generate multiple passwords")
        print("3. Generate pronounceable password")
        print("4. Custom password")
        print("5. Exit")
        
        choice = input("\nSelect an option (1-5): ").strip()
        
        if choice == "1":
            length = input("Enter password length (default 12): ").strip()
            length = int(length) if length.isdigit() else 12
            password = generator.generate(length)
            print(f"\nGenerated password: {password}")
        
        elif choice == "2":
            count = input("How many passwords? (default 5): ").strip()
            count = int(count) if count.isdigit() else 5
            length = input("Enter password length (default 12): ").strip()
            length = int(length) if length.isdigit() else 12
            passwords = generator.generate_multiple(count, length)
            print(f"\nGenerated {count} passwords:")
            for i, pwd in enumerate(passwords, 1):
                print(f"{i}. {pwd}")
        
        elif choice == "3":
            length = input("Enter password length (default 12): ").strip()
            length = int(length) if length.isdigit() else 12
            password = generator.generate_pronounceable(length)
            print(f"\nGenerated pronounceable password: {password}")
        
        elif choice == "4":
            length = input("Enter password length (default 12): ").strip()
            length = int(length) if length.isdigit() else 12
            use_upper = input("Include uppercase? (y/n, default y): ").strip().lower() != "n"
            use_lower = input("Include lowercase? (y/n, default y): ").strip().lower() != "n"
            use_digit = input("Include digits? (y/n, default y): ").strip().lower() != "n"
            use_spec = input("Include special characters? (y/n, default y): ").strip().lower() != "n"
            
            password = generator.generate(length, use_upper, use_lower, use_digit, use_spec)
            print(f"\nGenerated password: {password}")
        
        elif choice == "5":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
