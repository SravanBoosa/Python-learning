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

































