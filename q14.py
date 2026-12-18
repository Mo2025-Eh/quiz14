
import numpy as np


data1=np.loadtxt("data_2019.txt",dtype=float)
data2=np.loadtxt("data_2020.txt",dtype=float)
data3=np.loadtxt("data_2021.txt",dtype=float)
total_data=np.concatenate((data1,data2,data3))
total_data_2d=total_data.reshape(9,5)
# print(total_data_2d)
# ----------------------------------------------------------

data1_array_2d=data1.reshape(3,5)
# print(data1_array_2d)
# print("-"*50)
data2_array_2d=data2.reshape(3,5)
# print(data2_array_2d)
# print("-"*50)
data3_array_2d=data3.reshape(3,5)
# print(data3_array_2d)
# print("-"*50)
# ---------------------------------------------------
Mean1=data1_array_2d.mean(axis=1)
# print(Mean1)
Mean2=data2_array_2d.mean(axis=1)
# print(Mean2)
Mean3=data3_array_2d.mean(axis=1)
# print(Mean3)
# ---------------------------------------------
list1=["2019","2020","2021"]
year=np.array(list1)
# print(year)
data=np.concatenate((Mean1,Mean2,Mean3))
# print(data)
data_2d=data.reshape(3,3)
print(data_2d)
result=np.vstack([year,data_2d])
# print(result)
# ------------------------------------------------------------
M_max=np.amax(data_2d)
print(M_max)
row,col=np.where(data_2d==M_max)
print(row,col)
print(f"year : {row[0]+2019} , month : {col[0]+1}")


