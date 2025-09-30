print("CHALLENGE 1: GRADE CALCULATOR")
print("-" * 40)
print("Create a program that determines letter grades based on a numerical score.")
print("Grading Scale:")
print("  A: 93 or above")
print("  A-: 90 or above")
print("  B+: 87 or above")
print("  B: 83 or above")
print("  B-: 80 or above")
print("  C+: 77 or above")
print("  C: 73 or above")
print("  C-: 70 or above")
print("  D+: 67 or above")
print("  D: 63 or above")
print("  D-: 60 or above")
print("  F:  well its the only left hint hint else")
print()

grade = int(input("Enter a grade: "))
if grade >= 93:
    print("Grade is A")
elif grade >= 90:
    print("Grade is A-")
elif grade >= 87:
    print("Grade is B+")
elif grade >= 83:
    print("Grade is B")
elif grade >= 80:
    print("Grade is B-")
elif grade >= 77:
    print("Grade is C+")
elif grade >= 73:
    print("Grade is C")
elif grade >= 70:
    print("Grade is C-")
elif grade >= 67:
    print("Grade is D+")
elif grade >= 63:
    print("Grade is D")
elif grade >= 60:
    print("Grade is D-")
else:
    print('well its the only left hint hint else')
# do not use nesting.  use if/elif/else


print()
print("CHALLENGE 2: WEATHER ADVISOR")
print("-" * 40)
print("Create a program that gives clothing advice based on weather conditions.")
print("Rules:")
print("  If temperature > 75 AND not raining: 'Wear shorts and a t-shirt!'")
print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
print("  Otherwise: 'Dress comfortably!'")
print()

temperature = int(input("Enter temperature: "))
is_raining = True
is_snowing = False
if temperature > 75 and not is_raining:
    print('Wear shorts and a t-Shirt')
elif temperature < 32 or is_snowing:
    print('Wear a heavy coat and boat')
else:
    print('Dress comfortably!')


# do not use nesting.  use if/elif/else