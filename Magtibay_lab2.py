# 1. Slicing & Methods
full_name = input("Enter your full name (first and last): ")

# Remove extra spaces and split into parts
full_name = full_name.strip()
first_name = full_name.split()[0].capitalize()
last_name = full_name.split()[1].capitalize()

print("First name:", first_name)
print("Last name:", last_name)

# 2. Formatting
# Use a fixed date (for example: 20241006)
file_name = f"{first_name.lower()}_{last_name.lower()}_report_20241006.txt"
print("Formatted file name:", file_name)

# 3. Validation & Search
def is_valid_password(password):
    """Check if password has at least 8 characters and contains at least one digit."""
    if len(password) >= 8 and any(char.isdigit() for char in password):
        return True
    return False

# Example:
print(is_valid_password("mypassword1"))  # True
print(is_valid_password("short"))        # False

# 4. Complex Manipulation
def reverse_words(sentence):
    """Reverse the order of words in a sentence."""
    words = sentence.split()
    reversed_sentence = " ".join(words[::-1])
    return reversed_sentence

# Example:
print(reverse_words("Python is fun"))  # Output: "fun is Python"
