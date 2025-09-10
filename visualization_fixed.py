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

async def create_visualization_fixed():
    """경로 문제를 해결한 시각화 생성"""
    
    load_env()
    import langextract as lx
    
    api_key = os.environ.get("LANGEXTRACT_API_KEY")
    
    learning_text = """
    오늘 수학 시간에 이차함수를 배웠습니다. 선생님이 그래프를 그려서 
    포물선 모양을 보여주시니까 이해가 잘 됐어요. 특히 최댓값과 최솟값을 
    찾는 부분이 흥미로웠습니다. 하지만 복잡한 계산 문제는 아직 어려워요. 
    단계별로 차근차근 설명해주시면 더 좋을 것 같아요. 그림과 함께 
    설명해주시는 방식이 저에게는 가장 효과적인 것 같습니다.
    """
    
    print("🎓 학습 분석 및 시각화 생성 (수정버전)")
    print("=" * 50)
    
    # 분석 실행
    result = lx.extract(
        text_or_documents=learning_text,
        prompt_description="""
        학생의 학습 내용에서 다음을 추출하세요:
        1. 학습 주제와 개념
        2. 이해한 내용
        3. 어려워하는 부분  
        4. 선호하는 학습 방법
        5. 감정 상태
        """,
        examples=[
            lx.data.ExampleData(
                text="영어 회화를 연습했는데 발음이 어려워요. 하지만 원어민과 대화하는 건 재미있었어요.",
                extractions=[
                    lx.data.Extraction(
                        extraction_class="학습주제",
                        extraction_text="영어 회화",
                        attributes={"과목": "영어", "활동": "연습"}
                    ),
                    lx.data.Extraction(
                        extraction_class="어려운점",
                        extraction_text="발음이 어려워요",
                        attributes={"영역": "발음", "난이도": "높음"}
                    ),
                    lx.data.Extraction(
                        extraction_class="긍정경험",
                        extraction_text="원어민과 대화하는 건 재미있었어요",
                        attributes={"감정": "즐거움", "방법": "실전대화"}
                    )
                ]
            )
        ],
        model_id="gemini-2.5-flash",
        api_key=api_key
    )
    
    print("📊 분석 결과:")
    if result.extractions:
        for i, ext in enumerate(result.extractions, 1):
            print(f"{i}. 📌 {ext.extraction_class}: '{ext.extraction_text}'")
            if ext.attributes:
                for key, value in ext.attributes.items():
                    print(f"   └─ {key}: {value}")
        print()
    
    # 1. 현재 폴더에 JSONL 파일 저장 (경로 지정)
    print("💾 결과를 현재 폴더에 저장...")
    lx.io.save_annotated_documents(
        [result], 
        output_dir=".",  # 현재 폴더
        output_name="learning_result.jsonl"
    )
    print("✅ learning_result.jsonl 저장 완료")
    
    # 2. 파일 존재 확인
    if os.path.exists("learning_result.jsonl"):
        print("✅ 파일 존재 확인됨")
        
        # 3. HTML 시각화 생성
        print("🎨 HTML 시각화 생성...")
        html_content = lx.visualize("learning_result.jsonl")
        
        # 4. HTML 파일로 저장
        with open("learning_visualization.html", "w", encoding="utf-8") as f:
            f.write(html_content)
        
        print("✅ learning_visualization.html 생성 완료!")
        
        # 5. 결과 안내
        current_dir = os.getcwd()
        print(f"\n🌐 시각화 파일: {os.path.join(current_dir, 'learning_visualization.html')}")
        print("\n📂 생성된 파일들:")
        print("   - learning_result.jsonl (분석 데이터)")
        print("   - learning_visualization.html (시각화)")
        
        print("\n🖱️  브라우저에서 보는 방법:")
        print("   1. start learning_visualization.html")
        print("   2. 또는 파일을 브라우저에 드래그")
        
        return True
        
    else:
        print("❌ JSONL 파일 생성 실패")
        return False

if __name__ == "__main__":
    success = asyncio.run(create_visualization_fixed())
    if success:
        print("\n🎉 시각화 생성 완료! 브라우저에서 확인하세요.")
    else:
        print("\n⚠️ 문제가 발생했습니다.")
