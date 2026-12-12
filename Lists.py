#Lists - A collection of multiple elements
# A built in data type that stores set of values

#it can store elements of different types(interger,, float, string etc)
# ex - for above line -- store = ["sravan",92,65.3,"Delhi"]
# ex marks = [94, 78.8,87 65.4]

'''marks = [94,78.8,87,65.4]
print(marks)
print(type(marks))
print(marks[0])
print(len(marks))# to check the length (no of elements)'''

'''student=["sravan",95.4,17,"Delhi"]
print(student)
student[0]="Haryaaksh" # we can change elements in listas well
student[2]=3
print(student)'''

#List Slicing
# Slicing allows you to create a new list that contains only the elements you want without modifying the original list.
# list_name[starting_idx:ending_idx] #ending idx is not included
#marks=[87,64,33,95,76]
#       0   1  2  3  4
#      -5  -4 -3 -2 -1 #negative index
#marks[1:4]is [64,33,95]

'''marks=[87,64,33,95,76]
print(marks[1:4]) # prints till index 3 which is 95 from 64
print(marks[1:]) # prints all elements
print(marks[:3]) # prints till  index 2 which is 33
print(marks[:])  # prints all values
print(marks[::-1]# prints values in reverse order from ast to first
print(marks[-5:-1]) ##prints from -5 to -2 values 87 to 95'''


'''del marks[0:2] # delete elements 0 and 1 87,64
print(marks[:]) # prints 33,95,76'''

#List Methods

'''#list=[2,3,4]
#1. append - list.append(5) # add one element at the end [4,2,3,5]
list=[4,2,3]
list.append(5)
print(list)'''

'''list=[1,2,3,5,20]
list.append(4)
print(list)'''

#2.extend - add multiple elements at a time
'''list=[2,3,4]
list.extend([5,6,"sravan","haryaaksh"])
print(list) # o/p- [2, 3, 4, 5, 6, 'sravan', 'haryaaksh']'''

#2.sort - sort in ascending order - ex-[2,3,4]
'''ages=[24,65,46,35]
ages.sort()
print(ages.sort) # prints nothing
print(ages) # prints ascending order which comes after sort command o/p-[24, 35, 46, 65]
print(ages.sort(reverse=True)) 
print(ages) # o/p [65, 46, 35, 24]'''


#3. reverse - reverse order 
'''ages=[24,65,46,35]
ages.reverse() # prints in reverse order [35,46,65,24]
print(ages)'''

#4. insert - insert element at perticular index
# Index places a new element at a specific index, shifting the current and subsequent items to the right

'''list = [2,1,4]
#list.insert(index, element)- in which index no do u want to add the element 
#list.insert(1,5)
#print(list) # o/p [2,5,1,4}
list.insert(0,9)
print(list) # o/p - [9, 2, 1, 4]'''

#5.remove - remove first occurrence of element
'''list=[2,1,3,1,3,6,3]
#list.remove(1) # provide element number to delete and it will remove first occurence element
#print(list) # o/p [2,3,1.3.6.3]'''

'''list.remove(3)
print(list) # o/p- [2, 1, 1, 3, 6, 3]'''

'''list = [2,5,1,4]
list.remove(5)
print(list) # o/p [2,1,4]'''

#6.pop - remove perticular element at index
'''list=[2,5,1,4]
list.pop(3) # added index number 3 which meeans removes elelmt no3 which is last element and it's value  4
print(list) # o/p [2,5,1] '''

#list.  shows the list of methods available for list data type

'''my_list=[]
for i in range(5):
    my_list.insert(0,i+1)
print(my_list)    #o/p is [5,4,3,2,1]'''

'''my_list=[10,1,8,3,5]
total=0
for i in range(len(my_list)): # length command return no of elememts as 5 it become range(5)
    total += my_list[i]
print(total) # o/p is 27 (addition of all from index 0 to 4 total = total+my-list[0] then [1]  [2]...)   '''          

#But the for loop can do much more. It can hide all the actions connected to the list's indexing, and deliver all the list's elements in a handy way.

'''my_list=[10,1,8,3,5]
total=0
for i in my_list:
    total += i # the i variable is assigned the values of all the subsequent list's elements
print(list)'''

# Q - WAP -
#step 1: create an empty list named beatles;
#step 2: use the append() method to add the following members of the band to the list: John Lennon, Paul McCartney, and George Harrison;
#step 3: use the for loop and the append() method to prompt the user to add the following members of the band to the list: Stu Sutcliffe, and Pete Best;
#step 4: use the del instruction to remove Stu Sutcliffe and Pete Best from the list;
#step 5: use the insert() method to add Ringo Starr to the beginning of the list.
'''beatles = []
print(beatles)
beatles.append("John Lennon")
beatles.append("McCartney")
beatles.append("George Harrison")
print(beatles)
for i in range(2):
    member=input("Add a member :")
    beatles.append(member)
print(beatles)
del beatles[3:5]
print(beatles)
beatles.insert(0,"Ringo Starr")
print(beatles)'''
    

