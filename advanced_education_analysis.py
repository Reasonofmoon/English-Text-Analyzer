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

async def advanced_education_analysis():
    """고도화된 교육 분석 - 실제 인사이트 제공"""
    
    load_env()
    import langextract as lx
    
    api_key = os.environ.get("LANGEXTRACT_API_KEY")
    
    # 실제적이고 복합적인 학습 시나리오들
    learning_scenarios = [
        {
            "name": "중학생 수학 학습자 - 인지부하 과다",
            "text": """
            오늘 이차방정식을 배웠는데 공식은 외웠지만 언제 써야 하는지 모르겠어요. 
            선생님이 판별식 D=b²-4ac라고 하시는데, 이게 뭘 판별하는 건지 이해가 안 돼요. 
            문제에서 '근과 계수의 관계'라는 말이 나오면 머리가 하얘져요. 
            친구들은 다 이해한 것 같은데 저만 못 따라가는 것 같아서 부끄러워요. 
            집에서 인터넷 강의를 봐도 너무 빨라서 멈추고 다시 보기를 계속 반복해요. 
            수학이 원래 좋아했는데 요즘은 수학 시간이 오는 게 두려워요.
            """
        },
        {
            "name": "고등학생 과학 학습자 - 메타인지 발달",
            "text": """
            화학에서 분자의 극성을 배우고 있는데, 처음에는 단순히 전기음성도 차이만 
            계산하면 되는 줄 알았어요. 그런데 분자의 구조까지 고려해야 한다는 걸 깨달았어요. 
            CO2가 직선형이라서 극성이 상쇄된다는 걸 이해하고 나니까, 왜 선생님이 항상 
            '모양을 그려보라'고 하셨는지 알겠더라구요. 이제 새로운 문제를 만나면 
            일단 루이스 구조부터 그리고, VSEPR 이론으로 모양을 예측한 다음, 
            극성을 판단하는 순서로 접근해요. 이 방법을 다른 단원에도 적용해보니까 
            유기화학도 더 쉬워졌어요. 스스로 공부 방법을 찾은 것 같아서 뿌듯해요.
            """
        },
        {
            "name": "대학생 프로그래밍 학습자 - 딥러닝 좌절",
            "text": """
            머신러닝 수업에서 딥러닝을 배우고 있는데 정말 복잡해요. 
            역전파 알고리즘의 수학적 원리를 이해하려고 3일째 씨름하고 있어요. 
            편미분 연쇄법칙은 알겠는데, 실제 코드에서 어떻게 구현되는지 연결이 안 돼요. 
            TensorFlow 튜토리얼을 따라하면 결과는 나오는데, 내부에서 정확히 
            뭐가 일어나는지 모르니까 응용을 못하겠어요. 팀 프로젝트에서 다른 
            팀원들은 이미 복잡한 모델을 만들고 있는데, 저는 아직 기초도 헷갈려요. 
            이론과 실습 사이의 간격이 너무 커서 어디서부터 다시 시작해야 할지 막막해요. 
            그래도 포기하고 싶지는 않아요. AI 분야에서 일하고 싶거든요.
            """
        }
    ]
    
    # 고도화된 교육 분석 프롬프트
    advanced_prompt = """
    다음 학습자의 텍스트를 교육학적 관점에서 깊이 분석하여 실행 가능한 인사이트를 추출하세요:

    **인지적 분석:**
    1. 인지 부하 수준 (내재적/외재적/생성적 부하)
    2. 개념 이해의 깊이 수준 (표면적/심층적/전이 가능)
    3. 메타인지 전략 사용 정도
    4. 사전 지식과의 연결 상태

    **감정 및 동기 분석:**
    5. 학습 감정 상태 (불안/자신감/흥미/좌절)
    6. 자기효능감 수준
    7. 동기 유형 (내재적/외재적/무동기)
    8. 학습 지속 의지

    **학습 전략 분석:**
    9. 현재 사용 중인 학습 전략의 효과성
    10. 선호하는 정보 처리 방식
    11. 사회적 학습 선호도
    12. 자기조절학습 능력

    **개선 방안:**
    13. 즉시 적용 가능한 구체적 학습 전략
    14. 단계별 학습 계획
    15. 감정적 지원 방안
    16. 장기적 발전 방향

    각 분석 항목에 대해 구체적 근거를 제시하고, 실행 가능한 해결책을 포함하세요.
    """
    
    # 정교한 교육학적 예시들
    sophisticated_examples = [
        lx.data.ExampleData(
            text="""
            미적분 개념이 너무 추상적이어요. 극한이 뭔지는 알겠는데 왜 필요한지 모르겠어요. 
            친구는 직관적으로 이해한다는데 저는 단계별로 논리적으로 설명해달라고 해야 이해돼요. 
            그래프는 도움이 되지만 수식만 나오면 막막해져요. 혼자 공부할 때는 집중이 안 되고 
            스터디 그룹에서 설명을 들을 때가 가장 잘 이해돼요.
            """,
            extractions=[
                lx.data.Extraction(
                    extraction_class="인지부하_분석",
                    extraction_text="극한이 뭔지는 알겠는데 왜 필요한지 모르겠어요",
                    attributes={
                        "부하유형": "외재적_부하",
                        "원인": "개념간_연결_부족",
                        "심각도": "중간",
                        "해결책": "실생활_응용_예시_제공"
                    }
                ),
                lx.data.Extraction(
                    extraction_class="학습스타일_선호",
                    extraction_text="단계별로 논리적으로 설명해달라고 해야 이해돼요",
                    attributes={
                        "인지스타일": "순차적_분석적",
                        "정보처리": "단계별_논리적",
                        "효과성": "높음",
                        "맞춤전략": "구조화된_설명_순서"
                    }
                ),
                lx.data.Extraction(
                    extraction_class="사회적학습_선호",
                    extraction_text="스터디 그룹에서 설명을 들을 때가 가장 잘 이해돼요",
                    attributes={
                        "학습맥락": "협력학습",
                        "역할": "학습자_수혜자",
                        "효과성": "매우높음",
                        "권장사항": "정기적_스터디그룹_참여"
                    }
                ),
                lx.data.Extraction(
                    extraction_class="자기조절학습_어려움",
                    extraction_text="혼자 공부할 때는 집중이 안 돼요",
                    attributes={
                        "문제영역": "주의집중_조절",
                        "자기효능감": "낮음",
                        "해결전략": "환경구조화_시간관리",
                        "지원필요": "자기조절_기술_훈련"
                    }
                ),
                lx.data.Extraction(
                    extraction_class="메타인지_발달수준",
                    extraction_text="그래프는 도움이 되지만 수식만 나오면 막막해져요",
                    attributes={
                        "메타인지수준": "중간",
                        "자기인식": "학습선호도_파악",
                        "전략사용": "시각적_도구_활용",
                        "개선방향": "수식_시각화_연결훈련"
                    }
                )
            ]
        ),
        lx.data.ExampleData(
            text="""
            처음에는 프로그래밍이 단순히 문법만 외우면 되는 줄 알았어요. 하지만 
            알고리즘 문제를 풀면서 논리적 사고가 더 중요하다는 걸 깨달았어요. 
            이제 문제를 보면 먼저 손으로 풀어보고, 그 다음에 코드로 옮겨요. 
            디버깅할 때도 예전에는 무작정 코드를 고쳤는데, 지금은 예상 결과와 
            실제 결과를 비교해서 어디서 틀렸는지 추론해요. 실수를 통해 배우는 게 
            많다는 것도 알게 됐어요.
            """,
            extractions=[
                lx.data.Extraction(
                    extraction_class="개념이해_심화",
                    extraction_text="프로그래밍이 단순히 문법만 외우면 되는 줄 알았어요",
                    attributes={
                        "이해수준_변화": "표면적→심층적",
                        "인식전환": "암기→사고중심",
                        "메타인지": "높음",
                        "성장마인드셋": "발달"
                    }
                ),
                lx.data.Extraction(
                    extraction_class="문제해결전략_발달",
                    extraction_text="문제를 보면 먼저 손으로 풀어보고, 그 다음에 코드로 옮겨요",
                    attributes={
                        "전략유형": "단계적_접근",
                        "추상화능력": "높음",
                        "효과성": "매우높음",
                        "자기개발": "능동적_전략수정"
                    }
                ),
                lx.data.Extraction(
                    extraction_class="메타인지전략_고도화",
                    extraction_text="예상 결과와 실제 결과를 비교해서 어디서 틀렸는지 추론해요",
                    attributes={
                        "메타인지기능": "모니터링_조절",
                        "반성적사고": "체계적",
                        "오류분석": "논리적_접근",
                        "학습효과": "높음"
                    }
                ),
                lx.data.Extraction(
                    extraction_class="실패내성_발달",
                    extraction_text="실수를 통해 배우는 게 많다는 것도 알게 됐어요",
                    attributes={
                        "실패인식": "학습기회",
                        "성장마인드셋": "매우높음",
                        "회복탄력성": "우수",
                        "지속학습의지": "강함"
                    }
                )
            ]
        )
    ]
    
    print("🎓 고도화된 교육 인사이트 분석")
    print("=" * 60)
    
    for i, scenario in enumerate(learning_scenarios, 1):
        print(f"\n📊 [{i}] {scenario['name']}")
        print("-" * 50)
        print(f"📝 학습 상황:\n{scenario['text'][:200]}...\n")
        
        result = lx.extract(
            text_or_documents=scenario['text'],
            prompt_description=advanced_prompt,
            examples=sophisticated_examples,
            model_id="gemini-2.5-flash",
            api_key=api_key,
            temperature=0.3,  # 더 일관된 분석을 위해
            max_char_buffer=4000  # 긴 텍스트 처리
        )
        
        print("🔍 심화 분석 결과:")
        if result.extractions:
            # 카테고리별로 정리
            categories = {}
            for ext in result.extractions:
                category = ext.extraction_class.split('_')[0] if '_' in ext.extraction_class else ext.extraction_class
                if category not in categories:
                    categories[category] = []
                categories[category].append(ext)
            
            for category, extractions in categories.items():
                print(f"\n  🏷️ {category.upper()} 분석:")
                for ext in extractions:
                    print(f"    📌 {ext.extraction_class}: '{ext.extraction_text[:100]}...'")
                    if ext.attributes:
                        for key, value in ext.attributes.items():
                            print(f"       ├─ {key}: {value}")
                    print()
        
        # 각 시나리오별로 별도 시각화 생성
        scenario_filename = f"analysis_{i}_{scenario['name'][:10].replace(' ', '_')}"
        
        # JSONL 저장
        lx.io.save_annotated_documents(
            [result], 
            output_dir=".", 
            output_name=f"{scenario_filename}.jsonl"
        )
        
        # HTML 시각화 생성
        html_content = lx.visualize(f"{scenario_filename}.jsonl")
        with open(f"{scenario_filename}.html", "w", encoding="utf-8") as f:
            f.write(html_content)
        
        print(f"✅ 시각화 생성: {scenario_filename}.html")
    
    print("\n" + "=" * 60)
    print("🎯 생성된 심화 분석 시각화 파일들:")
    
    import glob
    html_files = glob.glob("analysis_*.html")
    for html_file in html_files:
        print(f"   📄 {html_file}")
    
    print(f"\n🖱️  모든 파일 보기:")
    print("   1. 개별 파일: start analysis_1_중학생.html")
    print("   2. 전체 파일: for %f in (analysis_*.html) do start %f")
    
    return html_files

if __name__ == "__main__":
    html_files = asyncio.run(advanced_education_analysis())
    print(f"\n🎉 {len(html_files)}개 고도화된 교육 분석 완료!")
