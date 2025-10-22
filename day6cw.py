attendance = [18, 20, 19, 15, 21]


print("Daily Attendance Status:")
full_days_count = 0
for day_attendance in attendance:
    if day_attendance >= 20:
        print("Full")
        full_days_count += 1
    else:
        print("Not Full")
print("\n")

print(f"Number of days the class was full: {full_days_count}")
print("\n")

total_attendance = sum(attendance)
print(f"Total attendance for all 5 days: {total_attendance}")