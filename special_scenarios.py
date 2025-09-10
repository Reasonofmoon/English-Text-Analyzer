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

async def special_scenarios_analysis():
    """특수 학습 상황 분석"""
    
    load_env()
    import langextract as lx
    
    api_key = os.environ.get("LANGEXTRACT_API_KEY")
    
    special_cases = [
        {
            "name": "학습장애_의심_학생",
            "text": """
            영어 단어를 외워도 자꾸 까먹어요. 'beautiful'을 'beatiful'로 쓰거나 
            'necessary'를 'neccessary'로 써요. 친구들은 한 번 보면 기억하는데 
            저는 열 번 써도 헷갈려요. 소리로 들으면 이해는 잘 되는데 읽기가 어려워요. 
            글자가 뒤바뀌어 보이기도 해요. 수학은 괜찮은데 언어 과목만 유독 힘들어요. 
            선생님한테 말하기도 부끄럽고, 부모님은 '더 열심히 하라'고만 하세요.
            """
        },
        {
            "name": "영재_학습자_지루함",
            "text": """
            수학 수업이 너무 쉬워서 지루해요. 선생님이 설명하시는 걸 이미 알고 있어서 
            딴 생각을 하게 돼요. 더 어려운 문제를 풀고 싶은데 '아직 배우지 않았다'고 하세요. 
            집에서 고등학교 수학책을 보고 있는데 미분도 재미있더라구요. 
            친구들은 제가 잘난 척한다고 해서 숨기고 있어요. 
            학교 수업을 안 들어도 시험은 잘 나오는데, 공부 습관이 안 생기는 것 같아서 걱정이에요.
            """
        },
        {
            "name": "시험불안_학습자",
            "text": """
            평소에 연습할 때는 문제를 잘 푸는데 시험만 보면 머리가 하얘져요. 
            시험 전날에는 잠도 안 와요. 시험장에 들어가면 심장이 빨리 뛰고 
            손에 땀이 나요. 아는 문제도 틀리게 돼요. 시간이 부족하다고 생각하면 
            더 긴장돼서 실수를 많이 해요. 모의고사 성적과 실제 시험 성적 차이가 너무 커요. 
            부모님과 선생님 기대가 부담스러워요. 완벽하게 해야 한다는 생각 때문에 
            더 스트레스받는 것 같아요.
            """
        }
    ]
    
    # 특수상황 분석 프롬프트
    special_prompt = """
    다음은 특별한 지원이 필요할 수 있는 학습자의 상황입니다. 
    교육심리학적 관점에서 세밀하게 분석하고 전문적 개입 방안을 제시하세요:

    **진단적 분석:**
    1. 잠재적 학습 특성 또는 어려움 (학습장애, 영재성, 정서적 문제 등)
    2. 구체적 증상 또는 행동 패턴
    3. 학습에 미치는 영향 정도
    4. 조기 개입의 필요성

    **맞춤형 지원 방안:**
    5. 즉시 적용 가능한 교실 내 지원 전략
    6. 가정에서의 지원 방법
    7. 전문가 상담 또는 평가 필요성
    8. 장기적 발달 지원 계획

    **환경적 고려사항:**
    9. 동료 관계 및 사회적 지원
    10. 교사-학생 상호작용 개선
    11. 평가 방식의 조정 필요성
    12. 개별화 교육 계획 수립

    각 분석은 구체적 근거와 함께 실행 가능한 솔루션을 포함해야 합니다.
    """
    
    print("🎯 특수 교육 상황 분석")
    print("=" * 50)
    
    for i, case in enumerate(special_cases, 1):
        print(f"\n🔍 [{i}] {case['name']} 분석")
        print("-" * 30)
        
        result = lx.extract(
            text_or_documents=case['text'],
            prompt_description=special_prompt,
            examples=[
                # 특수상황 예시
                lx.data.ExampleData(
                    text="글자를 읽을 때 'p'와 'q'를 자주 헷갈려요. 단어를 거꾸로 읽기도 해요.",
                    extractions=[
                        lx.data.Extraction(
                            extraction_class="학습특성_의심",
                            extraction_text="글자를 읽을 때 'p'와 'q'를 자주 헷갈려요",
                            attributes={
                                "의심영역": "읽기장애_난독증",
                                "증상": "문자인식_혼동",
                                "전문평가": "필요",
                                "긴급도": "높음"
                            }
                        ),
                        lx.data.Extraction(
                            extraction_class="즉시지원전략",
                            extraction_text="문자인식 혼동",
                            attributes={
                                "전략": "멀티센서리_접근",
                                "도구": "색깔_코딩_글꼴변경",
                                "환경": "조용한_개별공간",
                                "시간": "충분한_읽기시간_제공"
                            }
                        )
                    ]
                )
            ],
            model_id="gemini-2.5-flash",
            api_key=api_key,
            temperature=0.2  # 더 신중한 분석
        )
        
        print("📋 전문적 분석 결과:")
        if result.extractions:
            for ext in result.extractions:
                print(f"  🏷️ {ext.extraction_class}")
                print(f"     📄 내용: {ext.extraction_text[:80]}...")
                if ext.attributes:
                    print("     📊 상세 분석:")
                    for key, value in ext.attributes.items():
                        print(f"        • {key}: {value}")
                print()
        
        # 특수 시나리오 시각화
        filename = f"special_{i}_{case['name']}"
        lx.io.save_annotated_documents([result], output_dir=".", output_name=f"{filename}.jsonl")
        html_content = lx.visualize(f"{filename}.jsonl")
        with open(f"{filename}.html", "w", encoding="utf-8") as f:
            f.write(html_content)
        
        print(f"✅ 전문 분석 시각화: {filename}.html")
    
    print(f"\n📚 전체 분석 결과 요약:")
    print("   🎓 일반 학습자 분석: analysis_*.html")  
    print("   🎯 특수 상황 분석: special_*.html")
    print("\n🖱️  모든 특수 분석 보기:")
    print("   Get-ChildItem special_*.html | ForEach-Object { start $_.Name }")

if __name__ == "__main__":
    asyncio.run(special_scenarios_analysis())
