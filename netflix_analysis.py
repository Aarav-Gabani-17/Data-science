import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("project-working/netflix_titles.csv") # we have to give relative path if file is in subfolder of current working directory

"""             # First we will get overview and columns of data

print(df.info())
print(df.columns) 

             # To get null values info in data

print(df.isnull().sum())
"""
             # Clean empty values in the data

df.dropna(inplace=True) # drop all rows with empty values
                        # inplace=True means to make the changes in the original dataframe
#print(df.info())
#print(df.head(10))            

             # To reset index column from data

df.reset_index(drop=True, inplace=True)  # drop=True means to drop the old index column and inplace=True means to make the changes in the original dataframe
#print(df.head(10))            

             # Sort data according to its release year

df=df.sort_values(by="release_year")              
#print(df["release_year"].head(10))  # To check release year column is sorted or not
#print(df["duration"].head(10))  # To check any column


             # GRAPHICAL REPRESENTATION OF DATA

#? Q1 : top 10 movies with highest duration
# you have to remove minutes from duration column and convert it to integer type to sort it properly and plot it in bar graph

                       # Data Cleaning

df1=df[df["type"]=="Movie"]  # bcz tv serial had season in duration  so we want only movies with duration in minutes

df1["duration"]=df1["duration"].str.replace(" min","")  # remove " min
df1["duration"]=df1["duration"].astype(int)  # convert to integer type

                 # Set top 10 duration data

df1=df1.sort_values(by="duration", ascending=False)  
x=df1["title"].head(10)  # get top 10 movies with highest duration
y=df1["duration"].head(10)  # get top 10 movies with highest

plt.subplot(1,2,1)

plt.bar_label(plt.barh(x,y,color="orange",zorder=3)) # bar_label is used to display the value of each bar on top of it, zorder is used to set the order of the bars, higher zorder means the object will be on top of overlay 
plt.xlabel("Movie Titles",fontsize=10,fontweight='bold') 
plt.xticks(rotation=90,fontsize=7,fontweight='bold')  # rotation is used to rotate the x-axis labels, here we have rotated it by 90 degrees to make it more readable
plt.ylabel("Duration in minutes",fontsize=10,fontweight='bold')   
plt.title("Top 10 Movies with Highest Duration",fontsize=15,fontweight='bold')
plt.grid(color='green', linestyle=':', linewidth=0.5, zorder=0)  
plt.subplots_adjust(left=0.2)  # Adjust the left margin to prevent label cutoff

plt.subplot(1,2,2)
plt.scatter(df1["release_year"],df1["duration"],color='blue',marker='x',s=1,zorder=3)
plt.title("Release Year vs Duration of Movies",fontsize=15,fontweight='bold')
plt.xlabel("Release Year",fontsize=10,fontweight='bold')
plt.ylabel("Duration in minutes",fontsize=10,fontweight='bold') 
plt.suptitle("Movies Duration Analysis",fontsize=20,fontweight='bold')  # suptitle is used to set the title for the entire figure
plt.show()

#print(df['country'].head(20)) 
#print(df1)


                         # Pie chart

#? Q2 : share of TV serial and movies in the data                         

print(df.columns)             
xp=df['type']
print(xp.unique())
#print(xp.isnull().sum())
yp=df['type'].map({'Movie':1 ,'TV Show':0})


plt.pie(yp.value_counts(),labels=xp.unique(),autopct='%1.1f%%')       #* alternative : plt.pie(yp.value_counts(),labels=['movie' ,'tv show'],autopct='%1.1f%%') 

#! We use yp.value_counts() instead of yp because yp contains individual entries (1 and 0), so it will give finite number of slice value error.
#* whereas value_counts() groups identical values and counts their occurrences,
# giving us the actual sizes of the two pie slices.

#! We use xp.unique() instead of xp because xp contains all 5332 category entries,
#* whereas unique() returns only distinct category names (Movie and TV Show),
# giving us exactly two labels corresponding to the two pie slices.

plt.title("Shares of TV-Serial and Movies")   
plt.show()

                                 # BAR CHART
   
#? Q3 : year with highest number of releases

df2=df['release_year'].value_counts()  #* Counts how many Netflix titles were released in each year (Year = Index, Count = Values).

