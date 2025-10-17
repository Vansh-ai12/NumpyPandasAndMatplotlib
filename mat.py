import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import matplotlib.image as mpimg

plt.style.use('dark_background')#optional 

rollno = [1,2,3,4,5,6,7,8,9,10]
marks = [10,20,30,40,50,60,70,80,90,100]
            #  x  ,  y
# plt.scatter(rollno,marks)
# #its between rollno and marks like balls scattered acc to coordinates 
# plt.show()

# plt.scatter(rollno, marks, color='green')#just changed the color of dots of scatter plot


# plt.scatter(rollno, marks, color='green',marker='*')
# #marker is replace dots with different alternative

# plt.figure(figsize=(12,8))#its to define size of the graph plot
# plt.scatter(rollno, marks, color='green',marker='*')


# plt.figure(figsize=(8,8))
# plt.plot(rollno,marks,'bo',markersize=20)#'bo' b means blue color and o means circle
# #plot function can be used for any plots and graphs


temperature_pune = [25,34,56,44,55,66,77,88,99,100]
humidity_pune=[12,13,14,15,26,27,28,29,30,31]

temperature_banglore = [34,56,67,78,89,99,98,87,76,65]
humidity_banglore = [24,25,27,43,32,11,22,12,13,14]

# plt.figure(figsize=(8,8))
# plt.plot(temperature_pune,humidity_pune, 'ro' , markersize=15)

# plt.figure(figsize=(8,8))
# plt.xticks(np.arange(0,60,5))
# plt.yticks(np.arange(10,60,5))

# plt.plot(temperature_pune,humidity_pune,'ro', markersize=15)
# plt.plot(temperature_banglore,humidity_banglore,'bo',markersize=15)
# #two plots in one graph are plotted with the help of this

# plt.xlabel('Temperature')
# plt.ylabel('Humidity')

# plt.show()

df= pd.read_csv(r'C:\Users\HP\OneDrive\Desktop\IRIS.csv')
# print(df.head())

# plt.scatter(df['sepal_length'],df['petal_length'])#it just plots the scatter plot graph

# plt.plot(df['sepal_width'],df['petal_width'], 'go')

# plt.figure(figsize=(8,8))
# plt.xticks(np.arange(1,10,0.5))
# plt.yticks(np.arange(1,10,0.5))
# plt.plot(df['sepal_length'],df['petal_length'], 'ro', alpha=0.5, markersize=8)
# #alpha is just for transparency that is 50 percent
# plt.xlabel('Sepal Length')
# plt.ylabel('Petal Length')

# plt.show()


# plt.plot(rollno, marks, 'r-')#'r-' prints red line plot that is a straight line

# plt.plot(rollno, marks, linestyle='--')#linetyle is same as its name

# plt.plot(rollno, marks, linestyle='--', color='#728569')#color is to give color to line

# plt.plot(rollno, marks, linestyle=':', color='#728569')#colon is for dotted line

# 'solid'(default) '-'
# 'dotted' ':'
# 'dashed' '--'
# 'dashdot' '-.'
# 'None' or ''


# plt.plot(rollno, marks, linestyle=':', color='#728569',linewidth=15)
#linewidth is same as its name

#Multiplle plots on same figure

# study_hours = [2,3,4,4,5,6,7,7,8,9,9,10,11,11,12]
# marks=[6,10,15,20,34,44,55,60,55,67,70,80,90,99,100]

# # plt.figure(figsize=(8,8))
# # plt.xticks(np.arange(0,15,1))
# # plt.yticks(np.arange(0,100,5))

# # plt.plot(study_hours, marks, 'r-')
# #simple line plot between marks and study_hours

# plt.xticks(np.arange(0,15,1))
# plt.yticks(np.arange(0,100,5))

# plt.plot(study_hours,marks,'r-')
# plt.plot(study_hours, marks, 'bo')
# #to draw scatter and line plots in tthe same graph baldi

# plt.xlabel('Study Hours')
# plt.ylabel('Marks')

# plt.show()

# subjects = ['Maths', 'English', 'Science', 'Social Studies', 'Computer']
# marks=[89,90,45,78,99]

# # plt.bar(subjects,marks)


# # plt.bar(subjects,marks,color='green')

# colors=['red', 'blue', 'green', 'orange', 'purple']

# plt.bar(subjects,marks, color=colors)#this will make selection of colors possible from colors array



# plt.bar(subjects,marks,color=colors,width=0.6)#width is the width of bars


# plt.bar(subjects,marks, color=colors, edgecolor='white')
#this is to provide edge color of bars
# plt.bar(subjects,marks, color=colors, edgecolor='white',linewidth=4)
#linewidth is to give width to the edge 

# plt.bar(subjects,marks, color=colors, edgecolor='white', linewidth=4, linestyle='--')

