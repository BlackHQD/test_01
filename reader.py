import csv, os, re, json

def parse_log_line(line):
    line = line.strip()
    p = r"(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}:\d{2}) (INFO|WARN|ERROR|DEBUG) (\d{1,3}.\d{1,3}.\d{1,3}.\d{1,3}) (.*)"
    m = re.search(p, line)
    if m:
        return {
            "date": m.group(1),
            "time": m.group(2),
            "level": m.group(3),
            "ip": m.group(4),
            "msg": m.group(5)
        }
    else:
        return None

def read_log_file(path):
    lines = []
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                rec = parse_log_line(line)  # 只解析一次
                if rec is not None: #要进行判空，否则lines中会存在None
                    lines.append(rec)
            return lines
    except FileNotFoundError:
        return lines


def read_log_dir(dir_path):
    all_records = []
    try:
        for name in os.listdir(dir_path):
            if name.endswith(".log"):
                path = os.path.join(dir_path, name)
                all_records += read_log_file(path)
        return all_records
    except FileNotFoundError as e:
        print(f"{dir_path}不存在：{e}")
        return all_records

def read_csv_log(path):
    event_list = []
    try:
        with open(path, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                event_list.append(row)
        return event_list
    except FileNotFoundError as e:
        print(f"{path}不存在：{e}")
        return event_list

def load_config(path):
    DEFAULT_CONFIG = {
        "levels_to_analyze": ["INFO", "WARN", "ERROR", "DEBUG"],
        "ignore_ips": [],
        "report_dir": "reports",
        "top_n": 5,
    }
    try:
        with open(path,encoding="utf-8") as f:
            reader = json.load(f)
        return reader
    except FileNotFoundError:
        return DEFAULT_CONFIG


if __name__ == "__main__":
    print(parse_log_line("2026-07-11 14:23:15 INFO 192.168.1.10 用户登录成功"))
    print("========================================================")
    print(read_log_file("示例数据/test.log"))
    print("========================================================")
    print(read_log_dir("示例数据/logs"))
    print("========================================================")
    print(read_csv_log("示例数据/events.csv"))
    print("========================================================")
    print(load_config("示例数据/config.json"))


