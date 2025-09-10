import asyncio
import os

def load_env():
    try:
        with open('.env', 'r') as f:
            for line in f:
                if '=' in line and not line.strip().startswith('#'):
                    key, value = line.strip().split('=', 1)
                    os.environ[key] = value
    except FileNotFoundError:
        pass

async def simple_test():
    """간단한 LangExtract 테스트"""
    
    load_env()
    api_key = os.environ.get("LANGEXTRACT_API_KEY")
    
    if not api_key or api_key == "your-api-key-here":
        print("❌ API 키 설정 필요")
        return False
    
    print("✅ API 키 확인됨")
    
    try:
        # LangExtract import 시도
        import langextract as lx
        print("✅ LangExtract 라이브러리 로드 성공")
        
        # 간단한 분석 테스트
        print("\n🧪 텍스트 분석 테스트 중...")
        
        result = lx.extract(
            text_or_documents="I love visual learning with diagrams and charts.",
            prompt_description="Extract learning preferences and methods.",
            examples=[
                lx.data.ExampleData(
                    text="I prefer hands-on activities.",
                    extractions=[
                        lx.data.Extraction(
                            extraction_class="learning_style",
                            extraction_text="hands-on activities"
                        )
                    ]
                )
            ],
            model_id="gemini-2.5-flash",
            api_key=api_key
        )
        
        print("🎉 분석 성공!")
        
        if result.extractions:
            print(f"📊 추출된 항목: {len(result.extractions)}개")
            for i, ext in enumerate(result.extractions, 1):
                print(f"  {i}. {ext.extraction_class}: {ext.extraction_text}")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import 오류: {e}")
        print("💡 해결책: pip install langextract --upgrade")
        return False
        
    except Exception as e:
        print(f"❌ 실행 오류: {e}")
        return False

if __name__ == "__main__":
    print("🚀 LangExtract 간단 테스트")
    print("=" * 40)
    
    success = asyncio.run(simple_test())
    
    if success:
        print("\n✅ 모든 테스트 통과!")
        print("이제 교육 기능을 사용할 수 있습니다.")
    else:
        print("\n⚠️ 문제를 해결한 후 다시 시도하세요.")
