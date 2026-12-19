'''def val(a,b):
    return a+b
print(val(5,9))'''    

'''def val(b,a=5):
    return a*b
print(val(7))    
print(val(5,8))'''


'''def square(a):
   s = a**2
   return s # return a**2
print(square(6))'''  

'''def check_even(a):
    even = (a%2==0)
    if even:
        return "even"
    else:
        return "odd"   
print(check_even(7)) '''

'''def find_largest(a,b):
    if(a>b):
        return a
    else:
        return b
print(find_largest(15,25))
print(find_largest(45, 15))'''

'''def rectangle_area(l,b):
    area = l*b
    return area
print(rectangle_area(5,7))'''


'''Write a function called count_characters().

Requirements:

Take a string as a parameter.

Count the number of characters in the string.

Return the count.'''

'''def count_characters(word):
    return len(word)
print(count_characters("python"))'''
   

#Question 1 — Linux Server Disk Monitoring

#Your team manages multiple Linux servers. You need to write a Python function that checks disk usage and identifies whether a server requires attention.

'''def check_disk_usage(disk_usage):
    if(disk_usage>=90):
        return "CRITICAL"
    elif(disk_usage>=70):
        return "WARNING"
    else:
        return "NORMAL"
check = check_disk_usage(92)
print("DISK USAGE",":",92,"%", check)'''

    
#2.Your team monitors CPU utilization across multiple EC2 instances.
#You need to create a reusable Python function to identify instances that require attention.

'''def check_instance_health(instance_name,cpu_usage):
    if(cpu_usage>=90):
        return "CRITICAL"
    elif(cpu_usage>=75):
        return "WARNING"
    else:
        return "NORMAL"
check = check_instance_health("web-server-01",95)      
print("web-server-01 -","CPU: 95% -", check)
check = check_instance_health("app-server-01",82) 
print("app-server-01 -","CPU: 82% -", check)
check = check_instance_health("db-server-01",45) 
print("db-server-01 -","CPU: 45% -", check)'''



#3.

'''def check_memory_usage(server_name,memory_usage=80):
   if(memory_usage>=90):
        return "CRITICAL"
   elif(memory_usage>=80):
        return "WARNING"
   else: 
        return "NORMAL"

check = check_memory_usage(server_name="linux-server-01", memory_usage=95)
print("linux-server-01 -","Memory : 95%","-",check)
check = check_memory_usage(server_name="linux-server-02", memory_usage=85)
print("linux-server-02 -","Memory : 85%" ,"-",check)
check = check_memory_usage(server_name="linux-server-03")
print("linux-server-03 -","Memory : 80%","-",check)'''

#_____________
#4.Very Imp 
#____________
'''ec2_instances = {
    "web-server-01": "running",
    "app-server-01": "stopped",
    "db-server-01": "running",
    "test-server-01": "terminated"
}


Your task is to create a function that checks EC2 instance status and returns the appropriate health message.
Requirements
1. Create a function

Function name:check_ec2_status()

Accept two parameters:
- instance_name
- instance_status

2. Apply these conditions
EC2 status	Returned message
running	Instance is healthy
stopped	Instance is stopped
terminated	Instance is terminated
Any other status	Unknown instance status
3. Use this dictionary
ec2_instances = {    "web-server-01": "running",    "app-server-01": "stopped",    "db-server-01": "running",    "test-server-01": "terminated"}


4. Use a for loop
Iterate through the dictionary using .items().
Pass the instance name and status to your function.

5. Print the results
Expected output:
web-server-01 - Instance is healthy
app-server-01 - Instance is stopped
db-server-01 - Instance is healthy
test-server-01 - Instance is terminated'''



'''def check_ec2_status(instance_name,instance_status):
        if(instance_status == "running"):
           return "Instance is healthy"
        elif(instance_status == "stopped"):
           return "Instance is stopped"
        elif(instance_status == "terminated"):
           return "Instance is terminated"     
        else:
           return "Unknown instance status"
ec2_instances = {
    "web-server-01": "running",
    "app-server-01": "stopped",
    "db-server-01": "running",
    "test-server-01": "terminated"
}            
for instance_name,instance_status in ec2_instances.items():
  check = check_ec2_status(instance_name,instance_status)
  print(instance_name, "-", check)'''


#-----------
#imp steps to write the code
#Your function receives one instance name and one status at a time.
#Dictionary stores multiple EC2 instances
#For loop processes all instances
#Function call inside the loop
#The function receives the current instance information, evaluates it and returns a message.
#This repeats for all four instances.

'''Understand the execution flow
1. Define the function

check_ec2_status()

2. Create the dictionary

ec2_instances

3. Iterate using for loop

ec2_instances.items()

4. Call the function

check_ec2_status(instance_name, instance_status)

5. Print the health message

You need to organize the program into three parts:
1. Create the EC2 dictionary.
2. Create a function that checks one instance using its two parameters.
3. Outside the function, iterate through the dictionary and call the function for every instance.'''
#---------


#5.Linux Server Disk Monitoring
#Your team monitors disk utilization across multiple Linux servers. You receive disk usage information and need to identify which servers require attention.


'''def check_disk_status(server_name,disk_usage):
    if(disk_usage>=90):
        return "CRITICAL"
    elif(disk_usage>=70):
        return "WARNING"
    else: 
        return "NORMAL"
server_disk = [
    ["web-server-01", 95],
    ["app-server-01", 75],
    ["db-server-01", 45],
    ["backup-server-01", 92],
    ["test-server-01", 60]
]
for server_name,disk_usage in server_disk:
    check = check_disk_status(server_name,disk_usage)
    print(server_name,"-","Disk:",disk_usage,"%","-",check)'''




#6.AWS EC2 Monitoring using Dictionaries and Nested Loops

    

def check_ec2_health(environment, instance_name, status, cpu):
    if(status == "stopped"):
        return "INSTANCE STOPPED"
    elif(status == "running" and cpu>=90):
        return "CRITICAL"
    elif(status == "running" and cpu>=75):
        return "WARNING"
    elif(status == "running" and cpu<75):
        return "HEALTHY"
    else:
        return "UNKNOWN STATUS"
ec2_data = {
    "Production": {
        "web-server-01": {"status": "running", "cpu": 95},
        "app-server-01": {"status": "running", "cpu": 65},
        "db-server-01": {"status": "stopped", "cpu": 0}
    },
    "Development": {
        "dev-server-01": {"status": "running", "cpu": 45},
        "test-server-01": {"status": "running", "cpu": 85}
    }
}

for environment,instances in ec2_data.items():
    print(environment)
    print(instances)
    for instance_name,details in instances.items():
       print(instance_name)
       print(details)
       status = details["status"]
       cpu = details["cpu"]   
       print(status)
       print(cpu)

       check = check_ec2_health(environment, instance_name, status, cpu)
       print(environment, "-", instance_name, "-", "CPU:", cpu, "%", "-", check)  


# important info to write the for loop , iner fro loop and extract items
'''Understand how your program works  
Step 1 – Outer loop  
for environment, instances in ec2_data.items():
Extracts Production and Development.

Step 2 – Inner loop  
for instance_name, details in instances.items():
Extracts each EC2 instance and its details

Step 3 – Extract dictionary values  
status = details["status"]
cpu = details["cpu"]
Gets the instance status and CPU utilization.

Step 4 – Call the function  
check = check_ec2_health(
    environment, instance_name, status, cpu
)
Passes the four arguments to your function.

Step 5 – Return and print  
The function evaluates the conditions and returns the health status for each instance.''''
#----------------------------------














