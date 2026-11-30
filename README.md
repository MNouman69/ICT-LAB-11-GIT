# Storage Estimator - Feature Version

## Purpose
This Python program estimates how much storage a set of files needs and how long
they take to upload. It calculates total size in MB and GB, ideal transfer time,
and total storage when backup copies are included.

## How to Run
1. Make sure Python is installed.
2. Open a terminal in the project folder.
3. Run:

```
python storage_estimator.py
```

4. Enter the values when asked: your name, number of files, average file size (MB),
upload speed (Mbps), and number of backup copies.

## Example Input
```
Enter your name: Nouman
Enter number of files: 100
Enter average file size in MB: 5
Enter upload speed in Mbps: 50
Enter number of backup copies: 2
```

## Example Output
```
=== Storage Estimator Results ===
Student: Nouman
Total storage (MB): 500.0
Approx. total storage (GB): 0.48828125
Ideal transfer time (seconds): 80.0
Ideal transfer time (minutes): 1.3333333333333333
Total storage with backups (MB): 1500.0
Total storage with backups (GB): 1.46484375
```

## Author
Name: Nouman
Course: CS-117 Introduction to ICT, Lab 11
Group: (add group info here if your instructor asked for it)