'''lst = [1,2,3,4,5]
lst_2 = []
add = 0
for i in lst:
    add += i
    lst_2.append(i)
print(lst_2)'''    

'''list_1 = ["A", "B", "C"]
list_2 = list_1[:] # The slice operator [:] creates a new copy of the entire list.
list_3 = list_2[:]

del list_1[0] # list_1 is now ['B', 'C']
del list_2[0] # list_2 is now ['B','C']  
# list_3 is still ['A', 'B', 'C'] because it was created as a copy of list_2 before the deletion.

print(list_3)'''


#Iterate through the list using a for loop.
#Print each server name.
#Count the total number of servers.
#Print the final count.

'''count=0
servers = ["Linux", "Windows", "Ubuntu", "AWS"]
for server in servers:  #Here server receives one item from the list during each iteration.
    print(servers)
    count+=1
print("Total count :", count)'''
    
   
#Iterate through the list.
#Print CPU values greater than 70.
#Count high-CPU servers.
#Calculate the average CPU usage.

'''cpu_usage = [25, 80, 45, 90, 60, 95, 30, 75]
count=0
total=0
for cpu in cpu_usage:
    print(cpu) #cpu represents the current value
    if(cpu>=70):
        print("High cpu",cpu)
        count+=1
    total+=cpu
average=total/len(cpu_usage)    
print("Total high CPU servers:", count)
print("Average CPU usage:", average)'''


'''list=[24,65,46,35]
print(list[::-1]) #o/p [35, 46, 65, 24]
list.extend([1,5,"haryaaksh","python",1,46])
list.append(99)
for i in list:
    print(i)'''
'''print(list)
print(len(list)) #total 9 volues
print(list.count(46)) # count is 2 (2 times occurs in list)
del list[0] # deletes 0 element and it is 23
print(list.pop()) # deleted last element
print(list.pop(7)) #emoves eleement 7 which is value 1
list.insert(0,7)
print(list)'''

#---------------------
 # Listd with for loops practice
#---------------------

#1.
'''servers = ["Web-Server", "DB-Server", "App-Server", "Nginx-Server", "Jenkins-Server"]
for server in servers:
    print(server)'''
    
#servers – stores the list of server names.
#server is a variable that holds one list element during each iteration

#2.print only even number ID's
'''server_ids = [101, 102, 103, 104, 105, 106, 107, 108]
for num in server_ids:
    if(num%2 == 0):
        print(num)
print("THe above list printed even ID number")'''        

#3.
'''1. Use a for loop to iterate through the list.
2. Print each service name with the message SERVICE CHECK.
3. Use an if condition to check whether the service name is "Docker".
4. If it is Docker, print Docker service requires special monitoring.
5. For all other services, print Normal service monitoring.'''

'''services = ["SSH", "Apache", "Docker", "Jenkins", "Nginx"]
for service in services:
    if (service == "Docker"):
        print(service, "- service requires special monitoring")
    else:
        print(service, "- Normal service monitoring")'''      
#Is Docker a variable or a string value
#You need to handle two possibilities:
# If the service is Docker.
#Otherwise, for every other service.
#


#4. monitoring CPU utilization across Linux servers.
#1. Use a for loop to iterate through the list.
#2. If CPU usage is greater than or equal to 80, print HIGH CPU USAGE.
#3. Otherwise, print NORMAL CPU USAGE.
#4. Print the CPU value along with the message.

'''cpu_usage = [25, 45, 85, 92, 60, 95, 35]
for value in cpu_usage:
    #print(value, "- CPU USAGE")
    if (value >= 80):
        print(value, "- HIGH CPU USAGE")
    else:
        print(value, "- NORMAL CPU USAGE")'''


#5. monitoring disk utilization on Linux servers.

#- If disk usage is greater than or equal to 90: print CRITICAL DISK USAGE.
#- If disk usage is greater than or equal to 70 but less than 90: print WARNING DISK USAGE.
#- Otherwise: print NORMAL DISK USAGE.

'''disk_usage = [35, 65, 82, 95, 50, 90, 20]
for value in disk_usage:
    #print(value, "Disk Usage")
    if(value >= 90):
        print(value, "- CRITICAL DISK USAGE")
   
    elif(value<90 and value>=70): ## below comments for thsi line
     
         print(value, "- WARNING DISK USAGE")
    else:
         print(value, "- NORMAL DISK USAGE")'''
         
            
#Both conditions must be true.

