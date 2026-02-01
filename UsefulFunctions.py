import numpy as np 
def usefulFunctions():
    # create an array of Zeros
    # np.zeros and pass array shape
    # create 1D array of zeros
    zeros_array = np.zeros(10)
    print("1D array of zeros:\n",zeros_array)

    # create 2D array of zeros
    zeros_array = np.zeros((2,10))
    print("2D array of zeros: \n",zeros_array)

    #create 3D array of zeros
    zeros_array = np.zeros((2,3,10))
    print("3D array of zeros: \n",zeros_array)

    # create an array of ones
    # np.ones and pass array shape
    # create 1D array of ones
    ones_array = np.ones(10)
    print("1D array of ones:\n",ones_array)

    # create 2D array of ones
    ones_array = np.ones((2,10))
    print("2D array of ones: \n",ones_array)

    #create 3D array of ones
    ones_array = np.ones((2,3,10))
    print("3D array of ones: \n",ones_array)

    # you can also create an array with any constant value using np.full
    full_array = np.full((3,4),7)
    print("Array of shape (3,4) with all values as 7:\n",full_array)

    # to create an identity matrix use np.eye
    identity_matrix = np.eye(4)
    print("Identity Matrix of size 4:\n",identity_matrix)

    # you can use arrange to create sequences of numbers (start,stop,step)
    sequence_array = np.arange(0,20,2)
    print("Array with sequence of numbers from 0 to 20 with step 2:\n",sequence_array)

    # you can use linspace to create an array of evenly spaced numbers over a specified interval
    linspace_array = np.linspace(1,20,5) # 5 numbers between 0 and 1
    print("Array with 5 evenly spaced numbers between 0 and 1:\n",linspace_array)
