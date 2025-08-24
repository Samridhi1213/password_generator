import random
import string

print("----- Password Generator -----")

# Step 1: User Input
length = int(input("Enter the desired password length: "))

# Step 2: Generate Password
characters = string.ascii_letters + string.digits + string.punctuation
password = ''.join(random.choice(characters) for i in range(length))

# Step 3: Display the Password
print("Your Generated Password is:", password)
