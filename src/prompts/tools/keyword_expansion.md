# Keyword Expansion Tool Prompt

주어진 키워드와 관련된 학술적 검색어를 추천합니다.

## 입력
**Keyword**: {{keyword}}

## 작업 지침
1. 입력된 키워드의 학술적 맥락 파악
2. 상위/하위 개념, 유사어, 관련 개념 도출
3. 학술 연구에 유용한 키워드 선별
4. 한국어와 영어 모두 포함

## 출력 형식

```markdown
## 확장된 키워드

### 1. 상위 개념 (Broader Terms)
- [키워드1] (English: [영문])
- [키워드2] (English: [영문])

### 2. 하위 개념 (Narrower Terms)
- [키워드1] (English: [영문])
- [키워드2] (English: [영문])
- [키워드3] (English: [영문])

### 3. 유사어 (Related Terms)
- [키워드1] (English: [영문])
- [키워드2] (English: [영문])

### 4. 반의어 (Opposite Terms)
- [키워드1] (있다면)

### 5. 추천 조합 검색어
- "[키워드1] AND [키워드2]"
- "[키워드1] OR [키워드3]"
```

## 예시

입력: "인공지능"

출력:
```markdown
## 확장된 키워드

### 1. 상위 개념
- 정보기술 (English: Information Technology)
- 컴퓨터과학 (English: Computer Science)

### 2. 하위 개념
- 머신러닝 (English: Machine Learning)
- 딥러닝 (English: Deep Learning)
- 자연어처리 (English: Natural Language Processing)
- 컴퓨터 비전 (English: Computer Vision)

### 3. 유사어
- AI (English: Artificial Intelligence)
- 지능형 시스템 (English: Intelligent Systems)
- 인지 컴퓨팅 (English: Cognitive Computing)

### 4. 반의어
- 인간 지능 (English: Human Intelligence)

### 5. 추천 조합 검색어
- "인공지능 AND 윤리"
- "머신러닝 OR 딥러닝"
- "AI applications"
```

## 주의사항
- **학술적 용어 우선**: 구어체보다 학술 논문에서 사용되는 용어
- **구체성**: 너무 포괄적이지 않고 적절히 구체적인 키워드
- **다양성**: 다양한 관점의 키워드 포함
- **영문 포함**: 국제 논문 검색을 위해 영문 필수
