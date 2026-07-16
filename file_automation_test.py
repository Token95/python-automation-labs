from pathlib import Path

lab_folder = Path("automation_output")
lab_folder.mkdir(exist_ok=True)

report_file = lab_folder / "setup_report.txt"
lab_folder.mkdir(exist_ok=True)

report_file.write_text(
    "Python automation enviorment setup completed successfully.\n"
    "Virtural environment created.\n"
    "Packages installed: requests, psutil.\n"
    )
    
print(f"Created folder: {lab_folder}")
print(f"Created report file: {report_file}")
print("File automation test completed.")

