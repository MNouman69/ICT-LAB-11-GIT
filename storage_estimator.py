student_name = input("Enter your name: ")
# input() returns text, so convert to int/float for calculations
file_count = int(input("Enter number of files: ")) 
average_size_mb = float(input("Enter average file size in MB: "))   
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
number_of_backup_copies = int(input("Enter number of backup copies: "))
total_mb = file_count * average_size_mb   
total_gb = total_mb / 1024      # 1 GB = 1024 MB
total_megabits = total_mb * 8   # 1 byte = 8 bits, speed is in megabits
transfer_seconds = total_megabits / upload_speed_mbps 
transfer_minutes = transfer_seconds / 60  

transfer_hours = transfer_minutes / 60    # For Lab-11

total_with_backups_mb = total_mb * (1 + number_of_backup_copies)
total_with_backups_gb = total_with_backups_mb / 1024

print("=== Storage Estimator Results ===")   # For Lab-11

print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)

print("Ideal transfer time (hours):", transfer_hours)     # For Lab-11

print(f"Total storage with backups (MB): {total_with_backups_mb}")
print(f"Total storage with backups (GB): {total_with_backups_gb}")
