import csv, reader, analyzer


def write_level_report(records, out_path):
    level_report = sorted(analyzer.count_by_level(records).items(), key=lambda x:x[1], reverse=True)
    with open(out_path, "w", encoding="utf-8-sig", newline="") as f_out:
        writer = csv.writer(f_out)
        writer.writerow(["level", "count"])
        for level, count in level_report:
            writer.writerow([level, count])

def write_daily_report(records, out_path):
    day_report = sorted(analyzer.count_by_day(records).items())
    with open(out_path, "w", encoding="utf-8-sig", newline="") as f_out:
        writer = csv.writer(f_out)
        writer.writerow(["date", "count"])
        for day, count in day_report:
            writer.writerow([day, count])

def write_ip_report(records, out_path):
    ip_report = sorted(analyzer.count_by_ip(records).items(), key=lambda x: x[1], reverse=True)
    with open(out_path, "w", encoding="utf-8-sig", newline="") as f_out:
        writer = csv.writer(f_out)
        writer.writerow(["ip", "count"])
        for ip, count in ip_report:
            writer.writerow([ip, count])

if __name__ == "__main__":
    write_level_report(reader.read_log_file("示例数据/app.log"), "write_level_report.csv")
    write_daily_report(reader.read_log_file("示例数据/app.log"), "write_daily_report.csv")
    write_ip_report(reader.read_log_file("示例数据/app.log"), "write_ip_report.csv")