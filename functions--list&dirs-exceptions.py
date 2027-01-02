#1.CPU monitoring
# def check_cpu(cpu_usage):
#     if (cpu_usage > 80):
#         return"HIGH"
#     else:
#         return "NORMAL"
    
# check_status = check_cpu(90)
# print(check_status)         
    
#   Calls the function with 90.
# - Function returns "HIGH".
# - Stores "HIGH" in check_status. 

#2.Memory monitoring
# def check_memory(memory_usage):
#     if (memory_usage > 75):
#         return "WARNING"
#     else:
#         return "HEALTHY"
# memory_status = check_memory(65)
# print(memory_status)
# 
# 3.Production-style disk monitoring
# def check_disk(disk_usage):     
#     if (disk_usage>90):
#         return "CRITICAL"
#     elif (disk_usage>80):
#         return "WARNING"
#     else:
#         return "NORMAL"
# disk_status = check_disk(85)
# print(disk_status)   
      
#4. 
# def monitor_cpu():
#     cpu_usage = 90
#     if (cpu_usage > 80):
#         return "HIGH"
#     else:
#         return "NORMAL"
# cpu_status = monitor_cpu()
# print(cpu_status)    

#5.Memory monitoring
# def monitor_memory():
#     memory_usage=85
#     if(memory_usage>80):
#         memory_status = "WARNING"
#     else:
#         memory_status = "HEALTHY"
#     return memory_status #This statement sends the value of memory_status back to the place where the function was called.
# result = monitor_memory()
# print(result)
     
#6.
# def check_cpu(cpu_usage):
#    try:
#        cpu_val = int(cpu_usage)
#        if cpu_val > 80 :
#           return "HIGH"
#        else:
#            return "NORMAL"
#    except ValueError :
#        return "Invalid Input"
# status = check_cpu(90)    
# print(status)

# #7. Practice 2 – Memory monitoring
# def check_memory(memory_usage):
#     try:
#         mem_val = int(memory_usage)
#         if mem_val > 80 :
#             return "WARNING"
#         else:
#             return "HEALTHY"
#     except ValueError:
#          return "INVALID INPUT"
# memory_status = check_memory("abc")
# print(memory_status)

         
        








    






        


    
