import pandas as pd

# l=[1,2,3,4]
# series = pd.Series(l)#it creates a series using list with their indices
# print(series)         
# print(type(series))

# print(pd.Series([]))#empty list in series of pandas

# a=pd.Series(['p','q','r','s'], index=[10,11,12,14])#we can set indices of series by ourself
# print(a)

#we can also give name to the series

# a=pd.Series(['p','q','r','s','t'], index=[10,11,12,13,14], name= 'alphabets')
# print(a)

# scalarSeries = pd.Series(0.5)#a series of only one element
# print(scalarSeries)

#we can also have 3 indices in series with same value in a method

# scSeries = pd.Series(0.5, index = [1,2,3])
# print(scSeries)#0.5 three times with indices 1,2,3 will be printed

#we can also make a series using a dictionary

# dict = pd.Series({'p':1,'q':2,'r':3,'s':4,'t':5})
# print(dict)#indices will be p,q,r,s,t while values will be 1,2,3,4,5

# print(dict[0])#here its not considering p as index and directly from 0 it is printing 1

# print(dict[0:3])#it prints the data from 1 to 3 and p to r

# print(max(dict))#it prints the maximum value out of dict values not p,q,r,s,t

# dict2=pd.Series({'p':[1,5,6], 'q':[2,6,7], 'r':[6,7,8], 's':[12,3,34],'t':[7,90,89]})
# print(dict2)
# print(dict2[0:3])

#Dataframe is a collection of data comprising of rows and columns

# l=[1,2,3]
# df = pd.DataFrame(l)#there will be two columns and 3 rows consisting of elements of l indexed 
# print(df)

# k=[[1,2,3,4,5],[6,7,8,9,10]]
# pf=pd.DataFrame(k)
# print(pf)#2 rows and 5 columns , everone of them indexed

# a=[{'a':5,'b':6},{'a':8,'b':9}]#dictionary keys represents columns names
# print(pd.DataFrame(a))

# b={'RollNo.':pd.Series([1,2,3,4,5]),
#    'Maths':pd.Series([23,45,6,7,90]),
#    'Physics':pd.Series([23,78,99,86,56])}
# print(pd.DataFrame(b))

dd=pd.read_csv(r'C:\Users\HP\OneDrive\Desktop\book1.csv')#to read csv file and print the data in terminal
# print(dd)
# print(type(dd))
# print(dd.columns)#this  will give number of columns and the types of columns

# print(dd.shape)#it gives a tuple of rows and columns

# print(dd.size)#it gives the number of cells in dataframe or csv file

# print(dd.head())#it gives 5 rows by default fully

#we can also give number in head() function to certify the number of rows we want to be printed
# print(dd.head(2))

#if we want to see last 5 rows use dd.tail()
# print(dd.tail(2))#last 2 rows

# print(dd.describe())#it will give certain operational values

# print(dd.info())#it gives the basic information about the data

dk=pd.read_csv(r'C:\Users\HP\OneDrive\Desktop\data.csv',index_col=['Roll No'])

# print(dk.isnull())#it shows the true wherever there is no value that is null value

# print(dk.isnull().sum())#it gives the number of null values columnwise seperately

# print(dk.isnull().sum().sum())#it gives the total number of null values in dataset

#to drop the rows which atleast consists of a null value

# dk2=dk.dropna()#it will drop the rows which consists of null values
# print(dk2)

# dk3=dk.dropna(axis=1)#it will drop the columns containing atleast one null value
# # print(dk3)
# # print(dk3.shape)
# print(dk.dropna(how='any'))#it any row value is null remove that row

# print(dk.dropna(how='all'))#drops row if all values is null and then remove that null

# dk.dropna(inplace=True)
# print(dk.shape)#it after dropping null value rows gives the final rows and column

# print(dk.isnull().sum())#it prints the null values of each column seperately

# print(dk.fillna(0))#fills in null values 0
# print(dk.fillna(2))#fill in null value 2 

# print(dk.fillna({"Salary":'none',"Name":'--'}))#fills the all the null values of a column according gven thru column and the value to be given

# print(dk.fillna(method='ffill'))#it fills the previous value of row that is the forward one

# print(dk.fillna(method='bfill'))#it fills the null value with upcoming or next value

#print(dk.fillna(method='ffill',axis=1))#it fills the previous column value

# print(dk['Salary'].fillna(value=dk['Salary'].mean()))#it fills the null values of column with the mean of the evry value in the column


#print(dk.fillna(method='bfill' , inplace=True))# this is going to save the changes and the original data is lost

