# 🌟 English Text Analyzer

**AI-Powered English Text Analysis Tool for Educational Purposes**

영어 텍스트의 복잡도와 가독성을 분석하여 교육적 인사이트를 제공하는 종합 분석 도구입니다.

## 🎯 주요 기능

### 📊 **포괄적 텍스트 분석**
- **복잡도 분석**: Flesch-Kincaid Grade Level, Reading Ease 점수
- **CEFR 레벨 추정**: A1~C2 자동 분류 및 수준별 권장사항
- **어휘 분석**: 학술 어휘, 연어 표현, 어휘 다양성 측정
- **문법 분석**: 문장 유형, 시제 패턴, 구문 복잡도
- **구조 분석**: 주제문, 전환 표현, 텍스트 응집성
- **내용 분석**: 주요 아이디어, 논증 구조, 증거 유형

### 🌐 **웹 애플리케이션**
- **미니멀 디자인**: 흰 배경 + 검은 글자로 최고의 가독성
- **아티스틱 UI**: 굵은 검은 테두리와 그림자 효과
- **다양한 입력**: 직접 입력, 파일 업로드, 드래그 앤 드롭
- **다중 출력**: HTML 보고서, PDF 다운로드, JSON 데이터
- **Gemini AI 통합**: 사용자 API 키로 고급 분석

### 💻 **CLI 도구**
- **배치 처리**: 여러 파일 동시 분석
- **다양한 형식**: HTML, PDF, JSON 출력 지원
- **설정 관리**: YAML/JSON 설정 파일 지원
- **플러그인 아키텍처**: 확장 가능한 분석 모듈

## 🚀 빠른 시작

### 웹 애플리케이션 사용

