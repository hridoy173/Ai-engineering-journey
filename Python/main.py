print("Learning Python For Ai Engineering")

number_one = 10
number_two = 20


my_arrary = [1, 2, 3, 4, 5]

def arrary_result(arr):
    for arr in my_arrary:
        print(arr)


arrary_result(my_arrary)

def sum_numbers(a: int, b: int) -> int:
    return a + b

def multiply_numbers(a: int, b: int) -> int:
    return a * b

def divide_numbers(a: float, b: float) -> float:
    if b != 0:
        return a / b
    else:
        return "Cannot divide by zero"

result = sum_numbers(number_one, number_two)
print(f"The sum of {number_one} and {number_two} is {result}")

result = multiply_numbers(number_one, number_two)
print(f"The product of {number_one} and {number_two} is {result}")

result = divide_numbers(number_one, number_two)
print(f"The quotient of {number_one} and {number_two} is {result}")