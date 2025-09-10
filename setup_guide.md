# LangExtract 설치 및 설정 가이드

## 1. 환경 설정

### Python 가상환경 생성 (권장)
```bash
python -m venv langextract_env
# Windows
langextract_env\Scripts\activate
# macOS/Linux  
source langextract_env/bin/activate
```

### 패키지 설치
```bash
# 기본 설치
pip install -e .

# 교육 기능 포함 설치
pip install -e ".[education]"

# 개발용 설치 (테스트 도구 포함)
pip install -e ".[dev,test]"
```

## 2. API 키 설정

### Gemini API 키 발급
1. [AI Studio](https://aistudio.google.com/app/apikey)에서 API 키 발급
2. 아래 방법 중 하나로 설정

### 방법 1: .env 파일 (권장)
```bash
# .env 파일 생성
echo "LANGEXTRACT_API_KEY=your-api-key-here" > .env
```

### 방법 2: 환경변수
```bash
# Windows
set LANGEXTRACT_API_KEY=your-api-key-here

# macOS/Linux
export LANGEXTRACT_API_KEY=your-api-key-here
```

## 3. 설치 확인
```bash
python check_install.py
```

## 4. 빠른 시작
```bash
python tutorial_basic.py
```