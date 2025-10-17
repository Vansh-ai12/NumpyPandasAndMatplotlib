import numpy as np

# print("1D Array")

a= np.array([1,2,3,4])

# print(a)

# print("2D Array")

b = np.array([
    [1,2,3,4],
    [5,6,7,8]
])

d = np.arange(5,13).reshape((2,4))

# print(b)

# print("3D Array")

# c= np.array([[
#     [1,2,3],
#     [4,5,6],
#     [7.8,8,9]
# ]])
# print(c)

# print(c.size)#number of elements in 3d array =9
# print(c.shape)#(1,3,3) 1 -- number of arrays in 3d array , 3--number of rows , 3-- number of colummns
# print(type(c))# numarray

# print(c.dtype)#gives the datatype of elements in arrays , if any one is lets say float , it shows float64

# print(b.transpose())#so it takes the transpose

# print(np.empty((4,4),dtype=float)) # it just prints the random 2d elements array of integer dtype

# print(np.ones(5))# default float elements are printed with 5 columns

# print(np.ones((3,5))) # rows = 3 , columns = 5

# print(np.ones((3,5),dtype= int))# now datatype is mentioned

# print(np.zeros(4))

# print(np.zeros((3,6)))

# print(np.zeros((4,5),dtype=str))#it just prints empty strings as a element whole in form of 2d array

# print(np.zeros((4,5),dtype=bool))#it prints false as elements in 2d array

# #np.arange(1,4,5) start , end , step

# print(np.arange(1,20))#it leaves the last index 20 and print numbers from 1 to 20 that is start to end

# print(np.arange(1,20,2))#it prints 1 to 20 with 2 gaps that is 1,3,5,7,9,...

# a=np.array([1,2,4,5,67,754,78,45,67])#it reshapes 9 elem columnwise array into 3 by 3 2d array
# print(a.reshape((3,3)))

# print(b.flatten())#it just converts 2d into a 1d array like flattens

# print(b.ravel())#ravel also does the same task as flatten but there is a difference

#ravel:--
#  Returns only a view (reference) of the original array.

# ⚠️ If you modify the result, the original array also changes.

# 🚀 Faster than flatten() because it doesn't occupy extra memory.

# 📚 It's a library-level function (directly from NumPy).


#flatten
# ✅ Returns a copy of the original array.

# ✅ If you modify the result, the original array does not change.

# 🐢 Slower than ravel() because it uses extra memory.

# 🧠 It's a method of the ndarray object.

# print(b[1])
# print(b[1,0])#1 represents which array and 0 represents the index of the specific elemt from that i index array stored in array of arrays

# print(b[0:1])#it prints from 0 index to 1 ignoring 0
# print(b[:,2])#: means all rows and after comma which column

# print(b[:,0:2])#row,column , and 0:2 means 0 and 1 column and not 2 column



# print(b+d)#or np.add(b,d)

# print(d-b)#or np.subtract(b,d)

# print(b*d)#np.multiply(b,d) also can be used

# print(b/d)#or np.divide(b,d)

d=d.reshape((4,2))

# print(d)

# print(b.dot(d))
# print(b@d)#same as b.dot(d)

# print(d.max())#will give the maximum element of this 2d array

# print(d.argmax())#will give the index of the maximum value 

# print(np.sum(d))#it will sum all the elements 

#print(np.sum(b,axis=1))#gives sum of rows seperately

# print(np.sum(b,axis=0))#here axis=0 means columnwise sums

# print(np.mean(b))

# print(np.sqrt(b))#will give the square of each and every element of b

# print(np.std(b))#will take the standard deviation 

# print(np.log(b))#will take the log of every element in b

# print(np.pi)#3.141592653589793

# print(np.sin(np.pi/2))#sin90
#similarly we can find anyy sin value
#and also we can find tan,cos etc

#random
# print(np.random.random(2)) #prints a random 1d array of size 2

# print(np.random.random((2,2)))#a 2d array  of random elements will be printed

# print(np.random.random((2,3,4))) # a 3d array

# print(np.random.randint(1,10))#prints a random integer

# print(np.random.randint(1,10,(2,2)))# a 2d aarray

# print(np.random.randint(1,10,(3,4,5)))#a 3d array randomly generated elements

# print(np.random.rand(2,2))# a random 2d float elements array , negative values are also generated

# print(np.random.choice(a)) #generate a random value from that 1d array a

s1="Hi All"
s2=" I am\nVansh"

# print(np.char.add(s1,s2))#to concatenate s2 after s1

# print(np.char.upper(s1))# to make all chars in s1 upper

# print(np.char.lower(s1))# to make all chars in s1 lower

# print(np.char.split(s1))#it splits based on the space in a string

# print(np.char.splitlines(s2))# it reads \n and split acc to it which is also known as enter

# print(np.char.replace(s2,'Vansh', 'Parth'))#it replaces full string by another

# we can print('**********good bye*********')

print(np.char.center('good bye',80,'*'))
































