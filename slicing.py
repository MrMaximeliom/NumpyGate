import numpy as np  

def slicing_arrays():
    # slicing in numpy goes like array([start:end:step])
    arra = np.array([1,2,3,4,5,6,7,8,9,10],dtype=np.int32)
    #print("Original Numpy Array:",arra)
    sliced_array = np.array([[1,2,3],
                      [4,5,6],
                      [7,8,9],
                      [10,11,12],
                      [13,14,15]],dtype=np.int32)
    #print("2D Numpy Array (Matrix):\n",sliced_array)
    second_sliced_Array = np.array([
        ['Moayed','Mazen','Ali'],
        ['Sara','Lina','Nour'],
        ['Khaled','Omar','Huda'],
        ['Yousef','Rana','Tala']],dtype=np.str_)
    # to select first two rows and first two columns
    print("Selecting first two rows and first two columns \n",second_sliced_Array[0:2,0:2])  

    # to select all rows and first two columns
    print("Selecting all rows and first two columns \n",second_sliced_Array[:,0:2])
    # second argument is exclusive meaning it will not be included in the result
    # to select first two rows and all columns
    print("Selecting first two rows and all columns \n",second_sliced_Array[0:2,:])

    print("Selecting last two rows and their first two elements \n",second_sliced_Array[2:,0:2])
    #print("selecting first two rows",array[0:2])
    #print("selecting last two rows",array[1:3])