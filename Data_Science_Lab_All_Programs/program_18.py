"""Program 18: NumPy 2D array operations.
Dataset note: place any required input dataset file in this folder.
"""
import numpy as np
#Create 2 D Array
arr=np.array([[1,2,3],[4,5,6],[7,8,9]])
arr1=np.array([[10,11,12],[13,14,15],[16,17,18]])
#print array
print("Array = ",arr)
#Display Dimesion of array
print("Dimesion of array = ",arr.ndim)
#Display Shape of Array
print("Dimesion of array = ",arr.shape)
# Access element 5
print("Accessed Element= ",arr[1,1])
#Insert new value at position 1 rowwise
arr=np.insert(arr,1,[9,4,7],axis=0)
print("After Insertion = ",arr)
#Modification 8 with 88
arr[3,1]=88
print("After Modification = ",arr)
#Deleting elemnts
print(arr)
arr = np.delete(arr, 1, axis=0)
print("After Deletion = ",arr)
#Addtionalnumpy array functions
print("Transpose of matrix= ",np.transpose(arr))
print("After ConcatnationColumnwise of arr and arr1= ", np.concatenate((arr,arr1),axis=1))
print("After Vetical stack operation on arr and arr1= ",np.vstack((arr,arr1)))
print("After Horizontal stack operation on arr and arr1= ",np.hstack((arr,arr1)))
