from my_tools.selenium_test_generator import generate_selenium_test
from my_tools.selenium_test_writer import write_selenium_test


test_case = """
Verify that a user cannot login with an invalid username
and valid password.
"""

test_data = {
    "username": "@#$%^&*()",
    "password": "ValidPassword123!"
}


print("Generating Selenium test using AI...")

java_code = generate_selenium_test(
    test_case,
    test_data
)

print("\nGENERATED JAVA TEST:")
print(java_code)


print("\nWriting Java test file...")

result = write_selenium_test(
    "Invalid Login",
    java_code
)

print("\nGENERATED FILE:")
print(result)