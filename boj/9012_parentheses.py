"""백준 9012. 괄호  —  파이썬 버전

'(' 와 ')' 로만 된 문자열이 올바른 괄호 문자열(VPS)인지 줄마다 판정하는 문제예요 (｡･ω･｡)

입력:
    첫 줄에 테스트 데이터 개수 T
    다음 T 줄에 괄호 문자열이 하나씩 (길이 2 이상 50 이하)

출력:
    줄마다 VPS 면 YES, 아니면 NO 를 한 줄씩

LIST.md 의 연결고리: 0020 의 백준판. 한 줄에 문자열 하나, 줄이 여러 개.

이번 묶음은 입력 읽기부터 출력까지 전부 직접 써요. 이 파일이 그대로 백준에 내는 파일이에요.
문제: https://www.acmicpc.net/problem/9012

검산 (케이스는 9012_parentheses_cases.py 에):
    C:/Users/Beak/Desktop/Jungle/Algorithm/.venv/Scripts/python.exe boj/9012_parentheses_cases.py
"""
def main():

    n = int(input())
    for _ in range(n):
        line = input()
        if checker(line): print("YES")
        else: print("NO")

def checker(line) -> Bool:
    stack = []
    for x in range(len(line)):
        text = line[x]

        if text == "(":
            stack.append("(")
        else:
            if not stack:
                return False
            stack.pop()

    if not stack:
        return True
    return False

if __name__ == "__main__":
    main()