# plt.barh(subjects,marks, color=colors)
# #to make horizontal bar graphs
# plt.show()


#Two Bar Plots on the same graph

# marks1 = [89,90,45,78,99]
# marks2=[78,56,34,90,12]

# plt.figure(figsize=(8,8))

# plt.bar(subjects, marks1)
# plt.bar(subjects,marks2)

# plt.xlabel('Subjects')
# plt.ylabel('Marks')
# plt.show()

#Alternative way

# subjects_len=np.arange(len(subjects))
# width=0.4

# plt.bar(subjects_len,marks1,width=width)
# plt.bar(subjects_len,marks2,width=width)

# plt.xlabel('Subjects')
# plt.ylabel('Marks')
# plt.show()

#a side by side way of making two bars at a time

# plt.bar(subjects_len,marks1,width=width, color=colors)
# plt.bar(subjects_len + width, marks2, width=width, color=colors , alpha=0.5 )

# plt.xlabel('Subjects')
# plt.ylabel('Marks')
# plt.show()

# dk=pd.read_csv(r'C:\Users\HP\OneDrive\Desktop\SUPERMARKET.csv')
# print(dk.head())

# payment_df=pd.DataFrame(df['Payment'].value_counts())
# print(payment_df)

# marks_50_students = np.random.randint(0,100, (50))

# print(marks_50_students)

# plt.hist(marks_50_students)
# plt.show()

# bins = np.arange(0,100,5)

# plt.figure(figsize=(6,6))

# plt.hist(marks_50_students , bins=bins, color='orange',rwidth=0.6, histtype='step')

# plt.xticks(np.arange(0,100,5))
# #for horizontal we need yticks
# #orientation is for horizontal or vertical direction of bars
# #rwidth is for width of bars
# #Hist types - 'bar' , 'barstacked', 'step', 'stepfilled'
# # plt.yticks(np.arange(0,100,5))


# plt.show()


#Two plots in same graph
# marks_50_students1=np.random.randint(0,100, (50))
# marks_50_studebts2=np.random.randint(0,100, (50))

# bins = np.arange(0,100,5)

# plt.figure(figsize=(6,6))

# plt.hist([marks_50_students1,marks_50_studebts2], bins=bins,color=['orange','blue'] )

# plt.xticks(np.arange(0,100,5))

# plt.xlabel('Marks')

# plt.ylabel('Frequency')

# plt.title('Marks of  Students of 2 Classes')

# plt.show()

# classes = ['Physics', 'Chemistry', 'Maths', 'Science', 'SST']
# marks=[89,45,78,23,90]

# plt.pie(marks,labels=classes)
# plt.show()
# textprops = {'fontsize':14, 'color':'k'}

# wedgeprops={'linewidth':3, 'linestyle':'-', 'edgecolor':'white'}

# colors = ['red', 'blue', 'green', '#9803fc', '#03c2fc']
# explode_values = [0.1,0.2,0,0,0]
# plt.pie(marks, labels = classes, colors=colors,autopct='%0.1f%%',explode=explode_values, shadow=True,radius=1,textprops=textprops,wedgeprops=wedgeprops)
# #autopct is to show the percentage share in piechart
# #explode is to make certain part push oooper ki taraf alag se dikhe
# #shadow adds shadow to each piece in piechart
# #radius increases the size of peichart as its atlast circle only na
# #textprops are like tools for text to be stylized or change the font
# #wedgeprops is the properties of that piece of piechart like pizza slice
# plt.title("Subjects and Average Scores")#to give title
# plt.legend()#to give like menu items or list of name of segments of piecharts
# plt.show()


study_hours = [2,3,4,4,5,6,7,7,8,9,9,10,11,11,12]
marks=[6,10,15,20,34,44,55,60,55,67,70,80,90,99,100]

# # plt.scatter(study_hours,marks)

# # plt.plot(study_hours,marks,'r--')

# # plt.show()

# #Subplots

# plt.figure(figsize=(8,8))

# plt.subplot(2,2,1)
# plt.scatter(study_hours, marks)

# plt.subplot(2,2,2)
# plt.plot(study_hours,marks,'r--')

# plt.subplot(2,2,3)
# plt.hist(marks)

# plt.subplot(2,2,4)
# plt.plot(study_hours,marks,'r-')
# plt.plot(study_hours,marks,'bo')

# plt.savefig('C:/Users/HP/OneDrive/Desktop/Numpy/subplot.png', facecolor='k')


# plt.show()

#Image Plots
img = mpimg.imread('C:/Users/HP/OneDrive/Desktop/Numpy/subplot.png')

plt.imshow(img, aspect=1.5, cmap='YlOrRd')#there can be many cmap colors
plt.colorbar()#it will give colorbar
#cmap changes the fudamental light dark shade of colorbar
plt.show()






