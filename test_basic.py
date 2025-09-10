import asyncio
import os

def load_env():
    """간단한 .env 파일 로더"""
    try:
        with open('.env', 'r') as f:
            for line in f:
                if '=' in line and not line.strip().startswith('#'):
                    key, value = line.strip().split('=', 1)
                    os.environ[key] = value
    except FileNotFoundError:
        pass

async def test_basic():
    """기본 기능 테스트"""
    
    # .env 파일 로드
    load_env()
    
    # API 키 확인
    api_key = os.environ.get("LANGEXTRACT_API_KEY")
    if not api_key or api_key == "your-api-key-here":
        print("❌ API 키가 설정되지 않았습니다!")
        print()
        print("🔧 설정 방법:")
        print("1. https://aistudio.google.com/app/apikey 방문")
        print("2. 'Create API Key' 클릭하여 무료 키 발급")
        print("3. 아래 명령으로 .env 파일 수정:")
        print("   'LANGEXTRACT_API_KEY=발급받은키' | Out-File -FilePath '.env' -Encoding utf8")
        return False
    
    print("✅ API 키 확인됨")
    print(f"🔑 키 앞부분: {api_key[:10]}...")
    
    # LangExtract 라이브러리 확인
    try:
        import langextract as lx
        print("✅ LangExtract 라이브러리 로드 성공")
    except ImportError as e:
        print("❌ LangExtract 설치 필요:")
        print("   pip install langextract")
        return False
    
    # 간단한 테스트
    try:
        print("\n🧪 간단한 텍스트 분석 테스트...")
        
        result = lx.extract(
            text_or_documents="I enjoy learning math through visual examples and graphs.",
            prompt_description="Extract subject and learning method preferences.",
            examples=[
                lx.data.ExampleData(
                    text="I like studying science with experiments.",
                    extractions=[
                        lx.data.Extraction(
                            extraction_class="subject",
                            extraction_text="science"
                        ),
                        lx.data.Extraction(
                            extraction_class="method",
                            extraction_text="experiments"
                        )
                    ]
                )
            ],
            model_id="gemini-2.5-flash",
            api_key=api_key
        )
        
        print("✅ 분석 완료!")
        
        if result.extractions:
            print(f"📊 추출된 항목: {len(result.extractions)}개")
            for i, ext in enumerate(result.extractions, 1):
                print(f"  {i}. {ext.extraction_class}: '{ext.extraction_text}'")
        else:
            print("⚠️ 추출된 항목 없음")
        
        return True
        
    except Exception as e:
        print(f"❌ 테스트 실패: {str(e)}")
        print("\n💡 해결 방법:")
        print("1. API 키 다시 확인")
        print("2. 인터넷 연결 확인")
        print("3. pip install langextract --upgrade")
        return False

if __name__ == "__main__":
    print("🚀 LangExtract 설정 테스트")
    print("=" * 40)
    
    success = asyncio.run(test_basic())
    
    if success:
        print("\n🎉 설정 완료! 다음 단계:")
        print("   python education_demo.py")
    else:
        print("\n⚠️ 설정을 완료한 후 다시 실행하세요.")
