import numpy as np 

def aggregate_functions():
    """
    Calculate and display aggregate statistics for a numpy array.
    This function creates a numpy array with values from 0 to 10 (incrementing by 2),
    then computes and prints three aggregate statistics:
    - The array itself
    - The sum of all elements in the array
    - The mean (average) of all elements in the array
    Returns:
        None
    Output:
        Prints to console:
        - The generated numpy array
        - The sum of all array elements
        - The mean value of all array elements
    """
    # creating a numpy array =
    numpy_array = np.arange(0,11,2)
    print("Numpy array: ",numpy_array)

    # sum elements of the array
    sum_of_array = np.sum(numpy_array)
    print(f'Sum of all elements in numpy array: {sum_of_array} \n')
    
    # Mean of elements in the array
    mean_of_array = np.mean(numpy_array)    
    print("Mean of all elements in numpy array: ",mean_of_array)
