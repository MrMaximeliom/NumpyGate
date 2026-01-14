import numpy as np

def broadcasting_demo():
    # Creating two arrays of different shapes
    array_a = np.array([[1, 2, 3],
                        [4, 5, 6]])
    
    array_b = np.array([10, 20, 30])

    # broadcasting in numpy only works when the dimensions are compatible or one of them is 1
    
    print("Array A:")
    print(array_a)
    print("\nArray B:")
    print(array_b)
    
    # Broadcasting array_b to match the shape of array_a
    result = array_a + array_b
    
    print("\nResult of A + B with broadcasting:")
    print(result)


def multiplication_table():
    # creating a 1D array of numbers from 1 to 10
    numbers = np.arange(1, 11)
    # reshaping it to a column vector
    # creating a 2D array with only onw column for numbers from 1 to 10
    two_d_array= np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]])
    print("\nMultiplication Table (1 to 10):\n",two_d_array * numbers)