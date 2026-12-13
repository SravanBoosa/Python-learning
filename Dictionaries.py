# Dictionaries store data values in key:value pairs
#They are unordered,mutable(changeble) and don't allow duplicate keys
#after evey line ends comma, is mandotory (Not for last line which ends before closing bracket)
'''dict = {
    "Key" : "value",
    "name" : "sravan",
    "learning" : "coding",
    "age" : "32",
    "percentage" : "76.7",
    "subjects" : ["python", "AWS"], # lists
    "topics" : ("lists","loops") # tuples
}
print(dict)'''

'''info = {
 "name" : "sravan",
 "position" : ("Devops","cloud","Aspirant"),
 "skills" : ["aws","Linux","git","python","Docker","Terraform","CI/CD"]
}
print(info)'''
 

#  We can search the values with the key name , ex below
'''print(dict["name"])
print(dict["topics"])'''

# we can change the value as well
'''dict["name"] = "Haryaaksh"
print(dict["name"])'''

# we can add the new key name and value to the existing dictionart
'''dict["surname"] = "Boosa"
print(dict)'''

# we can create an empty dictionary and add values
'''null_dict = {}
print(null_dict)
null_dict["name"] = "Rock"
print(null_dict)'''

#Nested Dictionary

'''student = {
    "Name" : "Haryaaksh",
    "Subjects" : {
        "Maths" : 96,
        "Tel" : 87,
    }
}
print(student)
print(student["Subjects"])
print(student["Subjects"]["Maths"])'''

'''info = {
  "Name" : "Sravan",
  "skills" : {
      "Cloud" : "AWS",
      "DEvops" : ["Git","Docker","Kubernetes","Terraform","Jenkins"],
      "Programming" : "Python",
      "IAC" : "Terraform",

      }
}
print(info)
print(info["skills"])
print(info["skills"]["IAC"])'''





#dictionary methods
#1.keys() - returns a list of all the keys in the dictionary

'''info = {
    "Key" : "value",
    "name" : "sravan",
    "learning" : "coding"
}'''

'''print(info.keys()) # prints only keys details and it won't take nested keys'''

 # we can convert above keys to list or tuples also 
'''print(list(info.keys())) # converts keys to list
print(tuple(info.keys())) # converts keys to tuple 
print(len(info.keys())) # prints the length of keys in the dictionary
print(len(list(info.keys()))) # prints the length of keys in the dictionary after converting to list '''

# 2.  .values() - returns a list of all the values in the dictionary
'''print(info.values()) # prints only values details and it won't take nested values
print(list(info.values())) # converts values to list '''

#3. items() - returns a list of all the key-value pairs as tuples

'''print(info.items()) # prints only key-value pairs as tuples and it won't take nested values
print(list(info.items()))'''

'''pairs = list(info.items())
print(pairs[0]) # prints the first key-value pair as tuple '''  

# 4. get() - returns the key according to the value 

'''print(info.get("name")) # prints the key according to the value
print(info.get("learning")) '''

#5.update() - updates the dictionary with the key-value pairs from another dictionary or from an iterable of key-value pairs
'''info.update({"pl" : "python"})  
info.update({"topic" : "lists", "topic2" : "loops" }) # add multiple key-values also
print(info) # adds the new key-value pair to the existing dictionary  '''


info = {
    "Key" : "value",
    "name" : "sravan",
    "learning" : "coding"
}    
info.update({"job" : "devops"})
print(info)

#print(info.get("learning"))



#print(tuple(info.items()))
#print(type(tuple(info)))


#Iterate through the dictionary using items().
#Print running instances.
#Print stopped instances.
#Count running and stopped instances separately.
#Display the final counts.


#Iterate through the dictionary using items().
#Print running instances.
#Print stopped instances.
#Count running and stopped instances separately.
#Display the final counts.

'''aws_instances = {
    "Web01": "Running",
    "Web02": "Stopped",
    "DB01": "Running",
    "App01": "Stopped",
    "DB02": "Running"
}'''

