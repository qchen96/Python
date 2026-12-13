"""
Exercise 5 (pandas + matplotlib) using ../4_pandas/gradebook.csv

  a) Load the file; print how many rows, and how many missing values per column.
  b) Remove exact duplicate rows.
  c) Fill each missing exam2 / project score with that column's MEDIAN.
  d) Add a column 'final' = 30% exam1 + 30% exam2 + 40% project, rounded to 1 decimal.
  e) Add a column 'letter' using letter_grade() from ../2_testing/grades.py
     (hint: df["final"].apply(letter_grade); copy grades.py next to this file).
  f) Print the number of students per letter grade (value_counts).
  g) Print the average final score per major, highest first.
  h) Save a scatter plot of exam1 (x) vs final (y) as final_vs_exam1.png.
  i) Put the logic of (b)-(d) in a function prepare(df) that RETURNS a new
     DataFrame, and write two pytest tests for it with a tiny hand-made DataFrame.
"""
import pandas as pd

# your code here
# a) Load the file; print how many rows, and how many missing values per column.
df = pd.read_csv("gradebook.csv")
#df.info()
print(df.head())
# b) Remove exact duplicate rows.
df = df.drop_duplicates()

# c) Fill each missing exam2 / project score with that column's MEDIAN.
df.exam2 = df.exam2.fillna(df.exam2.median())
print(f"The median of exam 2 is:", df.exam2.median())
print("Fill in median for NaN value in Exam 2 Score:", df.exam2)
# d) Add a column 'final' = 30% exam1 + 30% exam2 + 40% project, rounded to 1 decimal.
df['final']=round((df.exam1*0.3 + df.exam2*0.3 +df.project*0.4),1)
print(f"With final grade:\n",df.head())
# e) Add a column 'letter' using letter_grade() from ../2_testing/grades.py
#    (hint: df["final"].apply(letter_grade); copy grades.py next to this file).
from grades import letter_grade
df['letter']=df.final.apply(letter_grade)
print(f"With letter grade:\n",df.head())
# f) Print the number of students per letter grade (value_counts).
print(f"Number of students per letter grade:\n")
print(df.groupby(df.letter).count())
# g) Print the average final score per major, highest first.
avg_score = df.groupby("major")['final'].mean().sort_values(ascending=False)
print(f"The average final score per major in descending order:\n")
print(avg_score) 

# h) Save a scatter plot of exam1 (x) vs final (y) as final_vs_exam1.png.
import matplotlib.pyplot as plt
plt.scatter(df.exam1,df.final)
plt.xlabel("Exam 1")
plt.ylabel("Final")
plt.title("Exam 1 vs. Final Score")
plt.savefig("final_vs_exam1.png")
plt.show()

# i) Put the logic of (b)-(d) in a function prepare(df) that RETURNS a new
 #    DataFrame, and write two pytest tests for it with a tiny hand-made DataFrame.
def prepare(df):
    df = df.drop_duplicates()
    df.exam2 = df.exam2.fillna(df.exam2.median())
    df['final']=round((df.exam1*0.3 + df.exam2*0.3 +df.project*0.4),1)
    return df

