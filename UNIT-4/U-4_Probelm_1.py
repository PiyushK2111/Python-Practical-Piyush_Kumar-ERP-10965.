# Piyush_Kumar_10965_Unit:4_4.1

from datetime import datetime
from collections import Counter
# 1. Generate sample server log file
logs = [
    "2026-12-18 09:00:01 INFO Server started successfully",
    "2026-12-18 09:01:02 INFO User logged in",
    "2026-12-18 09:02:03 WARNING High memory usage",
    "2026-12-18 09:03:04 ERROR Database connection failed",
    "2026-12-18 09:04:05 INFO Request processed",
    "2026-12-18 09:05:06 INFO User logged out",
    "2026-12-18 09:06:07 WARNING Slow response detected",
    "2026-12-18 09:07:08 ERROR File not found",
    "2026-12-18 09:08:09 INFO Server running",
    "2026-12-18 09:09:10 INFO Request processed",
    "2026-12-18 09:10:11 WARNING CPU usage high",
    "2026-12-18 09:11:12 ERROR Login failed",
    "2026-12-18 09:12:13 INFO User logged in",
    "2026-12-18 09:13:14 INFO Request processed",
    "2026-12-18 09:14:15 ERROR Database connection failed",
    "2026-12-18 09:15:16 WARNING Low disk space",
    "2026-12-18 09:16:17 INFO Server running",
    "2026-12-18 09:17:18 INFO Request processed",
    "2026-12-18 09:18:19 ERROR File not found",
    "2026-12-18 09:19:20 INFO Server stopped"
]
with open("server.log", "w") as f:
    for line in logs:
        f.write(line + "\n")
print("Server log created successfully!")

with open("server.log", "r") as f:
    data = f.read()
lines = data.splitlines()
total_lines = len(lines)
total_words = len(data.split())
total_chars = len(data)

# Count severity levels
info = 0
warning = 0
error = 0
words = []
for line in lines:
    if "INFO" in line:
        info += 1
    elif "WARNING" in line:
        warning += 1
    elif "ERROR" in line:
        error += 1
    words.extend(line.split())

# Find top 5 frequent words
word_count = Counter(words)
top_words = word_count.most_common(5)

# 3. Generate report
with open("report.txt", "w") as f:
    f.write("===== SERVER LOG ANALYSIS REPORT =====\n")
    f.write("Total Lines: " + str(total_lines) + "\n")
    f.write("Total Words: " + str(total_words) + "\n")
    f.write("Total Characters: " + str(total_chars) + "\n")
    f.write("\n===== SEVERITY COUNTS =====\n")
    f.write("INFO: " + str(info) + "\n")
    f.write("WARNING: " + str(warning) + "\n")
    f.write("ERROR: " + str(error) + "\n")
    f.write("\n===== TOP 5 FREQUENT WORDS =====\n")
    for word, count in top_words:
        f.write(word + " : " + str(count) + "\n")
print("Report generated successfully!")

# 4. Append execution timestamp to audit file
with open("audit.txt", "a") as f:
    f.write("Program executed at: ")
    f.write(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    f.write("\n")
print("Audit log updated successfully!")

with open("report.txt", "r") as f:
    print("\n", f.read())
