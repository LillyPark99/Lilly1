"""공부 위키: study/**/*.md → index.html (저장소 첫 화면이 곧 공부 위키)

실행: python3 scripts/build_study.py
- study/ 의 md가 원본이고, 모아보기 페이지는 scripts/study_rebuild.py가 만든다.
- 외부 자원 없음, Python 3.9 호환.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_wiki  # noqa: E402

ROOT = build_wiki.ROOT
STUDY = ROOT / "study"
OUT = ROOT / "index.html"
CATEGORIES = [("chinese", "중국어"), ("japanese", "일본어"), ("english-ec", "영어 EC"), ("english-biz", "영어 비즈니스·업무"), ("english-talk", "화상영어")]


def main() -> None:
    build_wiki.build(STUDY, OUT, CATEGORIES, "공부 위키", hub=None)


if __name__ == "__main__":
    main()
