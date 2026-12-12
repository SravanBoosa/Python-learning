'''services = {
    "SSH": "running",
    "Apache": "stopped",
    "Docker": "running",
    "Jenkins": "stopped",
    "Nginx": "running"
}

for service_name, service_status in services.items():
    if(service_status == "running"):
        print(service_name, " - SERVICE RUNNING")
    else:
        print(service_name," - SERVICE STOPPED")


#in dictionary for key, value in dictionary.items():
#service _name holds SSH
#service_status hold running status'''

ec2_instances = [
    {"id": "i-101", "name": "Web-Server", "state": "running"},
    {"id": "i-102", "name": "DB-Server", "state": "stopped"},
    {"id": "i-103", "name": "App-Server", "state": "running"},
    {"id": "i-104", "name": "Test-Server", "state": "stopped"},
    {"id": "i-105", "name": "Monitor-Server", "state": "running"}
]

print(ec2_instances)
