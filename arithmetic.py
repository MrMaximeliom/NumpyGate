import numpy as np

def arithmetic_operations():
    # Creating two numpy arrays
    array1 = np.array([10, 20, 30, 40, 50])
    array2 = np.array([1, 2, 3, 4, 5])

    # Addition
    addition = array1 + array2
    print("Addition:", addition)

    # Subtraction
    subtraction = array1 - array2
    print("Subtraction:", subtraction)

    # Multiplication
    multiplication = array1 * array2
    print("Multiplication:", multiplication)

    # Division
    division = array1 / array2
    print("Division:", division)

    # Modulus
    modulus = array1 % array2
    print("Modulus:", modulus)

    # Exponentiation
    exponentiation = array1 ** 2    
    print("Exponentiation:", exponentiation)

    # Comparison Operations
    greater_than = array1 > array2
    print("Greater Than:", greater_than)