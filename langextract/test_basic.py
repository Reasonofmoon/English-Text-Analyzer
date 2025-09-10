import asyncio
import os
from dotenv import load_dotenv

# .env 파일 로드
load_dotenv()

# 간단한 테스트 함수
async def test_basic():
    """기본 기능 테스트"""
    
    # API 키 확인
    api_key = os.getenv("LANGEXTRACT_API_KEY")
    if not api_key:
        print("❌ API 키가 설정되지 않았습니다!")
        print("1. https://aistudio.google.com/app/apikey 에서 API 키 발급")
        print("2. .env 파일에 LANGEXTRACT_API_KEY=your-key 설정")
        return
    
    print("✅ API 키 확인됨")
    
    # LangExtract 기본 테스트
    try:
        import langextract as lx
        
        # 간단한 추출 테스트
        result = lx.extract(
            text_or_documents="I love studying mathematics with visual diagrams.",
            prompt_description="Extract learning preferences and subjects.",
            examples=[
                lx.data.ExampleData(
                    text="I enjoy learning science through experiments.",
                    extractions=[
                        lx.data.Extraction(
                            extraction_class="subject",
                            extraction_text="science",
                            attributes={"interest_level": "high"}
                        ),
                        lx.data.Extraction(
                            extraction_class="learning_method",
                            extraction_text="experiments",
                            attributes={"type": "hands_on"}
                        )
                    ]
                )
            ],
            model_id="gemini-2.5-flash",
            api_key=api_key
        )
        
        print("✅ LangExtract 기본 기능 작동 확인")
        print(f"📊 추출된 항목 수: {len(result.extractions) if result.extractions else 0}")
        
        return True
        
    except Exception as e:
        print(f"❌ 오류 발생: {str(e)}")
        return False

if __name__ == "__main__":
    success = asyncio.run(test_basic())
    if success:
        print("\n🎉 기본 설정 완료! 이제 교육 기능을 사용할 수 있습니다.")
    else:
        print("\n⚠️ 설정을 다시 확인해주세요.")