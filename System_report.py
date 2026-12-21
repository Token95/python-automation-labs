# system_monitor.py
# Student: Devon Brown
# Lab: Python Automatied system monitoring 
# Purpose: Gather CPU, memory, and disk useage staticstics on a Windows/ VM Server

import csv
import os
import socket
from datetime import datetime

import psutil

def get_system_metrics():
    """
    Gather CPU, memory, and disk usage statistics.
    """
    computer_name = socket.gethostname()
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cpu_usage = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory()
    memory_usage = memory.percent
    total_memory_gb = round(memory.total / (1024 ** 3), 2)
    available_memory_gb = round(memory.available / (1024 ** 3), 2)

    disk = psutil.disk_usage(os.path.abspath(os.sep))
    disk_usage = disk.percent
    total_disk_gb = round(disk.total / (1024 ** 3), 2)
    free_disk_gb = round(disk.free / (1024 ** 3), 2)

    return {
        "Time": current_time,
        "Student": "Devon Brown",
        "Computer Name": computer_name,
        "CPU Usage %": cpu_usage,
        "Memory Usage %": memory_usage,
        "Total Memory GB": total_memory_gb,
        "Available Memory GB": available_memory_gb,
        "Disk Usage %": disk_usage,
        "Total Disk GB": total_disk_gb,
        "Free Disk GB": free_disk_gb
    }

def write_report(metrics, report_file):
    """
    Write system metrics to a CSV report file.
    """
    with open(report_file, "w", newline="") as file:
        fieldnames = [
            "Time",
            "Student",
            "Computer Name",
            "CPU Usage %",
            "Memory Usage %",
            "Total Memory GB",
            "Available Memory GB",
            "Disk Usage %",
            "Total Disk GB",
            "Free Disk GB"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerow(metrics)

def main():
    """
    Main function that gathers system metrics and creates the report.
    """
    print("Starting Automated System Monitoring Script")
    print("-------------------------------------------")
    print("Student Name: Devon Brown")
    
    report_file = "system_report.csv"

    metrics = get_system_metrics()
    write_report(metrics, report_file)

    print(f"Computer Name: {metrics['Computer Name']}")
    print(f"CPU Usage: {metrics['CPU Usage %']}%")
    print(f"Memory Usage: {metrics['Memory Usage %']}%")
    print(f"Disk Usage: {metrics['Disk Usage %']}%")
    print("-----------------------------------------")
    print(f"System report created successfully: {report_file}")

if __name__ == "__main__":
    main()
