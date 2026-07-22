#CSV
#read operation


f=open('data.csv','r')
import csv
r=csv.reader(f)
for i in r:
    print("rows",i)

#write operation
data=[['name','age',"place"],['arun',23,'ekm'],['anu',24,'aluva']]
f=open('data1.csv','w')
w=csv.writer(f)
w.writerows(data)
f.close()