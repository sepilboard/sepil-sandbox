# solved.ac 시즌 5 티어 배너 분석

[공식 배너 목록](https://solved.ac/ko/achievements?category=past-season)

시즌 5의 티어별 배너에 등장하는 코드를 기반으로 대표 문제와 알고리즘을 추정한 목록이다. 마스터부터 브론즈 V까지 총 31종을 다룬다.

> **주의:** 제작자가 공개한 공식 문제 목록이 아니다. 앞서 진행한 480×160 썸네일 판독 결과를 정리한 것으로, 문제 번호와 알고리즘은 추정이며 현재 문제 난이도와 배너 티어가 다를 수 있다.

- 🟢 높은 신뢰도의 추정
- 🟡 알고리즘 식별 또는 문제 후보 수준의 추정
- ⚪ 판독 불충분

## Master

| 티어 | 대표 문제 | 알고리즘 / 주제 | 신뢰도 |
| :--- | :--- | :--- | :---: |
| M | 해당 없음 (추정) | solved.ac 레이팅 → 티어 변환, 이분 탐색 | 🟡 |

`upper_bound`, `return "Master"`, `return "Unrated"` 등으로 보이는 코드가 단서다. 특정 PS 문제보다는 solved.ac 자체의 티어 계산 코드일 가능성이 있다.

## Ruby

| 티어 | 대표 문제 | 알고리즘 | 신뢰도 |
| :--- | :--- | :--- | :---: |
| R1 | 미확인 | 이진 리프팅 추정 | ⚪ |
| R2 | 미확인 | 구간 및 스택 관리 추정 | ⚪ |
| R3 | [15741 일반 그래프 최대 가중치 매칭](https://solved.ac/problem/15741) | Weighted Blossom | 🟢 |
| R4 | [18440 LCS 7](https://solved.ac/problem/18440) | Bitset LCS + 수열 복원 | 🟢 |
| R5 | [18439 LCS 6](https://solved.ac/problem/18439) | Bitset LCS | 🟢 |

- R3: `lab[u]`, `st[u]`로 보이는 배열과 레이블 갱신 연산.
- R4, R5: `borrow`, 비트 연산 및 뺄셈을 이용한 LCS 계산으로 추정.

## Diamond

| 티어 | 대표 문제 | 알고리즘 | 신뢰도 |
| :--- | :--- | :--- | :---: |
| D1 | [18438 LCS 5](https://solved.ac/problem/18438) | Hirschberg Algorithm | 🟢 |
| D2 | [13324 BOJ 수열 2](https://solved.ac/problem/13324) | Slope Trick + 역추적 | 🟢 |
| D3 | [13323 BOJ 수열 1](https://solved.ac/problem/13323) | Slope Trick | 🟢 |
| D4 | [1150 백업](https://solved.ac/problem/1150) | Greedy, Heap, Linked List | 🟢 |
| D5 | 미확인 | Convex Hull Trick (CHT) | 🟡 |

- D1: `substr()`을 통한 문자열 분할과 재귀적 LCS 복원.
- D2: 역방향 순회와 `min()`을 이용한 수열 복원.
- D3: 최대 힙을 이용한 비용 최소화.

## Platinum

| 티어 | 대표 문제 | 알고리즘 | 신뢰도 |
| :--- | :--- | :--- | :---: |
| P1 | [1067 이동](https://solved.ac/problem/1067) (후보) | Fast Fourier Transform (FFT) | 🟡 |
| P2 | [2261 가장 가까운 두 점](https://solved.ac/problem/2261) | Sweeping | 🟢 |
| P3 | [1395 스위치](https://solved.ac/problem/1395) | Segment Tree + Lazy Propagation (구간 반전) | 🟢 |
| P4 | [10999 구간 합 구하기 2](https://solved.ac/problem/10999) | Segment Tree + Lazy Propagation (구간 덧셈) | 🟢 |
| P5 | [1786 찾기](https://solved.ac/problem/1786) | Knuth–Morris–Pratt (KMP) | 🟢 |

- P1: 두 배열의 FFT, 성분별 곱, 역변환. 1067번은 후보이며 배너 티어와 문제 난이도가 일치하지 않을 가능성이 있다.
- P2: `active` set 및 `lower_bound`, `upper_bound`를 통한 탐색 범위 제한.
- P3: `on[x] = (r - l + 1) - on[x]`, 자식 노드의 `flip` 반전.

## Gold

| 티어 | 대표 문제 | 알고리즘 | 신뢰도 |
| :--- | :--- | :--- | :---: |
| G1 | [2042 구간 합 구하기](https://solved.ac/problem/2042) | Fenwick Tree (BIT) | 🟢 |
| G2 | [12015 가장 긴 증가하는 부분 수열 2](https://solved.ac/problem/12015) | LIS, Binary Search | 🟢 |
| G3 | [2252 줄 세우기](https://solved.ac/problem/2252) | Topological Sort | 🟢 |
| G4 | [1753 최단경로](https://solved.ac/problem/1753) | Dijkstra | 🟢 |
| G5 | [12865 평범한 배낭](https://solved.ac/problem/12865) | Knapsack DP | 🟢 |

- G1: `i += i & -i`를 이용한 Fenwick Tree 갱신.
- G2: `lower_bound`를 이용한 LIS 계산.
- G3: 진입 차수 감소 및 큐 삽입.
- G4: 이미 더 짧은 거리가 기록된 정점의 처리 생략.

## Silver

| 티어 | 대표 문제 | 알고리즘 | 신뢰도 |
| :--- | :--- | :--- | :---: |
| S1 | [1697 숨바꼭질](https://solved.ac/problem/1697) | Breadth-First Search (BFS) | 🟢 |
| S2 | [1260 DFS와 BFS](https://solved.ac/problem/1260) | Depth-First Search (DFS) | 🟢 |
| S3 | [1463 1로 만들기](https://solved.ac/problem/1463) | Dynamic Programming (DP) | 🟢 |
| S4 | [9012 괄호](https://solved.ac/problem/9012) | 괄호 검사 | 🟢 |
| S5 | [1181 단어 정렬](https://solved.ac/problem/1181) | Sorting, Custom Comparator | 🟢 |

- S5: 문자열 길이순 및 사전순 정렬, `unique()`를 이용한 중복 제거.

## Bronze

| 티어 | 대표 문제 | 알고리즘 | 신뢰도 |
| :--- | :--- | :--- | :---: |
| B1 | [2609 최대공약수와 최소공배수](https://solved.ac/problem/2609) | Euclidean Algorithm | 🟢 |
| B2 | [1978 소수 찾기](https://solved.ac/problem/1978) | Primality Test | 🟢 |
| B3 | [10872 팩토리얼](https://solved.ac/problem/10872) | Recursion | 🟢 |
| B4 | [15552 빠른 A+B](https://solved.ac/problem/15552) | Fast I/O | 🟢 |
| B5 | [1000 A+B](https://solved.ac/problem/1000) | Basic I/O | 🟢 |

- B1: 나머지 연산을 이용한 재귀적 GCD 계산.
- B3: 재귀적 팩토리얼 계산.
- B4: `ios_base::sync_with_stdio(false)`.
- B5: 두 수의 합 출력.

## 분석 현황

| 구분 | 개수 |
| :--- | ---: |
| 높은 신뢰도의 문제 후보 | 26 |
| 낮은 신뢰도의 문제 후보 (P1) | 1 |
| 알고리즘만 추정 (D5) | 1 |
| 판독 불충분 (R1, R2) | 2 |
| 별도 주제 (Master) | 1 |
| 합계 | 31 |

## 추가 확인 필요

- [ ] R1: 고해상도 원본 확보 및 코드 판독
- [ ] R2: 고해상도 원본 확보 및 코드 판독
- [ ] D5: CHT 관련 대표 문제 특정
- [ ] P1: FFT 대표 문제 후보 검증
- [ ] Master: solved.ac 티어 계산 코드인지 확인
- [ ] 전체 배너의 실제 문제 번호 및 제작 의도 검증
