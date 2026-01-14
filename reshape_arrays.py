import numpy as np
def reshape_arrays():
    my_array = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
    try:
        rows = int(input ("Enter number of rows for reshaping (should divide 12): ") )
        columns = int(input ("Enter number of columns for reshaping (should divide 12): ") )
        if(rows * columns != 12):
            raise ValueError
        # reshaping the array's rows and columns
        reshaped_array = my_array.reshape(rows,columns)
        print("Original array: \n",my_array)
        print(f"Reshaped array ({rows}x{columns}): \n",reshaped_array)
    except(ValueError):
        print("Reshape not possible with the given dimensions (should multiply to 12).")