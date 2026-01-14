import numpy as np
from multi_dimensional import multi_dimensional_arrays
from reshape_arrays import reshape_arrays
from slicing import slicing_arrays
from arithmetic import arithmetic_operations
def main():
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

   
if __name__ == "__main__":
    try:
        number = int(input("Enter lesson number (1-6):"))
        if(number == 1):
            main()
        elif(number == 2):
            multi_dimensional_arrays()
        elif(number == 3):
            reshape_arrays()
        elif(number == 4):
            slicing_arrays()
        elif(number == 5):
            arithmetic_operations()
        elif(number == 6):
            from broadcasting import broadcasting_demo,multiplication_table
            broadcasting_demo()
            multiplication_table()
    except(ValueError):
        print("Please enter a valid integer between 1 and 3.")
  
