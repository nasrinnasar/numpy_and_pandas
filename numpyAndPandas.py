import numpy as np
import pandas as pd
#1. Create a numpy array containing the numbers from 1 to 10, and then reshape it to a 2x5
#matrix.
a=np.array([1,2,3,4,5,6,7,8,9,10])
b= a.reshape(2,5)
print(b)
print("****************************")
#2. Create a numpy array containing the numbers from 1 to 20, and then extract the
#elements between the 5th and 15th index.
c=np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20])
ele = c[5:15]
print("extracted elements",ele)
print("****************************")
#3. How to compute the mean, median, and standard deviation of a numpy array?Use the
#array you created above
print("mean",np.mean(c))
print("median",np.median(c))
print("Standard Deviation:",np.std(c) )
print("****************************")
#4. Write a NumPy program that creates a 2D array x of shape (3, 4) and a 1D array y of
#shape (4,). Subtract y from each row of x using broadcasting.

x = np.array([[10,20,30,40],[50,60,70,80],[90,92,94,98]])
y= np.array([2,10,20,30])
sub = x-y
print(sub)
print("****************************")
#5. Create a dataframe with the following columns: name, age, and gender. The dataframe
#should have 10 rows of data. (Score: 2)
data = {"name":["Nasrin","Ameer","Ezin","Farsin","fasil","Nasar","Sakeena","Hiba","vaffa","haya"],
        "age":[30,32,24,25,28,55,50,20,19,18],
        "gender":["Female","Male","Male","Female","Male","Male","Female","Female","Female","Female"]}
dataf = pd.DataFrame(data)
print(dataf)
print("****************************")
#1) Add a new column to the data frame created in question 1, called occupation.
#The values for this column should be Programmer, Manager, and Analyst,
#corresponding to the rows in the dataframe.
dataf["occupation"] = ["Programmer","Manager","Analyst","Analyst","Programmer","Programmer","Analyst","Analyst","Analyst","Programmer"]
print("updated data frame")
print(dataf)
print("****************************")
#2) Select the rows of the dataframe where the age is greater than or equal to 30.
print(dataf[dataf["age"]>=30])
print("****************************")

#3) Convert this dataframe to a CSV file and read that CSV file, and finally display
#the contents.
dataf.to_csv("employee.csv", index=False)
read_data = pd.read_csv("employee.csv")
print("csv read data:")
print(read_data)
