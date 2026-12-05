"""백준 풀이 검산기 — 모든 boj 문제가 같이 써요.

풀이 파일을 백준처럼 따로 실행해요. 입력은 표준 입력으로 넣고, 표준 출력을 받아서 기대 출력과 줄 단위로 비교해요.
풀이 파일은 백준에 그대로 낼 수 있는 모양이어야 해요. 이 검산기는 풀이 파일 안을 건드리지 않아요 (｡•ᴗ•｡)

비교 규칙은 백준과 비슷하게 잡았어요.
    줄 끝 공백과 맨 끝 빈 줄은 무시해요. 그 밖에는 글자 하나라도 다르면 FAIL 이에요.

케이스 파일(예: 10828_stack_cases.py)이 run() 을 불러요. 이 파일은 직접 실행하지 않아요.
"""
import os
import subprocess
import sys
from pathlib import Path

TIME_LIMIT_SEC = 5   # 무한 루프에 걸렸을 때 멈추려는 용도예요. 백준 시간 제한과는 상관없어요


def _lines(text: str) -> list:
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    return lines


def _run_one(solution: Path, name: str, stdin_text: str, expected: str, aim: str) -> bool:
    tag = f"   (노리는 줄: {aim})" if aim else "   (노리는 줄: 비어 있음)"
    try:
        proc = subprocess.run(
            [sys.executable, str(solution)],
            input=stdin_text,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=TIME_LIMIT_SEC,
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},   # 디버그용 한글 print 가 깨지지 않게
        )
    except subprocess.TimeoutExpired:
        print(f"FAIL   {name}: {TIME_LIMIT_SEC}초 안에 안 끝났어요. 입력을 더 기다리거나 무한 루프일 수 있어요{tag}")
        return False

    if proc.returncode != 0:
        print(f"ERROR  {name}: 풀이가 오류로 끝났어요 (종료 코드 {proc.returncode}){tag}")
        for line in proc.stderr.strip().splitlines()[-6:]:
            print(f"         {line}")
        return False

    got, want = _lines(proc.stdout), _lines(expected)
    if got == want:
        print(f"PASS   {name}: 출력 {len(got)}줄 일치{tag}")
        return True

    print(f"FAIL   {name}{tag}")
    for i in range(max(len(got), len(want))):
        g = got[i] if i < len(got) else "(없음)"
        w = want[i] if i < len(want) else "(없음)"
        if g != w:
            print(f"         출력 {i + 1}번째 줄에서 처음 달라요: 기대 {w!r}, 실제 {g!r}")
            break
    print(f"         기대 줄 수 {len(want)}, 실제 줄 수 {len(got)}")
    return False


def run(solution: Path, cases: list, to_io) -> None:
    """cases 는 (이름, 케이스 문자열, 노리는 줄) 목록이에요.
    to_io(케이스 문자열) 은 (표준 입력, 기대 출력) 을 돌려주거나, 못 읽으면 이유 문자열을 돌려줘요."""
    if not solution.exists():
        print(f"풀이 파일이 아직 없어요: {solution.name}")
        return

    passed = filled = 0
    for name, script, aim in cases:
        if not script.strip():
            print(f"-      {name}: 빈 칸이라 건너뛰었어요")
            print()
            continue
        filled += 1
        io = to_io(script)
        if isinstance(io, str):
            print(f"FAIL   {name}: 케이스를 못 읽었어요. {io}")
            print()
            continue
        stdin_text, expected = io
        passed += _run_one(solution, name, stdin_text, expected, aim)
        print()

    print(f"{passed}/{filled} 통과 (빈 칸 {len(cases) - filled}개 건너뜀)")
