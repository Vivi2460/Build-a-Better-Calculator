def main():
  print("Hello learners!")

if __name__=="__main__":
  main()

  #addmultiplenumbers([num, num, ..])` - this function must exist in your program, it should take a list of numbers as input, and it should output the sum of those numbers.
def addmultiplenumbers(numbers):
    return sum(numbers)

 #`multiplymultiplenumbers([num, num, ..])` - this function must exist in your program, it should take a list of numbers as input, and it should output the result of multiplying each number in turn with the following number.
def multiplymultiplenumbers(numbers):
    result = 1
    for number in numbers:
        result *= number
    return result
 #`isiteven(num)` - this function must exist in your program, it should take a single number as input, and it should output a boolean value - `True` if the number is an even, whole number, `False` otherwise.
def isiteven(num):
    # Check if the number is an integer and even
    if isinstance(num, int) or (isinstance(num, float) and num.is_integer()):
        return num % 2 == 0
    return False

 #`isitaninteger(num)` - this function must exist in your program, it should take a single number as input, and it should output a boolean value - `True` if the number is an integer, `False` otherwise.
def isitaninteger(num):
    if isinstance(num, int):
        return True
    if isinstance(num, float) and num.is_integer():
        return True
    return False
