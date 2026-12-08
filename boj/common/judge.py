"""백준 풀이 검산기 — 모든 boj 문제가 같이 써요.

풀이 파일을 백준처럼 따로 실행해요. 입력은 표준 입력으로 넣고, 표준 출력을 받아서 기대 출력과 줄 단위로 비교해요.
풀이 파일은 백준에 그대로 낼 수 있는 모양이어야 해요. 이 검산기는 풀이 파일 안을 건드리지 않아요 (｡•ᴗ•｡)
`.py` 는 파이썬으로 바로 돌리고, `.c` 는 WSL(Ubuntu-22.04) 의 gcc (`-std=c11 -Wall -Wextra -fsanitize=address,undefined`) 로 컴파일해서 돌려요.
케이스 파일 실행 뒤에 `c` 를 붙이면 같은 이름의 `.c` 풀이를 돌려요.

비교 규칙은 백준과 비슷하게 잡았어요.
    줄 끝 공백과 맨 끝 빈 줄은 무시해요. 그 밖에는 글자 하나라도 다르면 FAIL 이에요.

케이스 파일(예: 10828_stack_cases.py)이 run() 을 불러요. 이 파일은 직접 실행하지 않아요.
"""
import os
import subprocess
import sys
from pathlib import Path

TIME_LIMIT_SEC = 5   # 무한 루프에 걸렸을 때 멈추려는 용도예요. 백준 시간 제한과는 상관없어요
WSL_DISTRO = "Ubuntu-22.04"


def _lines(text: str) -> list:
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    return lines


def _to_wsl_path(path: Path) -> str:
    resolved = path.resolve()
    drive = resolved.drive.rstrip(":").lower()
    rest = resolved.as_posix().split(":", 1)[1]
    return f"/mnt/{drive}{rest}"


def _prepare_command(solution: Path):
    """실행할 명령 목록과 정리용 임시 WSL 바이너리 경로(없으면 None)를 돌려줘요. 컴파일 실패면 None."""
    if solution.suffix == ".py":
        return [sys.executable, str(solution)], None

    if solution.suffix == ".c":
        wsl_src = _to_wsl_path(solution)
        wsl_bin = f"/tmp/boj_judge_{solution.stem}_{os.getpid()}"
        proc = subprocess.run(
            [
                "wsl", "-d", WSL_DISTRO, "--",
                "gcc", "-std=c11", "-Wall", "-Wextra",
                "-fsanitize=address,undefined",
                "-o", wsl_bin, wsl_src,
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if proc.returncode != 0:
            print(f"BUILD  {solution.name}: 컴파일이 안 됐어요 (종료 코드 {proc.returncode})")
            for line in proc.stderr.strip().splitlines()[:15]:
                print(f"         {line}")
            return None, None
        if proc.stderr.strip():
            print(f"WARN   {solution.name}: 컴파일 경고가 있어요")
            for line in proc.stderr.strip().splitlines()[:10]:
                print(f"         {line}")
            print()
        return ["wsl", "-d", WSL_DISTRO, "--", wsl_bin], wsl_bin

    print(f"아직 지원하지 않는 확장자예요: {solution.name}")
    return None, None


def _run_one(cmd: list, name: str, stdin_text: str, expected: str, aim: str) -> bool:
    tag = f"   (노리는 줄: {aim})" if aim else "   (노리는 줄: 비어 있음)"
    try:
        proc = subprocess.run(
            cmd,
            input=stdin_text,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=TIME_LIMIT_SEC,
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},   # 디버그용 한글 print 가 깨지지 않게
        )
    except subprocess.TimeoutExpired:
        print(f"FAIL   {name}: {TIME_LIMIT_SEC}초 안에 안 끝났어요. 입력을 더 기다리거나 무한 루프일 수 있어요{tag}")
        return False

    if proc.returncode != 0:
        print(f"ERROR  {name}: 풀이가 오류로 끝났어요 (종료 코드 {proc.returncode}){tag}")
        for line in proc.stderr.strip().splitlines()[:12]:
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
    if len(sys.argv) > 1 and sys.argv[1].lstrip("-").lower() == "c":
        solution = solution.with_suffix(".c")

    if not solution.exists():
        print(f"풀이 파일이 아직 없어요: {solution.name}")
        return

    cmd, wsl_bin = _prepare_command(solution)
    if cmd is None:
        return

    print(f"대상: {solution.name}")
    print()

    try:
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
            passed += _run_one(cmd, name, stdin_text, expected, aim)
            print()

        print(f"{passed}/{filled} 통과 (빈 칸 {len(cases) - filled}개 건너뜀)")
    finally:
        if wsl_bin:
            subprocess.run(["wsl", "-d", WSL_DISTRO, "--", "rm", "-f", wsl_bin], capture_output=True)
