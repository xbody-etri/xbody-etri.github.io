#!/usr/bin/env python3
"""data_master/ 의 CSV 를 검사하고 _data/deliverables.json 을 만든다.

사용법:
    python3 scripts/build_site_data.py           # 검사한 뒤 JSON 을 쓴다
    python3 scripts/build_site_data.py --check   # 검사만 하고, JSON 이 CSV 와 다르면 실패한다

CSV 원본을 이 저장소 밖에 둘 때는 환경변수 XBODY_DATA_MASTER 에 폴더 경로를 준다.
표준 라이브러리만 쓴다.
"""
import csv
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MASTER = Path(os.environ.get("XBODY_DATA_MASTER", ROOT / "data_master"))
OUT = ROOT / "_data" / "deliverables.json"

# 유형별 필수 열과 kind 허용 값 (None 이면 kind 를 검사하지 않는다)
SPEC = {
    "papers": {
        "required": ["id", "year", "title", "authors", "venue", "kind"],
        "kinds": ["SCI(E) 저널", "비SCI(E) 저널", "국제학술대회", "국내학술대회", "프리프린트"],
    },
    "patents": {"required": ["id", "year", "title", "kind"], "kinds": ["출원", "등록"]},
    "software": {"required": ["id", "year", "title"], "kinds": None},
    "datasets": {"required": ["id", "year", "title"], "kinds": None},
}


def read_rows(path):
    """'#' 으로 시작하는 줄과 빈 줄을 뺀 뒤 CSV 로 읽는다."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        lines = [ln for ln in f if ln.strip() and not ln.lstrip().startswith("#")]
    return [{k: (v or "").strip() for k, v in row.items()} for row in csv.DictReader(lines)]


def build():
    errors, result, seen = [], {}, {}
    for name, spec in SPEC.items():
        path = MASTER / f"{name}.csv"
        if not path.exists():
            errors.append(f"{path}: 파일이 없다")
            continue
        rows = read_rows(path)
        missing = [c for c in spec["required"] if rows and c not in rows[0]]
        if missing:
            errors.append(f"{path.name}: 열 이름 줄에 {missing} 이 없다")
            continue
        for n, row in enumerate(rows, start=1):
            where = f"{name}.csv {n}번째 항목({row.get('id') or 'id 없음'})"
            for col in spec["required"]:
                if not row.get(col):
                    errors.append(f"{where}: 필수 열 {col} 이 비어 있다")
            if row.get("year") and not re.fullmatch(r"20\d\d", row["year"]):
                errors.append(f"{where}: year 는 네 자리 연도여야 한다")
            if row.get("date") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", row["date"]):
                errors.append(f"{where}: date 는 YYYY-MM-DD 형식이어야 한다")
            if row.get("url") and not row["url"].startswith(("https://", "http://")):
                errors.append(f"{where}: url 은 http(s):// 로 시작해야 한다")
            if spec["kinds"] and row.get("kind") and row["kind"] not in spec["kinds"]:
                errors.append(f"{where}: kind 는 {spec['kinds']} 가운데 하나여야 한다")
            if row.get("id"):
                if row["id"] in seen:
                    errors.append(f"{where}: id 가 {seen[row['id']]} 와 겹친다")
                seen[row["id"]] = where
        years = sorted({r["year"] for r in rows}, reverse=True)
        result[name] = {
            "total": len(rows),
            "years": [
                {
                    "year": y,
                    "items": sorted(
                        ({k: v for k, v in r.items() if v} for r in rows if r["year"] == y),
                        key=lambda r: (r.get("date", ""), r.get("id", "")),
                        reverse=True,
                    ),
                }
                for y in years
            ],
        }
    return result, errors


def main():
    result, errors = build()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print(f"{OUT} 이 CSV 와 다르다. build_site_data.py 를 다시 실행한다.", file=sys.stderr)
            return 1
        print("검사 통과")
        return 0
    OUT.write_text(text, encoding="utf-8")
    print("  ".join(f"{k} {v['total']}건" for k, v in result.items()))
    print(f"-> {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
