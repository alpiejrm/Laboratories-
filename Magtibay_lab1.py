# 1. Basic Function
def calculate_area(length, width):
    return length * width


# 2. Default Parameter
def greet_user(name, greeting="Hello"):
    return f"{greeting}, {name}!"


# 3. *args Practice
def find_max(*args):
    if not args:
        return None  # Return None if no arguments are given
    max_value = args[0]
    for num in args:
        if num > max_value:
            max_value = num
    return max_value


# 4. **kwargs Practice
def create_user_profile(first_name, last_name, **kwargs):
    profile = {
        "first_name": first_name,
        "last_name": last_name
    }
    profile.update(kwargs)
    return profile


# --- Example Outputs ---
print("Area:", calculate_area(5, 4))
print(greet_user("Slurr"))
print(greet_user("Slurr", "Hi"))
print("Max number:", find_max(3, 7, 1, 9, 2))
print(create_user_profile("Allen", "Kalbo", age=28, city="Diadi", role="Contractor"))
