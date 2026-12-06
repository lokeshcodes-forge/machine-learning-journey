import numpy as np
data = np.array([10,20,30,40,50])

array = np.array(data)
print(data)
print("Mean:",np.mean(data))
print("Meadian:",np.median(data))
print("Standard Deavition:",np.std(data))
print("Python list:",data*2)
print("numpy array:",array *2)
#vectorized operations

print("addition:",data+10)
print("subration",data-5)
print("multiplication:",data*2)
print("division",data/10)
print("square:",data**2)
# numpy indexing
print(data[0])#frist element
print(data[2])#thrid element
print(data[-1])#last element
#slicing
print(data[1:4])
print(data[:3])
print(data[2:])
print(data[-3:])
# boolean filtering
print(data[data>25])
print(data[data<30])
print(data[data==30])
#aggreation
print(np.sum(data))
print(np.min(data))
print(np.max(data))
print(np.mean(data))
print(np.var(data))




