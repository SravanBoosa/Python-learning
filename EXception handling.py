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

    
    
    
