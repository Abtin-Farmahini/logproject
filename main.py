from log_entry import LogEntry
from log_analyzer import LogAnalyzer

# 1️⃣ Create analyzer
analyzer = LogAnalyzer("logs.txt")

# 2️⃣ Sort logs by timestamp
print(analyzer.sort_logs())

# 3️⃣ Print all logs to check sorting
print("All logs sorted:")
for log in analyzer.logs:
    print(log.timestamp, log.level, log.msg)

# 4️⃣ Search for a keyword
print("\nSearch for 'Error':")
for log in analyzer.search("Error"):
    print(log.timestamp, log.level, log.msg)

# 5️⃣ Count logs by level
print("\nCount by level:")
counts = analyzer.count_by_level()
for level, count in counts.items():
    print(level, count)

# 6️⃣ Find the most common word in messages
print("\nMost common word in messages:")
word = analyzer.most_common_word()
print(word)
#print(f"{word} -> {freq} times")
# 5️⃣ Get logs by level (e.g., all ERROR logs)
print("\nLogs by level (ERROR):")
error_logs = analyzer.get_by_level("ERROR")  # assuming it returns a list or generator
for log in error_logs:
    print(log.timestamp, log.level, log.msg)
