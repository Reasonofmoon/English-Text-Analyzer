# 🚀 LangExtract 빠른 시작 가이드

## 📋 5분 만에 시작하기

### 1단계: 환경 확인
```bash
python check_install.py
```

### 2단계: 기본 튜토리얼 실행
```bash
python tutorial_basic.py
```

### 3단계: 결과 확인
브라우저에서 `tutorial_visualization.html` 파일을 열어보세요!

## 🎯 핵심 사용법

### 간단한 예제
```python
import langextract as lx

# 추출 실행
result = lx.extract(
    text_or_documents="학생이 수학을 어려워한다고 말했습니다.",
    prompt_description="학습 관련 정보를 추출하세요",
    examples=[
        lx.data.ExampleData(
            text="영어가 재미있어요",
            extractions=[
                lx.data.Extraction(
                    extraction_class="학습감정",
                    extraction_text="재미있어요",
                    attributes={"과목": "영어", "감정": "긍정"}
                )
            ]
        )
    ],
    model_id="gemini-2.5-flash"
)

# 결과 확인
for ext in result.extractions:
    print(f"{ext.extraction_class}: {ext.extraction_text}")
```

## 📚 더 많은 예제

### 교육 분석
```bash
python tutorial_education.py
```

### 고급 기능
```bash
python tutorial_advanced.py
```

### 전체 실행
```bash
python run_all_tutorials.py
```

## 🔧 필수 설정

### API 키 설정
```bash
# .env 파일에 추가
LANGEXTRACT_API_KEY=your-gemini-api-key
```

### 패키지 설치
```bash
pip install -e .
```

## 📊 결과 파일들

실행 후 다음 파일들이 생성됩니다:

- `tutorial_visualization.html` - 기본 추출 결과
- `education_analysis.html` - 교육 분석 결과
- `*.jsonl` - 구조화된 데이터

## 🆘 문제 해결

**API 키 오류가 나는 경우:**
1. [AI Studio](https://aistudio.google.com/app/apikey)에서 키 발급
2. `.env` 파일에 `LANGEXTRACT_API_KEY=키값` 추가

**패키지 오류가 나는 경우:**
```bash
pip install -e .
```

**더 자세한 정보:**
- `setup_guide.md` - 상세 설치 가이드
- `user_guide.md` - 완전한 사용자 매뉴얼
- `README_KO.md` - 프로젝트 개요

---

**🎉 즐거운 텍스트 추출 되세요!**