#print(dk.replace(to_replace=25, value=31))#it will replace all 26 values in cell with 31
#OR
#print(dk.replace(25,31))#same  as above last hehe

#also we can  write 

#print(dk.replace(to_replace=[50,51,52,53,54], value='A'))#'aA' will replace these all numers from 51 to 54

#print(dk.replace(to_replace=[51,52,53,54], value=['A','B','C','D']))#it certain specific values with certaain specific values

#print(dk.replace(to_replace=[51,52,53,54], value=['A','B','C','D'], inplace=True))#orginal dataset will be lost and it will be replaced with this de=ataset due to inplace
#we can also do dk['Salary'].replace()

#print(dk.replace('[A-Za-Z]', 0,regex=True))#this means its going to replace all chars with 0

#print(dk.replace(to_replace=15, method='ffill'))#this means wherever 15 is there fill some value that occurs before it in row by replacing 15

#print(dk.replace(to_replace=15, method='bfill'))#it fills acc to upcoming value inplace of 15

# print(dk.head())#first 5 rows of dataset 

# print(dk.loc[1])#its going to provide the whole row information of roll no.=1 as rolno was setted index columwise

# print(dk.loc[[2,3,4]])#its going to print 2 ,3 ,4 rows columnwise givinf information

# print(dk.loc[5,'Salary'])#it will give the dedicated row 5 that is rollno value  at column 'Salary'

# print(dk.loc[1:3,'Salary'])#fromm 1 to 3 roll no salary will be printed

# print(dk.loc[dk['Salary']<9000])#it will print salaries which are less than 9000

# print(dk.loc[dk['Salary']<9000,['Name']])#it will print Name of all whose salary is greater than 9000 only

# print(dk.iloc[0])#it prints the row of dataframe acc to index and not rollno

# print(dk.iloc[[0,1,2]])#it will print the three rows of 0,1,2 indices 

# print(dk.iloc[:,0])#it prints all rows of first column

# print(dk.iloc[0:5,1])

# print(dk.iloc[0:5,0:1])#its like printing rows from 0 to5 and then those columns only that are 0 to 1

# bgroup=dk.groupby(by='Salary')

# print(bgroup)#its going to group by salary , in by provide a column name

# print(bgroup.groups)#its going to print acc to groups of the data with indices of the values

# b_group = dk.groupby(by = ['Salary' , 'Name'])#we can group based on two columns

# print(b_group.groups)#its going to print acc to two columns and their indices of occurence

# for group, data_frame in b_group:
#     print(group)#group made using certain column as parameter
#     print(data_frame)#in order to be in data frame


df1= pd.DataFrame({'Roll No':[1,2,3,4,5,6,7,8,9,10], 'Physics':[34,67,34,89,12,56,78,43,21,100]})

df2= pd.DataFrame({'Roll No':[1,2,3,4,5,6,7,8,9,10], 'Chemistry':[100,100,99,99,98,98,77,77,66,66]})

# print(pd.merge(dk,df1, on = 'Roll No'))#it will merge two datasets on basis of Roll No that is the same column

# print(pd.merge(df1,df2))#it merges two datasets based on the common column by default

df3= pd.DataFrame({'Roll No':[1,2,3,4,5,11,23,12,15,20], 'Maths':[100,100,99,99,98,98,77,77,66,66]})

# print(pd.merge(df1,df3))#it merges onn the basis of common roll numbers 

# print(pd.merge(df1,df3, how  ='left'))#it prints dataset based on the left that is df1 and will print those roll  number as null which do not match

#print(pd.merge(df1,df3, how  ='right'))#it prints dataset based on the right that is df3 and will print those roll  number as null which do not match

df4 = pd.DataFrame({'Roll No':[11,12,13,14,15,16,17,18,19,20], 'Physics':[55,66,77,88,99,100,97,92,82,83]})

# print(pd.concat([df1,df4]))#it joins or concatenated the two dataframes

ds = pd.read_csv(r'C:\Users\HP\OneDrive\Desktop\sample2.csv')
# print(ds.head())

# print(pd.pivot_table(ds, index='Branch',  aggfunc='count')) #it gives the count of evry subject considering branhc as index 

# print(pd.pivot_table(ds, index='Branch',  aggfunc='sum')) #it does the same thing like above but now it give sme of each subjects in each branch

# print(pd.pivot_table(ds, index='Branch',  aggfunc='max'))#now it gives the max

print(pd.pivot_table(ds, index='Branch', columns='Section', aggfunc='count'))# being more specific







