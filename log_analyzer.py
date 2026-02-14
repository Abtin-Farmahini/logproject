from log_entry import LogEntry
from list_modifier import lm
from collections import Counter
from timing_decorator import time_of_execution

class LogAnalyzer:
    def __init__(self, fln):
        self.filename = fln
        self.logs = []
        def parse_line(l):
            l = l.strip()
            parts = l.split("|")
            timestamp_ = parts[0].strip()
            level_ = parts[1].strip()
            msg_ = parts[2].strip()
            return timestamp_, level_, msg_


        with open(self.filename, mode="r") as f:
            for line in f:
                timestamp, level, msg = parse_line(line)

                entry= LogEntry(timestamp, level, msg)

                self.logs.append(entry)
    def get_by_level(self, level):
        result = [log for log in self.logs if log.level == level]
        return result
    @time_of_execution
    def count_by_level(self):
        lvs = lm.ListModifier([log.level for log in self.logs])
        return lvs.count_elements()
    @time_of_execution
    def most_common_word(self):
        log_words = []
        for log in self.logs:
            log_words.extend(log.msg.split())
        log_words_c = Counter(log_words)
        return log_words_c.most_common()
    def search(self, keyword:str):
        keyword = keyword.lower()
        for log in self.logs:
            if keyword in log.msg.lower():
                yield log
    def sort_logs(self):
        return sorted(self.logs)








