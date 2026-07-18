from collections import defaultdict, Counter
from datetime import datetime
import reader

def count_by_level(records):
    count = defaultdict(int)
    for r in records:
        level = r["level"]
        count[level] += 1
    return dict(count)

def count_by_level_bak(records):
    levels = [r["level"] for r in records]
    return dict(Counter(levels))

def count_by_day(records):
    date_count = defaultdict(int)
    for row in records:
        date_count[row["date"]] += 1
    return dict(date_count)

def count_by_ip(records):
    ip_count = [r["ip"] for r in records]
    return dict(Counter(ip_count))


def top_level(records):
    m_level = max(count_by_level(records).items(), key=lambda x:x[1])
    return m_level

def top_ip(records):
    m_ip = max(count_by_ip(records).items(), key=lambda x:x[1])
    return m_ip

def count_error_by_day(records):
    error_day = defaultdict(lambda : {"ERROR": 0})
    for row in records:
        if row["level"] == "ERROR":
            error_day[row["date"]]["ERROR"] += 1
    return dict(error_day)


if __name__ == "__main__":
    print(count_by_level(reader.read_log_file("示例数据/app.log")))
    print(count_by_level_bak(reader.read_log_file("示例数据/app.log")))
    print(count_by_day(reader.read_log_file("示例数据/app.log")))
    print(count_by_ip(reader.read_log_file("示例数据/app.log")))
    print(top_level(reader.read_log_file("示例数据/app.log")))
    print(top_ip(reader.read_log_file("示例数据/app.log")))
    print(count_error_by_day(reader.read_log_file("示例数据/app.log")))