import json
import re

INPUT = r"D:\code_work\python-practice\independent-practice\own08_log.txt"
OUTPUT = r"D:\code_work\python-practice\independent-practice\own08_report.json"


def read_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def unique_phones(text):
    phone = re.findall(r"1[3-9]\d{9}", text)
    return sorted(set(phone))


def unique_emails(text):
    mail = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
    return sorted(set(mail))


def date_counts(text):
    dates = re.findall(r"\d{4}-\d{2}-\d{2}", text)
    counts = {}
    for d in dates:
        counts[d] = counts.get(d, 0) + 1
    return counts


def mask_phones(text):
    return re.sub(r"(1[3-9]\d)\d{4}(\d{4})", r"\1****\2", text)


def save_report(report, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    text = read_text(INPUT)

    phones = unique_phones(text)
    emails = unique_emails(text)
    dates = date_counts(text)

    print("手机号:", phones)
    print("邮箱:", emails)
    print("日期统计:", dates)
    print("脱敏预览:")
    print(mask_phones(text))

    save_report({"phones": phones, "emails": emails, "dates": dates}, OUTPUT)
    print("已生成:", OUTPUT)
