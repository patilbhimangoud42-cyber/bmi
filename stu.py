import sys

if len(sys.argv) != 3:
    print("Usage: python attendance_tracker.py <classes_held> <classes_attended>")
    sys.exit(1)

try:
    classes_held = int(sys.argv[1])
    classes_attended = int(sys.argv[2])
except ValueError:
    print("Error: Please enter valid integers for classes held and classes attended.")
    sys.exit(1)

if classes_held <= 0:
    print("Error: Number of classes held must be greater than 0.")
    sys.exit(1)

if classes_attended < 0:
    print("Error: Classes attended cannot be negative.")
    sys.exit(1)

if classes_attended > classes_held:
    print("Error: Classes attended cannot be more than classes held.")
    sys.exit(1)

attendance_percentage = (classes_attended / classes_held) * 100

print("Classes Held:", classes_held)
print("Classes Attended:", classes_attended)
print("Attendance Percentage:", round(attendance_percentage, 2), "%")