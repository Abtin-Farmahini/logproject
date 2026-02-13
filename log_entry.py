import re

class LogEntry:
    def __init__(self, ts, lv, msg:str):
        if not re.match(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}", ts):
            raise ValueError("Timestamp must be zero-padded and in YYYY-MM-DD HH:MM:SS format")
        self.timestamp = ts
        self.level = lv
        self.msg = msg
    def __repr__(self) -> str:
        return f"a log entry with {self.timestamp} time stamp, {self.level} level and {self.msg} message."
    def __lt__(self, other):
        return self.timestamp < other.timestamp
