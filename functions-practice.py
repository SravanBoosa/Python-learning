#Question 1 — Write a function to check server status

'''def check_server_status(status):
    if(status == "running"):
        return "Server is healthy"
    else:
         return "Server is not running"
result = check_server_status("running")
print(result)
#result2 = check_server_status("stopped")
#print(result2)'''

#1.: Create a Python function to check server status
'''def check_cpu_status(cpu): #A function parameter must be a variable name, not a fixed value.
    if(cpu > 80):
         return "WARNING: High CPU utilization"
    else:
         return "OK: CPU utilization is normal"     

result = check_cpu_status(85)
print(result)''' 

#2. : Linux server disk space monitoring
def check_disk_usage(usage):
    if(usage >= 90):
        return "CRITICAL: Disk space almost full"
    elif(usage >= 75):
        return "WARNING: Disk usage is high"
    else:
         return "OK: Disk usage is normal"
result = check_disk_usage(60) # usage' is to be defined in arguements ex (54)
print(result)
        
#3.Functions + for loops + lists
