from data0 import *
from colors import regular_colors, reset, background
import random

# Generate numeric grades
grades = {name: random.randint(500, 1000)/100 for name in student_names}

# Function to convert numeric score to letter grade
def get_letter_grade(score):
    """
    Returns the letter grade based on the 13-step scale.
    If the score is below 5.00, it returns 'F'.
    """
    for letter, threshold in grade_scale_13_steps.items():
        if score >= threshold:
            return letter
    return "F"

# Reset code for colors
RESET = reset['Reset']

# Print all students with numeric + letter grade in random colors
print("Grades for all students:\n")
for name in student_names:
    score = grades[name]
    # Pick a random color from regular_colors
    RANDOM_COLOR = random.choice(list(regular_colors.values()))
    print(f"{RANDOM_COLOR}{name} got a {score:.2f} score with a grade of {get_letter_grade(score)}{RESET}")


for num in range(100):  # Numbers 1 to 100
    if num % 3 == 0 and num % 5 == 0:
        print("FizzBuzz")
    elif num % 3 == 0:
        print("Fizz")
    elif num % 5 == 0:
        print("Buzz")
    else:
        print(num)