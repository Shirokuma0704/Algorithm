"""백준 9012 검산용 케이스예요. 이 파일을 실행하면 9012_parentheses.py (뒤에 c 를 붙이면 9012_parentheses.c) 를 케이스마다 따로 돌려서 비교해요.

백준에 내는 건 풀이 파일 하나뿐이에요. 이 파일은 내지 않아요 (˶ᵔ ᵕ ᵔ˶)

실행:
    C:/Users/Beak/Desktop/Jungle/Algorithm/.venv/Scripts/python.exe boj/9012_parentheses_cases.py
    C:/Users/Beak/Desktop/Jungle/Algorithm/.venv/Scripts/python.exe boj/9012_parentheses_cases.py c
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "common"))
import judge  # noqa: E402


# 한 케이스 = 한 줄이고, 칸은 세 개예요.
#
#   ("형식 예시", "() YES, )( NO", "NN줄")
#                 ~~~~~~~~~~~~~~~   ~~~~
#                 문자열 기대출력,     노리는 줄
#                 (쉼표로 구분)
#
# 위 예시는 입력 "2 / () / )(" 를 넣고 출력 "YES / NO" 를 기대한다는 뜻이에요. 첫 줄 T 는 검산기가 세서 넣어요.
# 노리는 줄: 내 코드에서 비교 하나(>, <=, ==, != 같은 것)를 골라서, 딱 그 경계에 걸리는 입력을 쓰고 그 줄 번호를 적어요.
# 검산기는 이 칸을 검사하지 않고 결과 옆에 그대로 찍어 주기만 해요.
#
# 형식 예시는 제가 만든 거예요. 문제 페이지의 예제 두 개는 이 형식으로 직접 옮겨 적어 주세요.
# 나머지 칸은 반례 3개 룰이에요 (ง •̀_•́)ง 기대 출력도 손으로 먼저 정해서 적고 돌려 주세요. 빈 칸은 건너뛰어요.
CASES = [
    ("형식 예시", "() YES, )( NO", "예시"),
    ("예제1", "(() NO", "예제"),
    ("예제2", "(())) NO", "예제"),
    ("케이스3", "()()(() NO", ""),
    ("케이스4", "((((((((((())))))))))) YES", ""),
("케이스5", "(" * 25 + ")" * 25 + " YES", "NN줄"),]


def to_io(script: str):
    """"() YES, )( NO" 를 ("2\\n()\\n)(\\n", "YES\\nNO\\n") 로 바꿔요. 못 읽으면 이유 문자열."""
    lines, outputs = [], []
    for i, part in enumerate(script.split(","), 1):
        words = part.split()
        if len(words) != 2:
            return f"{i}번째 {part.strip()!r}: '문자열 기대출력' 두 낱말이어야 해요"
        s, answer = words
        if set(s) - set("()"):
            return f"{i}번째 문자열 {s!r}: '(' 와 ')' 만 쓸 수 있어요"
        if not 2 <= len(s) <= 50:
            return f"{i}번째 문자열 길이 {len(s)}: 2 ~ 50 이어야 해요"
        if answer not in ("YES", "NO"):
            return f"{i}번째 기대출력 {answer!r}: YES 나 NO 여야 해요"
        lines.append(s)
        outputs.append(answer)
    stdin_text = "\n".join([str(len(lines))] + lines) + "\n"
    expected = "\n".join(outputs) + "\n"
    return stdin_text, expected


if __name__ == "__main__":
    judge.run(HERE / "9012_parentheses.py", CASES, to_io)
