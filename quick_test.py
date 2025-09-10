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

async def quick_test():
    """빠른 동작 테스트"""
    
    load_env()
    
    try:
        import langextract as lx
        print("✅ LangExtract 임포트 성공")
        
        api_key = os.environ.get("LANGEXTRACT_API_KEY")
        if not api_key or api_key == "your-api-key-here":
            print("⚠️ API 키를 설정하세요:")
            print("'LANGEXTRACT_API_KEY=실제키' | Out-File -FilePath '.env' -Encoding utf8")
            return
        
        print("🧪 간단한 텍스트 분석 테스트...")
        
        # 매우 간단한 테스트
        result = lx.extract(
            text_or_documents="I like learning with pictures and diagrams.",
            prompt_description="Extract learning preferences",
            examples=[
                lx.data.ExampleData(
                    text="I enjoy reading books",
                    extractions=[
                        lx.data.Extraction(
                            extraction_class="activity",
                            extraction_text="reading books"
                        )
                    ]
                )
            ],
            model_id="gemini-2.5-flash",
            api_key=api_key
        )
        
        print("🎉 테스트 성공!")
        print(f"📊 결과: {len(result.extractions) if result.extractions else 0}개 항목 추출")
        
        if result.extractions:
            for i, ext in enumerate(result.extractions, 1):
                print(f"  {i}. {ext.extraction_class}: {ext.extraction_text}")
        
    except Exception as e:
        print(f"❌ 오류: {e}")
        print("💡 해결책을 확인하세요.")

if __name__ == "__main__":
    print("🚀 LangExtract 빠른 테스트")
    print("=" * 30)
    asyncio.run(quick_test())
