# Name: YOUR NAME | Roll No: YOUR ROLL NUMBER | Unit: 4 | Question: 4.2
import csv
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from html import escape
from statistics import mean

FOLDER = Path(__file__).parent
CSV_FILE = FOLDER / "students.csv"

SAMPLE = [
    ["ID", "Name", "Branch", "Score", "Status"],
    ["1", "Aarav", "CSE", "88", "Pass"], ["2", "Diya", "ECE", "76", "Pass"],
    ["3", "Kabir", "CSE", "91", "Pass"], ["4", "Meera", "ME", "59", "Fail"],
    ["5", "Rohan", "ECE", "82", "Pass"], ["6", "Isha", "CSE", "67", "Pass"],
    ["7", "Vivaan", "ME", "73", "Pass"], ["8", "Anaya", "ECE", "95", "Pass"],
    ["9", "Arjun", "CSE", "48", "Fail"], ["10", "Sara", "ME", "86", "Pass"],
]

def main():
    with CSV_FILE.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(SAMPLE)
    with CSV_FILE.open(newline="", encoding="utf-8") as f:
        records = list(csv.DictReader(f))
    for row in records:
        row["Score"] = int(row["Score"])
    threshold = 70
    qualified = [r for r in records if r["Score"] >= threshold]
    scores = [r["Score"] for r in records]
    grouped = {}
    for row in records:
        grouped.setdefault(row["Branch"], []).append(row["Score"])
    summary = {
        "total_records": len(records),
        "mean_score": round(mean(scores), 2),
        "minimum_score": min(scores),
        "maximum_score": max(scores),
        "count_per_branch": {branch: len(values) for branch, values in grouped.items()},
        "threshold": threshold,
        "qualified_count": len(qualified),
    }
    (FOLDER / "students.json").write_text(
        json.dumps({"summary": summary, "qualified_students": qualified}, indent=4),
        encoding="utf-8"
    )
    root = ET.Element("Students")
    for row in qualified:
        student = ET.SubElement(root, "Student")
        for key, value in row.items():
            ET.SubElement(student, key).text = str(value)
    ET.indent(root, space="  ")
    ET.ElementTree(root).write(FOLDER / "students.xml", encoding="utf-8", xml_declaration=True)

    rows_html = "\n".join(
        "<tr>" + "".join(f"<td>{escape(str(v))}</td>" for v in row.values()) + "</tr>"
        for row in qualified
    )
    html = """<!doctype html><html><head><meta charset="utf-8"><title>Student ETL Report</title>
    <style>body{font-family:Arial;margin:30px;background:#f4f7fb}table{border-collapse:collapse;background:white}
    th,td{border:1px solid #bbb;padding:9px 14px}th{background:#234;color:white}</style></head>
    <body><h1>Qualified Student Report</h1><p>Score threshold: 70</p>
    <table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>""" + rows_html + "</table></body></html>"
    (FOLDER / "students.html").write_text(html, encoding="utf-8")
    print("Summary:", json.dumps(summary, indent=2))
    print("Created students.csv, students.json, students.xml and students.html")

if __name__ == "__main__":
    main()
