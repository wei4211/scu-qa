"""Export every logged question and answer (feedback/questions.jsonl) to a CSV that Excel opens directly.

The 回答品質 and 備註 columns are left empty for the team to grade each answer
(good / acceptable / poor) when writing up the user test.
"""

import csv
import json

from app import QUESTION_LOG

OUTPUT = QUESTION_LOG.with_name("questions.csv")


def main():
    if not QUESTION_LOG.exists():
        print("還沒有任何提問紀錄。")
        return
    records = [json.loads(line) for line in QUESTION_LOG.read_text(encoding="utf-8").splitlines() if line.strip()]
    # utf-8-sig adds the byte-order mark Excel needs to show Chinese correctly.
    with OUTPUT.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(["時間", "語言", "問題", "回答", "資料來源", "回答品質", "備註"])
        for item in records:
            writer.writerow([
                item["time"][:16].replace("T", " "), "中文" if item["lang"] == "zh" else "英文",
                item["question"], item["answer"], "、".join(item["sources"]), "", "",
            ])
    print(f"共 {len(records)} 則提問，已匯出到 {OUTPUT}")


if __name__ == "__main__":
    main()
