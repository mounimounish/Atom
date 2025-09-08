#scenario based problems on functions

#1. Write a function that takes a list of numbers as input and returns the sum of all the even numbers in the list.

def sum_of_evens(numbers):
    return sum(num for num in numbers if num % 2 == 0)
# Example usage:
print(sum_of_evens([1, 2, 3, 4, 5, 6]))  # Output: 12

#2. Write a function that takes a string as input and returns the string with all vowels removed.
def remove_vowels(input_string):
    vowels = "aeiouAEIOU"
    return ''.join(char for char in input_string if char not in vowels)
print(remove_vowels("Hello World"))  # Output: Hll Wrld

