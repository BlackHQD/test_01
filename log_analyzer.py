import reader, analyzer, reporter, csv
from colorama import Fore, init
import tabulate

from datetime import datetime
def csv_split(path):
    csv_new_log = []
    csv_log_list = reader.read_csv_log(path)
    for row in csv_log_list:
        csv_log_list_date = datetime.strptime(row["timestamp"], "%Y-%m-%d %H:%M:%S")#练习datetime
        csv_log_list_day = datetime.strftime(csv_log_list_date, "%Y-%m-%d")
        csv_log_list_time = datetime.strftime(csv_log_list_date, "%H:%M:%S")
        csv_new_log.append({
            "date": csv_log_list_day,
            "time": csv_log_list_time,
            "level": row["level"],
            "ip": row["ip"],
            "msg": row["event"]
        })
    return csv_new_log

def main():
    init()
    print(reader.load_config("示例数据/config.json"))

    log_list = reader.read_log_dir("示例数据/logs")
    print(log_list)

    print(analyzer.count_by_level(log_list))

    all_log_list = log_list + csv_split("示例数据/events.csv")
    with open("temp.csv", "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "time", "level", "ip", "msg"])
        writer.writeheader()
        for row in all_log_list:
            writer.writerow(row)

    level_all_list = analyzer.count_by_level(all_log_list)
    ip_all_list = analyzer.count_by_ip(all_log_list)
    print(level_all_list)

    values = 0
    for value in level_all_list.values():
        values += value
    level_max = max(level_all_list.items(), key=lambda x:x[1])
    ip_max = max(ip_all_list.items(), key=lambda  x:x[1])
    error_by_da_count = analyzer.count_error_by_day(all_log_list)


    print(f"总日志数:{values}；\n最多级别:{level_max[0]}有{level_max[1]}个；\n最多IP:{ip_max[0]}有{ip_max[1]}个；")
    print("每天出错数")
    for key, value in error_by_da_count.items():
        print(f"{key}: ERROR {value['ERROR']} 个")

    reporter.write_level_report(all_log_list, "write_level_report.csv")
    reporter.write_daily_report(all_log_list, "write_daily_report.csv")
    reporter.write_ip_report(all_log_list, "write_ip_report.csv")

    for level, num in level_all_list.items():
        if level == "ERROR":
            print(f"{Fore.RED}{level}: {num}")
        elif level == "WARN":
            print(f"{Fore.YELLOW}{level}: {num}")
        elif level == "INFO":
            print(f"{Fore.GREEN}{level}: {num}")
        else:
            print(f"{Fore.RESET}{level}: {num}")

    head = ["总日志数", "最多ip", "最多级别"]
    data = [[values, ip_max[0], level_max[0]]]
    print(tabulate.tabulate(data, headers=head, tablefmt="grid"))#这个grid 如果记不住的话 怎么通过python查呢

if __name__ == "__main__": main()