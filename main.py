from math_utils import square_root, factorial
from random_utils import get_random_number, choose_item
from datetime_utils import current_date, current_time
from exception_demo import divide_numbers

# Math module usage
print("Square Root:", square_root(16))
print("Factorial:", factorial(5))

# Random module usage
print("Random Number:", get_random_number())
print("Random Choice:", choose_item(["apple", "banana", "cherry"]))

# Datetime module usage
print("Current Date:", current_date())
print("Current Time:", current_time())

# Exception handling demo
print("Division Result:", divide_numbers(10, 2))
print("Division Error:", divide_numbers(10, 0))