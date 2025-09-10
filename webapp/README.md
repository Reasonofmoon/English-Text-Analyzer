# English Text Analyzer Web App

영어 텍스트의 복잡도와 가독성을 분석하여 교육적 인사이트를 제공하는 웹 애플리케이션입니다.

## 🌟 주요 기능

- **텍스트 복잡도 분석**: Flesch-Kincaid 가독성 지수, CEFR 레벨 추정
- **다양한 출력 형식**: HTML 보고서, PDF 다운로드, JSON 데이터
- **파일 업로드 지원**: 텍스트 파일 드래그 앤 드롭 업로드
- **사용자 친화적 UI**: 미니멀하고 직관적인 인터페이스
- **Gemini AI 통합**: Google Gemini API를 활용한 고급 분석

## 🚀 빠른 시작

### 로컬 개발 환경

1. **저장소 클론**
```bash
git clone https://github.com/your-username/english-text-analyzer.git
cd english-text-analyzer/webapp
```

2. **가상환경 생성 및 활성화**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. **의존성 설치**
```bash
pip install -r requirements.txt
```

4. **환경 변수 설정**
```bash
cp .env.example .env
# .env 파일을 편집하여 필요한 설정을 추가하세요
```

5. **애플리케이션 실행**
```bash
python app.py
```

6. **브라우저에서 접속**
```
http://localhost:5000
```

### Docker를 사용한 실행

1. **Docker 이미지 빌드**
```bash
docker build -t english-text-analyzer .
```

2. **컨테이너 실행**
```bash
docker run -p 5000:5000 english-text-analyzer
```

## 📋 사용 방법

1. **Gemini API 키 입력**
   - [Google AI Studio](https://makersuite.google.com/app/apikey)에서 무료 API 키 발급
   - 웹 페이지의 API 키 입력란에 키 입력

2. **텍스트 입력**
   - 직접 텍스트 입력 또는 .txt 파일 업로드
   - 최대 50,000자까지 지원

3. **분석 옵션 선택**
   - 보고서 제목 설정 (선택사항)
   - 출력 형식 선택: HTML, PDF, JSON

4. **결과 확인**
   - 실시간 분석 결과 확인
   - 보고서 다운로드 또는 온라인 뷰어로 확인

## 🎨 디자인 특징

- **미니멀 디자인**: 깔끔하고 직관적인 사용자 인터페이스
- **높은 가독성**: 흰 배경에 검은 글자로 최적의 가독성 제공
- **아티스틱 요소**: 굵은 검은 테두리와 그림자 효과로 독특한 디자인
- **반응형 웹**: 모바일과 데스크톱 모든 환경에서 최적화
- **접근성**: 키보드 네비게이션과 스크린 리더 지원

## 🔧 기술 스택

- **Backend**: Flask (Python)
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **AI**: Google Gemini API
- **분석 엔진**: English Text Analyzer (자체 개발)
- **배포**: Docker, Gunicorn

## 📊 분석 기능

### 복잡도 분석
- **가독성 지수**: Flesch-Kincaid Grade Level, Reading Ease
- **CEFR 레벨**: A1~C2 수준 자동 분류
- **어휘 다양성**: Type-Token Ratio, 평균 단어 길이
- **구문 복잡도**: 절 밀도, 문장 구조 분석

### 교육적 인사이트
- **수준별 권장사항**: 학습자 레벨에 맞는 활용 방법
- **텍스트 적응**: 난이도 조절을 위한 구체적 제안
- **교육 활용**: 교실에서의 활용 방안 제시

## 🌐 배포

### GitHub Pages (정적 호스팅)
현재 버전은 서버 사이드 처리가 필요하므로 GitHub Pages에 직접 배포할 수 없습니다.

### 권장 배포 플랫폼
- **Heroku**: 간단한 배포와 관리
- **Railway**: 현대적인 배포 플랫폼
- **Render**: 무료 티어 제공
- **Google Cloud Run**: 서버리스 컨테이너 배포
- **AWS ECS**: 엔터프라이즈급 배포

### Heroku 배포 예시

1. **Heroku CLI 설치 및 로그인**
```bash
heroku login
```

2. **Heroku 앱 생성**
```bash
heroku create your-app-name
```

3. **환경 변수 설정**
```bash
heroku config:set SECRET_KEY=your-secret-key
```

4. **배포**
```bash
git push heroku main
```

## 🔒 보안 고려사항

- **API 키 보안**: 클라이언트 사이드에서만 처리, 서버에 저장하지 않음
- **파일 업로드 제한**: 파일 타입과 크기 제한으로 보안 강화
- **입력 검증**: 모든 사용자 입력에 대한 철저한 검증
- **HTTPS**: 프로덕션 환경에서 HTTPS 사용 권장

## 🤝 기여하기

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다. 자세한 내용은 [LICENSE](LICENSE) 파일을 참조하세요.

## 📞 지원

- **이슈 리포트**: [GitHub Issues](https://github.com/your-username/english-text-analyzer/issues)
- **기능 요청**: [GitHub Discussions](https://github.com/your-username/english-text-analyzer/discussions)
- **문서**: [Wiki](https://github.com/your-username/english-text-analyzer/wiki)

## 🙏 감사의 말

이 프로젝트는 영어 교육의 질 향상을 위해 개발되었습니다. 모든 교육자와 학습자들에게 도움이 되기를 바랍니다.