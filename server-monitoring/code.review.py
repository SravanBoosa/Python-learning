def check_cpu(cpu_usage):
    if cpu_usage > 80:
        print("WARNING")
    else:
        print("NORMAL")

status = check_cpu(85)
print(status)