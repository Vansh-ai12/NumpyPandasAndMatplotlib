import seaborn as sns
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#Seaborn is a python data visualisation library based on matplotib. iT
#provides a high-level interface for drawing attractive and informative
#statistical graphics


roll_no = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]

marks = [23,45,67,89,56,34,21,45,67,32,67,76,33,21,45]

sample_df = pd.DataFrame({"Rollno" : roll_no, "Marks":marks})

# # print(sample_df.head())4

# sns.lineplot(x= 'Rollno', y='Marks' , data = sample_df)#this plots the line graph
# plt.title("Student Marks")#it sets the title

# plt.show()#it shows the graph

#Some datasets or datarames already loaded into seaborn
seaborn_df = sns.load_dataset('planets')
# print(seaborn_df.head())

df = pd.read_csv(r'C:\Users\HP\OneDrive\Documents\hr_data.csv')
# # print(df.head())

# sns.lineplot(x='number_project', y='average_montly_hours', data = df)#to create a graph between two parameters or columns from a dataset

# plt.show()

# sns.lineplot(x= 'promotion_last_5years', y='left' , data=df)
# plt.show()

# plt.figure(figsize =(12,6))#without it data will contract that is it will be conjusted
# sns.lineplot(x ='department', y='left' , data=df)
# plt.show()

# sns.lineplot(x='number_project', y= 'average_montly_hours', data = df ,hue='left')#we are going to get 2 graohs one who have left the company and another who have not left the company as hue=left

# sns.lineplot(x='number_project', y= 'average_montly_hours', data = df, hue='department')
# plt.show()

# plt.figure(figsize=(12,6))
# sns.lineplot(x='number_project', y= 'average_montly_hours', data = df, hue='left', style='department',legend='full',palette='flare')
# #style parameter adds different type of styles based on column of the graph
# #legend=false , we  will not see the legend that is the data of dife=ferent styles of  lines in department
# #pallete changes the colors of the lineplot
# plt.show()

# sns.distplot(df['time_spend_company'])#it creates histogram graph for the following colummn in csv dataset
# sns.distplot(df['left'])
#sns.distplot(df['average_monthly_hours'])
# plt.show()

# print(df.describe())

# bins=[2,3,4,5,6,7,8,9,10]#bins are like scale
# # sns.distplot(df['time_spend_company'],bins=bins,kde=False)
# #kde=false means that curve on histogram will be vanished
# # plt.xticks(bins)#xticks=c axis data
# sns.distplot(df['time_spend_company'],bins=bins,hist=False)
#if hist=false then only curve willleft

# sns.distplot(df['time_spend_company'],bins=bins,rug=True,hist_kws={'color':'red', 'edgecolor':'blue','linewidth':3, 'alpha':0.5},kde_kws={'color':'orange', 'linewidth':0.5})
# #rugs = true displays detaailed information about curve and histogram
# #hist_kws 
# plt.show()

titanic_df = sns.load_dataset('titanic')
# # print(titanic_df.head())
# plt.figure(figsize=(12,6))
# # sns.scatterplot(x='age' , y='fare',data=titanic_df, hue='alive', style='class',palette='inferno',alpha=0.5)
# # #hue here is to check if alive? yes orno in terms of thaat data is plotted with two colors
# # # in style parameter you get data plotted in a scatterplot in a more differentiated manner and differently
# # #palette helps to add colors and thier harmony to the plot
# # #alpha is used when you want to modify the transparenccy of the chart


# sns.scatterplot(x='age' , y='fare',data=titanic_df, hue='alive', style='class')
# sns.lineplot(x='age' , y='fare', data = titanic_df , color='green')
# plt.title("Titanic Data Analysis")
# plt.show()

# sns.barplot(x='class' , y='fare', data = titanic_df)

# sns.barplot(x='class' , y='fare', data = titanic_df, hue='sex')
#hue divides the whole bar into two catogories based on sex

# sns.barplot(x='class' , y='fare', data = titanic_df, hue='sex', palette='inferno')
#palette is like color or theme to the whole plot


# sns.barplot(y='class' , x='fare', data = titanic_df, hue='sex', palette='inferno', orient = 'h')
#orient =h where h stands for horizonntal will make graph horizontal

# sns.barplot(y='class' , x='fare', data = titanic_df, hue='sex', palette='inferno', estimator=np.max)#np.min or np.mean
#its the middle line of a bar and it shhows max in this case

# sns.barplot(x='class' , y='fare', data = titanic_df, hue='sex', palette='inferno', ci=100, errcolor='red', errwidth=10)
#ci is the size of the confidence interval and is between 1 to 100
#err wwidth aand errcolor corresponds to their meaning for the ci line in between evry bar

# sns.barplot(x='class' , y='fare', data = titanic_df, hue='sex', palette='inferno',saturation=0.3)
# #saturation is less it moves towards black and white and the more saturation , the colorful it appears
# plt.show()


flight_df = sns.load_dataset('flights')

# print(flight_df.head())

flight_df = flight_df.pivot(index="month",columns="year", values="passengers")

# print(flight_df.head())

plt.figure(figsize=(12,6))
# sns.heatmap(flight_df)#heatmap are like value in terms of column and row paramters but they are reperented based on color tone that is like heat

# sns.heatmap(flight_df,annot=True,fmt='d')
#annot is annotation

# sns.heatmap(flight_df,annot=True,fmt='d', linecolor='k', linewidths='5')
# #line color is color in which k represents black color and linewidth is how thick the line as seperation would be


# sns.heatmap(flight_df,annot=True,fmt='d',linecolor='k', linewidths='5',cmap='Reds')
#cmap is color map which changes color and intensity or heat accordingly

# sns.heatmap(flight_df,cbar=False)
# #it shows basic heatmap

# grid_kws={"height_ratios":(.4,.05), "hspace": .4}

# f,(ax,cbar_ax) = plt.subplots(2,gridspec_kw=grid_kws)

# ax=sns.heatmap(flight_df, cbar_kws={"orientation":"horizontal"}, ax=ax, cbar_ax=cbar_ax)

sns.heatmap(titanic_df.corr())

plt.show()

