import time

wait_time = 1
max_entries = 3
attempts = 0

while attempts < max_entries:
    print(f"Attempt {attempts + 1} : Wait Time {wait_time}")
    time.sleep(wait_time)
    wait_time = wait_time * 2
    attempts = attempts + 1