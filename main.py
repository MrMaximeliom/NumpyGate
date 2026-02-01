import numpy as np
from math import sqrt
def main():
    """
    Demonstrates the differences between Python lists and NumPy arrays,
    and showcases various NumPy array operations and data type conversions.
    
    This function illustrates:
    - The difference between list multiplication (repetition) vs NumPy array 
      multiplication (element-wise operation)
    - Creating NumPy arrays with specified data types (dtype)
    - Inspecting array memory usage via itemsize and nbytes properties
    - Converting NumPy arrays between different data types using astype()
    
    Key demonstrations:
    1. Python list multiplication repeats the list; NumPy performs 
       element-wise multiplication
    2. NumPy arrays support efficient mathematical operations on all elements
    3. Data types can be explicitly defined when creating arrays
    4. Memory consumption can be queried at both element and array levels
    5. Type conversion between NumPy arrays is straightforward using astype()
    
    Returns:
        None (prints output to console)
    """
    print("Hello from numpygate!")
    # normal arrays in python goes like below:
    my_list = [1,2,3,4,5,6,7,8,9]
    print("normal list: ",my_list)
    # when trying to manually multiply it by 2, it just repeats the list
    my_list = my_list * 2
    #Numpy arrays goes like below:
    numpy_array = np.array([1,4,6,8,10])
    print("Numpy Array:",numpy_array)
    #it can easily perform mathematical operations on the entire array
    numpy_array = numpy_array * 2;
    print("Multiplied numpy array is: ",numpy_array)

    # you can define the dtype for numpy arrays like below
    # int8,int16,int32,int64,str_,bool_,object_,float16,float32,float64 etc
    numpy_array_int64 = np.array([1,2,3,4,5],dtype=np.int64)
    # displaying the number of bytes that each element of the array takes
    print("Each element in numpy_array_int64 takes ",numpy_array_int64.itemsize," bytes")
    # display the total number of bytes for the array
    print("Total bytes taken by numby_array_int64 is" ,numpy_array_int64.nbytes," bytes")

    # convert array of float to integers
    numpy_float_array= np.array([1.23,4.54,23.23,5.65],dtype=np.float32)
    print("Numpy float array: ",numpy_float_array)

    numpy_converted_array= numpy_float_array.astype(np.int32)

    print("Converted numpy array to int32: ",numpy_converted_array) 

    # Create a range of numbers
    array_range = [x for x in range(40)]

    # Access elements with square brackets, not parentheses

    # If you need powered numbers
    powered_numbers = [x**2 for x in range(40)]
    print("Array range:", array_range)

def entry_point():
    try:
        number_of_lessons = 8   
        while True:
            number = int(input(f"Enter lesson number (1-{number_of_lessons}):"))
            if(number == 1):
                print("Main Entry Point:\n")
                main()
            elif(number == 2):
                print("Multidimensional arrays in Numpy:\n")
                from multi_dimensional import multi_dimensional_arrays
                multi_dimensional_arrays()
            elif(number == 3):
                print("Reshape arrays in Numpy:\n")
                from reshape_arrays import reshape_arrays
                reshape_arrays()
            elif(number == 4):
                print("Slicing arrays in Numpy:\n")
                from slicing import slicing_arrays
                slicing_arrays()
            elif(number == 5):
                print("Arithmetic Operations in Numpy:\n")
                from arithmetic import arithmetic_operations
                arithmetic_operations()
            elif(number == 6):
                print("Broadcasting in Numpy:\n")
                from broadcasting import broadcasting_demo,multiplication_table
                broadcasting_demo()
                multiplication_table()
            elif(number == 7):
                print("Useful Functions in Numpy:\n")
                from UsefulFunctions import usefulFunctions
                usefulFunctions()
            elif(number == 8):
                print("Aggregate Functions in Numpy:\n")
                from aggregate_functions import aggregate_functions
                aggregate_functions()
            elif(number < 1 or number > number_of_lessons):
                print("Exiting the program. Goodbye!")
                break
    except(ValueError):
        print("Please enter a valid integer between 1 and 8.")
  

   
if __name__ == "__main__":
    entry_point()


