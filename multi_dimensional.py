import numpy as np
def multi_dimensional_arrays():
    # creating a 2D numpy array (matrix)
    matrix_2d = np.array([[1,2,3],[4,5,6],[7,8,9]])
    print("2D Numpy Array (Matrix):\n",matrix_2d)
    # accessing elements
    print("Element at row 1, column 2:", matrix_2d[1,2])
    # slicing
    print("First two rows and first two columns:\n", matrix_2d[0:2,0:2])
    # performing operations
    print("Matrix multiplied by 3:\n", matrix_2d * 3)
    # creating a 3D array in numpy
    threeD_array = np.array([[['A','B'],['C','D'],['E','F']],
                         [['G','H'],['I','Y'],['K','L']],
                         [['M','N'],['O','P'],['Q','R']]])
    my_name = threeD_array[2,0,0]+threeD_array[2,1,0]+threeD_array[0,0,0]+threeD_array[1,1,1]+threeD_array[0,2,0]+threeD_array[0,1,1]
    # print shape of the array
    print("My 3D array shape is: ",threeD_array.shape)
    print("My name is: ",my_name)