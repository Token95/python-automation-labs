import psutil

cpu_usage = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory()
disk = psutil.disk_usage("C:\\")

print("System Resources Report")
print("-------------------------")
print(f"CPU Usage: {cpu_usage}%")
print(f"Memory Usage: {memory.percent}%")
print(f"Total Memory: {round(memory.total / (1024 ** 3), 2)} GB")
print(f"Disk Usage on C Drive: {disk.percent}%")