#- Value must be greater than 90.
#- Value must also be greater than or equal to 70.
#Think of the three conditions:
#- if: 90 or above.
#- elif: 70 or above AND below 90.
#- else: Everything below 70.

#6. list of server memory utilization percentages.

'''Conditions:
1. Memory usage greater than or equal to 90 → CRITICAL MEMORY
2. Memory usage greater than or equal to 75 but below 90 → WARNING MEMORY
3. Memory usage below 75 → NORMAL MEMORY'''

'''memory_usage = [40, 75, 88, 95, 60, 82, 30]
for value in memory_usage:
    #print(value, "- memory usage")
    if(value>=90):
        print(value, "- CRITICAL MEMORY")
    elif(value>=75 and value<90):
        print(value, "- WARNING MEMORY")
    else:
        print(value, "- NORMAL MEMORY")'''



#7.CPU utilization values from five production servers.

#Classification rules:
#1. CPU usage greater than or equal to 90 → CRITICAL - Immediate attention required
#2. CPU usage greater than or equal to 75 but below 90 → WARNING - Monitor server
#3. CPU usage below 75 → HEALTHY - Server operating normally

'''server_cpu = [45, 92, 78, 30, 85]
for value in server_cpu:
    #print(value)
    if(value>=90):
        print(value,"- CRITICAL - Immediate attention required")
    elif(value>=75 and value<90):
        print(value,"- WARNING - Monitor server")
    else:
        print(value,"- HEALTHY - Server operating normally")
print("Server health monitoring completed")'''

#8. 
'''servers = [
    ("Web-Server", 85),
    ("DB-Server", 95),
    ("App-Server", 45),
    ("Jenkins-Server", 78)
]

for server_name,cpu_usage in servers:
    #print(server_name, cpu_usage)
    if( cpu_usage >= 80 ):
        print( server_name, cpu_usage ,"- High CPU" )
    else:
        print( server_name, cpu_usage ,"- Normal CPU" ) '''
 
#- server_name and cpu_usage as two loop variables.
# Tuple unpacking to retrieve both values.        
#Important concept: This is called tuple unpacking. 
#Python automatically assigns the first value to server_name and the second value to cpu_usage.        

# Imp - uisng % sign to print the % symbol in the output.
'''servers = [
    ("Web-Server", 65),
    ("DB-Server", 92),
    ("App-Server", 78),
    ("Jenkins-Server", 45),
    ("Nginx-Server", 88)
]'''

'''Your tasks:
1. Use a for loop with two variables.
2. Use if/elif/else conditions.
3. Apply these rules:
4. Print the server name, memory percentage and status. '''

#Memory usage	Status
#90% or above	CRITICAL
#70% to below 90%	WARNING
#Below 70%	NORMAL

'''for server_name, memory_usage in servers:
    #print(server_name,memory_usage, "%")
    if(memory_usage>=90):
        print(server_name,"-", memory_usage, "%","- CRITICAL")
    elif(memory_usage>=70 and memory_usage<90):   
        print(server_name,"-", memory_usage, "%","- WARNING")
    else:
        print(server_name,"-", memory_usage, "%","- NORMAL")''' 


#Linux Service Monitoring
'''services = [
    ("SSH", "running"),
    ("Apache", "stopped"),
    ("Docker", "running"),
    ("Jenkins", "failed"),
    ("Nginx", "running")
]

#Service status	Output
#running	SERVICE HEALTHY
#stopped	SERVICE STOPPED
#failed	SERVICE FAILURE – Immediate attention

for server_name, status in services:
    #print(server_name,"-", status)
    if(status == "running"):
        print(server_name,"-", "SERVICE HEALTHY") 
    elif(status == "stopped"):
        print(server_name,"-", "SERVICE STOPPED")  
    else:
        print(server_name,"-", "SERVICE FAILURE – Immediate attention") ''' 

#4.Three-variable tuple unpacking
#AWS EC2 Instance Health Monitoring
'''instances = [
    ("EC2-Web-01", "running", 45),
    ("EC2-DB-01", "running", 92),
    ("EC2-App-01", "stopped", 0),
    ("EC2-Web-02", "running", 85),
    ("EC2-DB-02", "stopped", 0)
]

for instance_name,instance_status,cpu_usage in instances:
    #print(instance_name,instance_status,cpu_usage)
    if(instance_status == "stopped"):
        print(instance_name,"-","INSTANCE STOPPED")
    elif(instance_status == "running" and cpu_usage>=90):
        print(instance_name,"-","CRITICAL CPU")
    else:   
        print(instance_name,"-","INSTANCE HEALTHY")'''


#5.Combined Linux Server Health Monitoring  
#This question combines multiple variables, list iteration and nested conditions.















