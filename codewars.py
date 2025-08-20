# Even or odd -
def even_or_odd(number):
    if number % 2 == 0:   # % checks remainder
        return "Even"
    else:
        return "Odd"

#Convert a Number to a String -
def number_to_string(num):
    return str(num)

# Remove String Spaces -
def remove_spaces(s):
    return s.replace(" ", "")