top10 = df2.sort_values(ascending=False).head(10)  #* # Sorts release years by their release count in descending order and selects the top 10.
plt.pie(top10.values,labels=top10.index,autopct='%1.1f%%',colors= [
    "#101181",
    '#023E8A',
    '#0077B6',
    '#0096C7',
    '#00B4D8',
    '#48CAE4',
    '#90E0EF',
    '#ADE8F4',
    '#CAF0F8',
    '#E0FBFC'
])

plt.title('Year wise number of movie release distribution')
plt.show()


                         # GENRE distribution

df3=df['listed_in'].str.split(',').explode()
genre=df3.value_counts().head(10)  #* Counts how many Netflix titles belong to each genre and selects the top 10 genres.
plt.subplot(1,2,2)
plt.pie(genre.values,labels=genre.index,autopct='%1.1f%%',colors = [
    "#FFD580", "#FFCBA4", "#FBCEB1",
    "#FAC898", "#F4A460", "#F08050",
    "#FFA500", "#FF8C00", "#F28500",
    "#CC5500"
]
)
plt.suptitle('Top 10 Genre Distribution')
plt.title('PIE chart')
plt.subplot(1,2,1)
plt.bar_label(plt.barh(genre.index,genre.values,color="gray"))
plt.title('BAR graph')
plt.xlabel('GENRE')
plt.ylabel('MOVIES PER GENRE')
plt.subplots_adjust(left=0.137)
#* adjust hthis space accordingly by watching configure in adjust in graph manipulation in matplot tab
plt.show()
#print(genre)


#? Q4  : No. of movies released before 2000

ans=df[df['release_year']<2000] #! This will give you all underlying rows not only that column
ans_id=ans['show_id']
ans_release_year=ans['release_year']
number_of_movies=ans_release_year.count() #* Alternative = len(ans_release_year)
print("Number of movies released before 2000:", number_of_movies)  #* Prints the total number of movies released before the year 2000.

#?  Q5  : content added to netflix each year

year=df['release_year']
per_year_count=year.value_counts().sort_index()
#! we use .sort_index() so that year place in chronological order...(2020,2019,2018) like that , otherwise plot will be wrong if (2020,2017,2019) order is like this...

print(per_year_count)
plt.plot(per_year_count.index,per_year_count.values,color="red",marker='o',markersize='4')
plt.title('count vs year',fontweight='bold')
plt.xlabel('year')
plt.ylabel('count')
plt.show()

#?   Q6  : line graph for Movies and TV shows released from 2010 onwards ...

df4=df[df['release_year']>=2010]
y1=df4[df4['type']=='Movie']['release_year'].value_counts().sort_index()
y2=df4[df4['type']=='TV Show']['release_year'].value_counts().sort_index()

#* [condition][column]   
#* ['release_year].value_counts() will go to that columbn and find counts accordingly
#* .value : counts  & .index : year , so we will sort index wise

"""
#* output in y1

   release_year
  2010      139
  2011      132
  2012      159
  2013      195
  2014      234
"""
print(y1.head(),y2.head())
plt.plot(y1.index,y1.values,color='red',label='Movie',marker='o',markersize='3')
plt.plot(y2.index,y2.values,color='blue',label='TV Show',marker='o',markersize='3')
plt.xlabel('year of release',fontsize=12,fontweight='bold')
plt.ylabel('number of release',fontsize=12,fontweight='bold')
plt.title('TV show & Movie 2010 onwards',fontsize=15,fontweight='bold')
plt.legend()
plt.grid(linestyle=':',color='green')
plt.show()


#?  Q7 : Top 10 country having most number of Movie + TV-shows

movie=df[df['type']=='Movie']['country'].value_counts().head(10)
tv=df[df['type']=='TV Show']['country'].value_counts().head(10)
combine=df['country'].value_counts().head(10)

plt.subplot(1,3,3)
plt.pie(combine.values,labels=combine.index,autopct='%1.1f%%',colors = [
    '#FFFDE7', '#FFF9C4', '#FFF59D', '#FFF176',
    '#FFEE58', '#FFEB3B', '#FDD835', '#FBC02D',
    '#F9A825', '#F57F17'
])
plt.title('combine result')
plt.subplot(1,3,2)
plt.bar_label(plt.barh(movie.index,movie.values,color='teal'))
plt.xlabel('country')
plt.ylabel('movies')
plt.title('category : movie')
plt.subplot(1,3,1)
plt.bar_label(plt.barh(tv.index,tv.values,color='teal'))
plt.xlabel('country')
plt.ylabel('TV-Shows')
plt.title('category : TV-Shows')
plt.suptitle('TOP 10 countries')
plt.show()
