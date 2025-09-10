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

async def education_analysis():
    """교육 분석 실제 데모"""
    
    load_env()
    import langextract as lx
    
    api_key = os.environ.get("LANGEXTRACT_API_KEY")
    
    # 실제 학습 시나리오
    learning_scenarios = [
        {
            "name": "수학 학습자",
            "text": """
            오늘 미적분 시간에 극한 개념을 배웠어요. 
            그래프를 보면서 함수가 어떤 값에 접근하는 걸 
            시각적으로 이해할 수 있었습니다. 하지만 
            엡실론-델타 정의는 너무 추상적이어서 어려워요.
            """
        },
        {
            "name": "과학 학습자", 
            "text": """
            화학 실험실에서 산-염기 반응을 직접 해봤어요.
            리트머스 종이 색깔이 바뀌는 걸 보니까 신기했고,
            pH 개념이 확실히 이해됐습니다. 이론만 배울 때보다
            훨씬 재미있고 기억에 잘 남아요.
            """
        }
    ]
    
    print("🎓 학습자별 교육 분석")
    print("=" * 50)
    
    for scenario in learning_scenarios:
        print(f"\n👤 {scenario['name']} 분석")
        print("-" * 30)
        
        result = lx.extract(
            text_or_documents=scenario['text'],
            prompt_description="""
            학습자의 텍스트에서 다음을 분석하세요:
            1. 학습 주제/개념
            2. 이해도 정도 (high/medium/low)
            3. 선호하는 학습 방식
            4. 어려워하는 부분
            5. 효과적인 학습 전략 제안
            """,
            examples=[
                lx.data.ExampleData(
                    text="영어 문법을 암기로 배우는 건 지겨워요. 실제 대화에서 쓰면서 배우고 싶어요.",
                    extractions=[
                        lx.data.Extraction(
                            extraction_class="학습주제",
                            extraction_text="영어 문법",
                            attributes={"난이도": "medium"}
                        ),
                        lx.data.Extraction(
                            extraction_class="학습방식선호",
                            extraction_text="실제 대화에서 쓰면서",
                            attributes={"유형": "실용적", "효과": "high"}
                        ),
                        lx.data.Extraction(
                            extraction_class="어려운부분",
                            extraction_text="암기로 배우는 것",
                            attributes={"이유": "지루함"}
                        )
                    ]
                )
            ],
            model_id="gemini-2.5-flash",
            api_key=api_key
        )
        
        if result.extractions:
            for ext in result.extractions:
                print(f"📌 {ext.extraction_class}: {ext.extraction_text}")
                if ext.attributes:
                    for key, value in ext.attributes.items():
                        print(f"   └─ {key}: {value}")
                print()
        else:
            print("분석 결과 없음")
    
    print("🎨 전체 결과 시각화 생성...")
    try:
        # 마지막 결과로 시각화 생성
        lx.io.save_annotated_documents([result], output_name="learning_analysis.jsonl")
        html_viz = lx.visualize("learning_analysis.jsonl")
        
        with open("learning_analysis.html", "w", encoding="utf-8") as f:
            f.write(html_viz)
        
        print("✅ learning_analysis.html 생성 완료!")
        print("브라우저에서 열어서 결과를 확인하세요.")
        
    except Exception as e:
        print(f"시각화 오류: {e}")

if __name__ == "__main__":
    asyncio.run(education_analysis())
