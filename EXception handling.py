'''a=4
b=0
result=(a/b)
print("The final result",result)'''

# use try and except key words

'''a=4
b=0
try:
    result=(a/b)
    print(result)
except ZeroDivisionError as ze:
    print(ze)'''

'''try:
   a=4
   b=0
   print(a/b)
except ZeroDivisionError:
    print("can't division by zero")
    
print("completed")'''


#1 – Basic production scenario
#You are writing a Python script to monitor a server's CPU utilization

'''cpu_usage=85
try:
    result = 100/(100-cpu_usage)
    print(result)
except ZeroDivisionError:
    print("result excepted")
    
print("Monitoring Completed")'''

#2.
'''num1=20
num2=0
try:
    division=(num1/num2)
    print(division)
except ZeroDivisionError:
    print("Division Operation Failed")
print("Calculator Operation Failed")  '''

#3.ValueError
'''cpu_usage = "eighty"
try:
    value=int(cpu_usage)
    print(value)
except ValueError:
    print("Invalid cpu_usage value")
print("Monitoring Completed")'''    


#4. Multiple except blocks - Server memory usage

'''memory_usage="abc"
try:
    memory=int(memory_usage)
    result=100/memory
    print(result)
except ValueError:
    print("Invalid memory usage value")
except ZeroDividionError:
    print("Memory usage cannot be zero")'''
    

#5.monitor disk utilization on an AWS EC2 instance.

# '''disk_usage="85"
# try:
#     disk=int(disk_usage)
# except ValueError:
#     print("Invalid Disk usage")
# else:
#     print("Disk Usage:", disk)
#     print("Disk monitoring successful")'''


#EXceptions with functions practice
#1.
# cpu_usage = "85"
# def check_cpu(cpu_usage):
#     try:
#        cpu = int(cpu_usage)
#        if (cpu > 80):
#         print("WARNING: High CPU usage")
#        else:
#         print("CPU usage is normal")
#     except ValueError:
#          print("Invalid cpu values")
#     return cpu 
# print(check_cpu("85"))

#2.
# memory_used = "abc"
# total_memory = 16
# def check_memory(memory_used,total_memory):
#     try:
#         mem = int(memory_used)
#         tot = int(total_memory)
#         memory_percentage = (mem / tot) * 100
#         memory = memory_percentage
#         if(memory>80):
#             print("WARNING: High memory utilization")
#         else:
#             print("Memory utilization is normal") 
#     except ValueError:
#         print("Invalid Memory Values")
#         return None
#     except ZeroDivisionError:
#         print("Can't Division")
#         return None
    
#     return memory
# print(check_memory("abc",16))   
#return None is used to indicate that the function did not return a valid value due to an exception.

#3.convert EC2 instance uptime (in hours) into days.

# uptime_hours = "72"
# def check_uptime(uptime_hours):
#     try:
#         hours=int(uptime_hours)
#         uptime_days=hours/24
#         uptime=uptime_days
#         if(uptime>=30):
#             print("Instance uptime is high") 
#         else:
#             print("Instance uptime is normal")
#     except ValueError:
#         print("Input is invalid")
#         return None

#     return uptime
# print(check_uptime("72")) 
#Key concept learned
#- Successful execution → return calculated value.
#- Exception occurs → return None.
#- The return outside try/except executes only when no exception interrupts the function.

#4 Lists + For Loop + Exception Handling  
#monitoring CPU utilization across multiple Linux servers.
# cpu_values = ["45", "85", "abc", "65", "92"]
# def monitor_servers(cpu_values):
#     for cpu in cpu_values:
#         try:
#            cpu=int(cpu)
#            if(cpu>80):
#             print("WARNING: High CPU usage",cpu)
#            else:
#             print("CPU usage is normal",cpu)
#         except ValueError:
#             print("invalid cpu value",cpu)
            
# print(monitor_servers(cpu_values)) 
# What you learned
# - try/except inside a for loop.
# - Handling invalid values without stopping the entire loop.
# - Why return placement matters.
# - Functions without an explicit return value return None. 

# #5.Dictionaries + Conditions + Exception Handling  
# receive memory utilization data from multiple servers.

#server_memory = {
#    "web-01": "65",
#    "web-02": "90",
#    "db-01": "abc",
#    "app-01": "75"
#}

# def monitor_memory(server_memory):
#     for server_names, memory_values in server_memory.items():
#         try:
#             memory = int(memory_values)
#             if memory>80:
#                 print("WARNING-",server_names,memory,"%")
#             else:
#                 print("NORMAL-",server_names,memory,"%")
#         except ValueError:
#             print("Invalid Values",server_names)
            
# monitor_memory(server_memory) 

# What you learned
# 1. Dictionary iteration using .items().
# 2. Processing multiple servers using a for loop.
# 3. Handling invalid data with ValueError.
# 4. Identifying which server caused an error.
# 5. Why accessing an unassigned variable inside except can cause UnboundLocalError.
# Production tip: In real monitoring scripts, always include the server name in error logs. It makes troubleshooting much easier.

    



    







    
    
