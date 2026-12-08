/*
 * 백준 9012. 괄호  —  C 버전 (2026-12-07, 백지에서)
 *
 * '(' 와 ')' 로만 된 문자열이 짝이 맞는 괄호 문자열(VPS)인지 가리는 문제예요 (｡･ω･｡)
 * VPS 는 "()" 에서 시작해서, VPS 를 괄호로 한 번 감싸거나 VPS 두 개를 이어 붙여 만든 문자열이에요.
 * 예: "()" 와 "(())()" 는 VPS, ")(" 와 "(()" 는 아니에요.
 *
 * 입력:
 *     첫 줄에 테스트 데이터 개수 T
 *     다음 T 줄에 괄호 문자열이 하나씩
 *
 * 출력:
 *     줄마다 VPS 면 YES, 아니면 NO
 *
 * 제약:
 *     문자열 길이는 2 이상 50 이하
 *     T 의 범위는 문제 본문에서 확인해 주세요
 *
 * LIST.md 의 연결고리: leetcode 0020 의 백준판. 한 줄에 문자열 하나, 줄이 여러 개예요.
 * 이 파일이 그대로 백준에 내는 파일이에요.
 * 문제: https://www.acmicpc.net/problem/9012
 */
#include <stdbool.h>
#include <stdio.h>


int main()
{
    int T;
    scanf("%d", &T);

    for (int i = 0; i != T;i++) {
        char word[51];
        int n = 0;
        bool result = false;
        bool cnt = true;
        scanf("%s", word);

        for (int idx = 0; idx != 51; idx++) {
            if (cnt == false) break;

            switch (word[idx]) {
                case '(':
                    n++;
                    continue;
                case ')':
                    if (n == 0){
                        cnt = false;
                        break;
                    } 
                    n--;
                    continue;
                case '\0':
                    cnt = false;
                    if (n != 0) break;
                    result = true;
                    break;
            }
        }
        if (result == true) printf("YES\n");
        else printf("NO\n");
    }
}