'''count=0
for item in aws_instances:
   print(item["Running"])
   print(item["stopped"])
   count += item
print("Total count", count)'''
   

info = {
     "name" : "sravan",
     "learn" : "coding",
     "topics" : "python"
}
#info["name"] = "Haryaaksh" #replace
#info["surname"] = "Boosa" # add new line
#print(info)
#print(info.keys()) # printis only keys
#print(info.values()) # prints only values
'''info.update({"job" : "cloud"})
print(info)'''


#----------
# dictionaries with for/if/elif
#-----------

'''1. Your tasks:
1. Use a for loop to iterate through the dictionary.
2. Print only the server names (keys).
3. Do not print the server status (values).'''



servers = {
    "Web-Server": "running",
    "DB-Server": "stopped",
    "App-Server": "running",
    "Jenkins-Server": "failed",
    "Nginx-Server": "running"
}


'''for server_name in servers.keys():
    print(server_name)'''

# to print only server names user 1 variable

'''#Small concept to remember
- for key in servers: → iterates through keys. ex

for server_name in servers.keys():
    print(server_name)
- for value in servers.values(): → iterates through values.
for server_status in servers.values():
    print(server_status)
    
- for key, value in servers.items(): → iterates through both.
for server_name,server_status in servers.items():
    print(server_name, ":", server_status)'''

#using a single loop variable and without .items()
    

'''
#2.services = {
    "SSH": "running",
    "Apache": "stopped",
    "Docker": "running",
    "Jenkins": "failed",
    "Nginx": "running"
}

#1. Use a for loop.
#2. Iterate through dictionary values only.
#3. Print only the service statuses.
#4. Do not print service names.

for server_status in services.values():
    print(server_status)'''


#3.

'''services = {
    "SSH": "running",
    "Apache": "stopped",
    "Docker": "running",
    "Jenkins": "stopped",
    "Nginx": "running"
}

#Your tasks:
#1. Use a for loop with two variables.
#2. Use .items().
#3. Apply an if/else condition:
#   - If service status is "running" → print SERVICE RUNNING
#   - Otherwise → print SERVICE STOPPED
#4. Print the service name and corresponding status.

for service_name,service_status in services.items():
    #print(service_name,"-",service_status)
    if(service_status == "running"):
        print(service_name,"-","SERVICE RUNNING")
    else:
        print(service_name,"-","SERVICE STOPPED")   
        
#Important concept: You are now using the same tuple unpacking concept from list practice, 
#but this time with dictionary key-value pairs.  '''

#4.
'''ec2_instances = {
    "Web-01": "running",
    "DB-01": "stopped",
    "App-01": "terminated",
    "Jenkins-01": "running",
    "Nginx-01": "stopped"
}

#1. Use a for loop with two variables.
#2. Use .items().
#3. Apply if/elif/else:
#   - "running" → INSTANCE RUNNING
#   - "stopped" → INSTANCE STOPPED
#   - Any other status → INSTANCE TERMINATED
#4. Print instance name and status message.

for instance_name,instance_status in ec2_instances.items():
    #print(instance_name,"-",instance_status)
    if(instance_status == "running"):
        print(instance_name, "-", "INSTANCE RUNNING")
    elif(instance_status == "stopped"):
        print(instance_name, "-", "INSTANCE STOPPED")
    else:
        print(instance_name, "-", "INSTANCE TERMINATED")'''

#5.

'''server_disk = {
    "Web-01": 45,
    "DB-01": 95,
    "App-01": 78,
    "Jenkins-01": 65,
    "Nginx-01": 88
}

#Disk usage	        Status
#90% or above	    CRITICAL
#70% to below 90%	WARNING
#Below 70%	        NORMAL

#4. Print the server_name, disk_usage and corresponding status.

for server_name , disk_usage in server_disk.items():
    if(disk_usage >=90): 
        print(server_name,"_", disk_usage,"%", "CRITICAL")
    elif(disk_usage>=70 and disk_usage<90):
        print(server_name,"_", disk_usage,"%", "WARNING")
    else:
        print(server_name,"_", disk_usage,"%", "NORMAL")'''

#6.



    