#### 온라인 사용 (권장)
🌐 **Live Demo**: [https://english-text-analyzer.railway.app](https://english-text-analyzer.railway.app)

1. 웹사이트 접속
2. [Google AI Studio](https://makersuite.google.com/app/apikey)에서 무료 API 키 발급
3. API 키 입력 후 텍스트 분석 시작

#### 로컬 실행
```bash
# 저장소 클론
git clone https://github.com/Reasonofmoon/English-Text-Analyzer.git
cd English-Text-Analyzer/webapp

# 가상환경 생성
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt

# 웹앱 실행
python app.py

# 브라우저에서 접속: http://localhost:5000
```

### CLI 도구 사용

```bash
# 패키지 설치
pip install -e .

# 단일 텍스트 분석
eta analyze sample.txt --format html --output report.html

# 배치 분석
eta batch *.txt --output-dir results/

# 설정 관리
eta config set api_key YOUR_GEMINI_API_KEY
```

## 📁 프로젝트 구조

```
English-Text-Analyzer/
├── webapp/                          # 웹 애플리케이션
│   ├── app.py                      # Flask 메인 앱
│   ├── templates/index.html        # 미니멀 UI
│   ├── static/css/style.css        # 아티스틱 스타일
│   ├── static/js/app.js           # 프론트엔드 로직
│   └── requirements.txt           # 웹앱 의존성
├── english_text_analyzer/          # 핵심 분석 엔진
│   ├── core/                      # 핵심 분석 모듈
│   ├── analyzers/                 # 개별 분석기들
│   ├── models/                    # 데이터 모델
│   ├── reports/                   # 보고서 생성
│   ├── batch/                     # 배치 처리
│   ├── cli/                       # CLI 인터페이스
│   └── config/                    # 설정 관리
├── tests/                          # 종합 테스트 suite
└── docs/                          # 문서 및 가이드
```

## 🎨 웹앱 디자인 특징

### 미니멀 아티스틱 디자인
- **최고 가독성**: 흰 배경에 검은 글자
- **아티스틱 요소**: 굵은 검은 테두리 (4px)
- **입체감**: 이중 테두리와 그림자 효과
- **모던 타이포그래피**: Inter 폰트 사용
- **완전 반응형**: 모바일부터 데스크톱까지

### 사용자 경험
- **직관적 인터페이스**: 원클릭 분석
- **실시간 피드백**: 진행 상태 및 글자 수 표시
- **다양한 입력 방식**: 텍스트 입력, 파일 업로드, 드래그 앤 드롭
- **즉시 결과**: HTML 뷰어, PDF 다운로드, JSON 데이터

## 📊 분석 예시

### 입력 텍스트
```
The quick brown fox jumps over the lazy dog. This pangram contains 
every letter of the English alphabet and is commonly used for 
testing purposes in typography and printing.
```

### 분석 결과
```
📊 복잡도 분석
├── CEFR 레벨: B1 (중급)
├── Flesch-Kincaid Grade: 6.8
├── Reading Ease: 72.1 (쉬움)
└── 복잡도 점수: 5.2/10

📚 어휘 분석
├── 총 단어 수: 26개
├── 고유 단어 수: 24개
├── 어휘 다양성: 0.92 (매우 높음)
└── 학술 어휘: alphabet, typography

💡 교육적 권장사항
├── 중급 학습자에게 적합한 난이도
├── 어휘 학습 및 타이핑 연습에 활용
└── 알파벳 학습 교재로 사용 가능
```

## 🌐 배포 옵션

### 원클릭 배포
[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/template/english-text-analyzer)
[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/Reasonofmoon/English-Text-Analyzer)

### 지원 플랫폼
- ✅ **Railway**: 추천 (무료 티어, 자동 HTTPS)
- ✅ **Render**: 무료 티어 제공
- ✅ **Vercel**: 서버리스 배포
- ✅ **Heroku**: 클래식 PaaS
- ✅ **Google Cloud Run**: 컨테이너 배포

### Docker 배포
```bash
cd webapp
docker build -t english-text-analyzer .
docker run -p 5000:5000 english-text-analyzer
```

## 🔧 기술 스택

### Backend
- **Python 3.11**: 최신 Python 버전
- **Flask 3.0**: 경량 웹 프레임워크
- **langextract**: AI 기반 텍스트 분석
- **Google Gemini API**: 고급 언어 모델

### Frontend
- **Vanilla JavaScript**: 프레임워크 없는 순수 JS
- **HTML5 & CSS3**: 시맨틱 마크업과 모던 스타일
- **Inter Font**: 웹 최적화 타이포그래피

### AI & Analysis
- **복잡도 알고리즘**: Flesch-Kincaid, CEFR 매핑
- **언어학적 분석**: 형태소, 구문, 의미 분석
- **교육적 인사이트**: 수준별 맞춤 권장사항

## 🔒 보안 & 프라이버시

### API 키 보안
- 클라이언트 사이드에서만 처리
- 서버에 저장하지 않음
- HTTPS를 통한 안전한 전송

### 데이터 프라이버시
- 사용자 텍스트 저장하지 않음
- 분석 후 즉시 삭제
- 개인정보 수집 없음

### 파일 업로드 보안
- .txt 파일만 허용
- 16MB 크기 제한
- 임시 파일 자동 정리

## 📈 성능 & 확장성

### 성능 최적화
- **멀티워커**: Gunicorn으로 병렬 처리
- **캐싱**: 분석 결과 임시 저장
- **압축**: Gzip 압축으로 전송 최적화

### 확장성
- **플러그인 아키텍처**: 새로운 분석기 쉽게 추가
- **모듈화**: 독립적인 분석 컴포넌트
- **API 설계**: RESTful API로 외부 통합 지원

## 🧪 테스트

### 종합 테스트 실행
```bash
# 모든 테스트 실행
python run_tests.py

# 웹앱 구조 테스트
python webapp/test_webapp.py

# 통합 테스트
python test_integration.py
```

### 테스트 커버리지
- ✅ **단위 테스트**: 개별 컴포넌트 테스트
- ✅ **통합 테스트**: 전체 시스템 테스트
- ✅ **웹앱 테스트**: UI/UX 기능 테스트
- ✅ **성능 테스트**: 응답 시간 및 메모리 사용량

## 🤝 기여하기

### 개발 환경 설정
```bash
# 저장소 포크 및 클론
git clone https://github.com/your-username/English-Text-Analyzer.git
cd English-Text-Analyzer

# 가상환경 생성
python -m venv venv
source venv/bin/activate

# 개발 의존성 설치
pip install -r requirements-dev.txt

# 테스트 실행
python run_tests.py
```

### 기여 가이드라인
1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📚 문서

- 📖 **[사용자 가이드](webapp/README.md)**: 웹앱 사용법
- 🚀 **[배포 가이드](webapp/DEPLOYMENT.md)**: 다양한 플랫폼 배포 방법
- 🔧 **[개발자 문서](.kiro/specs/english-text-analyzer/)**: API 및 아키텍처
- 📊 **[테스트 리포트](TEST_SUMMARY.md)**: 종합 테스트 결과

## 📞 지원 & 커뮤니티

- **🐛 버그 리포트**: [GitHub Issues](https://github.com/Reasonofmoon/English-Text-Analyzer/issues)
- **💡 기능 요청**: [GitHub Discussions](https://github.com/Reasonofmoon/English-Text-Analyzer/discussions)
- **📚 위키**: [GitHub Wiki](https://github.com/Reasonofmoon/English-Text-Analyzer/wiki)

## 📄 라이선스

MIT License - 자유롭게 사용, 수정, 배포 가능합니다.

## 🙏 감사의 말

이 프로젝트는 영어 교육의 질 향상을 위해 개발되었습니다. 모든 교육자와 학습자들에게 도움이 되기를 바랍니다.

---

<div align="center">

**🎓 Made with ❤️ for English Language Education**

[🌐 Live Demo](https://english-text-analyzer.railway.app) • [📖 Documentation](https://github.com/Reasonofmoon/English-Text-Analyzer/wiki) • [🐛 Report Bug](https://github.com/Reasonofmoon/English-Text-Analyzer/issues)

</div>