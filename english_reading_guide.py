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

async def english_reading_guide_generator():
    """영어 독해 완전 분석 가이드 생성기"""
    
    load_env()
    import langextract as lx
    
    api_key = os.environ.get("LANGEXTRACT_API_KEY")
    
    # 다양한 수준의 영어 지문들
    reading_passages = [
        {
            "level": "중급 - 과학 기사",
            "title": "Climate Change and Ocean Currents",
            "text": """
            Climate change is fundamentally altering ocean currents around the world, 
            with potentially catastrophic consequences for weather patterns and marine ecosystems. 
            Recent studies conducted by marine biologists at prestigious universities have revealed 
            that the Atlantic Meridional Overturning Circulation (AMOC), which includes the Gulf Stream, 
            has weakened by approximately 11% since the mid-20th century. This phenomenon occurs 
            because rising global temperatures cause polar ice to melt, introducing vast quantities 
            of fresh water into the ocean. Since fresh water is less dense than salt water, 
            it disrupts the delicate balance that drives these massive oceanic conveyor belts. 
            The implications are far-reaching: Northern Europe could experience significantly 
            colder winters, while tropical regions might face more intense hurricanes. 
            Furthermore, marine life that depends on nutrient-rich waters brought by these currents 
            could face extinction if the trend continues unabated.
            """
        },
        {
            "level": "고급 - 철학 에세이",  
            "title": "The Paradox of Choice in Modern Society",
            "text": """
            In contemporary society, the proliferation of choices—from career paths to consumer goods—
            ostensibly represents the pinnacle of personal freedom and self-determination. 
            However, psychologist Barry Schwartz argues that this abundance of options paradoxically 
            leads to increased anxiety, decision paralysis, and diminished satisfaction with outcomes. 
            The phenomenon, dubbed the "paradox of choice," manifests in various aspects of modern life. 
            Consider the seemingly mundane task of selecting breakfast cereal: supermarket aisles 
            now feature hundreds of varieties, each promising unique health benefits or flavor profiles. 
            Rather than empowering consumers, this cornucopia of options often overwhelms them, 
            leading to what Schwartz terms "choice overload." Moreover, when individuals finally 
            make a decision, they frequently experience buyer's remorse, wondering whether alternative 
            choices might have yielded superior results. This psychological burden is compounded 
            by the "opportunity cost" of foregone alternatives, creating a perpetual state of regret 
            and dissatisfaction that undermines the very autonomy that choice was meant to provide.
            """
        },
        {
            "level": "초중급 - 문화 소개",
            "title": "Korean Traditional Festivals",
            "text": """
            Korea has many beautiful traditional festivals that reflect its rich cultural heritage. 
            One of the most important celebrations is Chuseok, also known as Korean Thanksgiving. 
            During this three-day holiday, families gather together to honor their ancestors 
            and share traditional foods like songpyeon, small rice cakes filled with sweet ingredients. 
            Another significant festival is the Lantern Festival, which takes place during Buddha's birthday. 
            People hang colorful paper lanterns in temples and homes, creating a magical atmosphere 
            throughout the country. The lanterns come in various shapes and sizes, from simple 
            round ones to elaborate designs shaped like animals or flowers. Children especially 
            enjoy making their own lanterns at school and participating in lantern parades. 
            These festivals are not just entertainment; they serve as important links to Korea's past, 
            helping younger generations understand and appreciate their cultural roots while bringing 
            communities together in celebration.
            """
        }
    ]
    
    # 고도화된 독해 분석 프롬프트
    comprehensive_reading_prompt = """
    다음 영어 지문을 교육적 관점에서 완전히 분석하여 독해 가이드를 생성하세요:

    **어휘 및 표현 분석:**
    1. 핵심 어휘 (주제 관련 중요 단어)
    2. 고급 어휘 (학습자가 어려워할 단어)  
    3. 구동사 및 관용표현
    4. 학술적/전문적 용어
    5. 동의어 및 유의어 관계

    **문법 및 구문 분석:**
    6. 복잡한 문장 구조 (관계절, 분사구문 등)
    7. 시제 사용 패턴
    8. 수동태 및 능동태 전환
    9. 연결어 및 담화 표지
    10. 문법적 어려움 포인트

    **내용 및 구조 분석:**
    11. 주제문 (Topic sentence)
    12. 뒷받침 세부사항 (Supporting details)
    13. 결론 및 요약문
    14. 논리적 전개 구조
    15. 단락별 핵심 내용

    **독해 전략 및 기법:**
    16. 문맥을 통한 어휘 추론 지점
    17. 스키마 활성화 필요 배경지식
    18. 추론 및 함축 의미
    19. 비판적 사고 포인트
    20. 요약 및 정리 전략

    **학습자 지원:**
    21. 단계별 읽기 순서 제안
    22. 이해도 점검 질문
    23. 확장 학습 연결점
    24. 공통 오해 지점 및 주의사항

    각 분석 항목은 구체적인 텍스트 근거와 함께 학습자가 실제 활용할 수 있는 방법을 포함하세요.
    """
    
    # 정교한 독해 분석 예시들
    sophisticated_reading_examples = [
        lx.data.ExampleData(
            text="""
            The scientist conducted extensive research on renewable energy sources, 
            particularly focusing on solar panel efficiency. However, the initial results 
            were disappointing, leading her to reconsider her hypothesis.
            """,
            extractions=[
                lx.data.Extraction(
                    extraction_class="핵심어휘",
                    extraction_text="extensive research",
                    attributes={
                        "의미": "광범위한_연구",
                        "품사": "형용사_명사",
                        "난이도": "중급",
                        "동의어": "comprehensive_study, thorough_investigation"
                    }
                ),
                lx.data.Extraction(
                    extraction_class="복잡문장구조",
                    extraction_text="particularly focusing on solar panel efficiency",
                    attributes={
                        "구조유형": "분사구문_부사절",
                        "기능": "부가설명_구체화",
                        "학습포인트": "콤마_후_현재분사구문",
                        "해석순서": "특히_태양전지판_효율성에_초점을_맞춰"
                    }
                ),
                lx.data.Extraction(
                    extraction_class="논리연결어",
                    extraction_text="However",
                    attributes={
                        "연결유형": "대조_전환",
                        "문맥기능": "예상과_다른_결과_도입",
                        "독해전략": "이전내용과_반대상황_예상",
                        "유사표현": "Nevertheless, On_the_contrary, But"
                    }
                ),
                lx.data.Extraction(
                    extraction_class="문맥추론어휘",
                    extraction_text="disappointing",
                    attributes={
                        "추론단서": "However로_시작하는_대조문맥",
                        "감정_뉘앙스": "부정적_실망감",
                        "학습전략": "앞뒤_문맥으로_의미_파악",
                        "확장어휘": "frustrating, unsatisfactory, discouraging"
                    }
                ),
                lx.data.Extraction(
                    extraction_class="주제문_식별",
                    extraction_text="The scientist conducted extensive research on renewable energy sources",
                    attributes={
                        "문장기능": "주제문_topic_sentence",
                        "핵심내용": "과학자의_재생에너지_연구",
                        "독해전략": "첫문장에서_전체_내용_예측",
                        "뒷받침요소": "research_focus, results, conclusion"
                    }
                )
            ]
        ),
        lx.data.ExampleData(
            text="""
            Although technology has revolutionized communication, critics argue that 
            it has simultaneously eroded face-to-face interpersonal skills, 
            creating a generation more comfortable with screens than with real human interaction.
            """,
            extractions=[
                lx.data.Extraction(
                    extraction_class="고급문법구조",
                    extraction_text="Although technology has revolutionized communication",
                    attributes={
                        "문법패턴": "양보절_Although_완료시제",
                        "논리관계": "인정하지만_반대의견_이어짐",
                        "독해전략": "주절에서_진짜_주장_확인",
                        "문장변환": "Technology_has_revolutionized_communication_but..."
                    }
                ),
                lx.data.Extraction(
                    extraction_class="학술어휘",
                    extraction_text="simultaneously eroded",
                    attributes={
                        "어휘수준": "고급_학술용어",
                        "의미": "동시에_서서히_파괴했다",
                        "비유적표현": "물리적_침식→추상적_약화",
                        "학습가치": "학술글쓰기_필수어휘"
                    }
                ),
                lx.data.Extraction(
                    extraction_class="논증구조",
                    extraction_text="critics argue that",
                    attributes={
                        "담화기능": "반대의견_제시",
                        "객관성": "작가_직접주장_아닌_인용",
                        "비판적사고": "누가_왜_이런_주장을_하는지_생각",
                        "확장표현": "opponents_claim, skeptics_maintain"
                    }
                ),
                lx.data.Extraction(
                    extraction_class="문맥추론_관용표현",
                    extraction_text="more comfortable with screens than with real human interaction",
                    attributes={
                        "함축의미": "디지털_세대의_소통방식_변화",
                        "대조구조": "screens_vs_real_interaction",
                        "사회문제": "기술발달의_부작용",
                        "토론포인트": "기술이_인간관계에_미치는_영향"
                    }
                )
            ]
        )
    ]
    
    print("📚 AI 영어 독해 가이드 생성기")
    print("=" * 60)
    
    all_guides = []
    
    for i, passage in enumerate(reading_passages, 1):
        print(f"\n📖 [{i}] {passage['level']} - {passage['title']}")
        print("-" * 50)
        print(f"📄 지문 미리보기: {passage['text'][:150]}...\n")
        
        result = lx.extract(
            text_or_documents=passage['text'],
            prompt_description=comprehensive_reading_prompt,
            examples=sophisticated_reading_examples,
            model_id="gemini-2.5-flash",
            api_key=api_key,
            temperature=0.3,
            max_char_buffer=6000,  # 긴 지문 처리
            extraction_passes=2    # 더 정확한 분석
        )
        
        print("🔍 독해 가이드 분석 결과:")
        if result.extractions:
            # 카테고리별 정리
            guide_categories = {}
            for ext in result.extractions:
                category = ext.extraction_class.split('_')[0] if '_' in ext.extraction_class else ext.extraction_class
                if category not in guide_categories:
                    guide_categories[category] = []
                guide_categories[category].append(ext)
            
            # 중요도 순서로 카테고리 정렬
            priority_order = ['핵심어휘', '고급어휘', '복잡문장구조', '주제문', '논리연결어', '문맥추론', '논증구조']
            
            for category in priority_order:
                if category in guide_categories:
                    print(f"\n  📌 {category.upper()} 가이드:")
                    for ext in guide_categories[category][:3]:  # 상위 3개만 표시
                        print(f"    🎯 '{ext.extraction_text[:60]}...'")
                        if ext.attributes:
                            # 중요 속성만 선별 표시
                            key_attrs = ['의미', '독해전략', '학습포인트', '문맥기능']
                            for attr_key in key_attrs:
                                if attr_key in ext.attributes:
                                    print(f"       ├─ {attr_key}: {ext.attributes[attr_key]}")
                        print()
            
            # 기타 카테고리
            other_categories = {k: v for k, v in guide_categories.items() if k not in priority_order}
            if other_categories:
                print(f"  📚 추가 분석 요소: {', '.join(other_categories.keys())}")
        
        # 각 지문별 독해 가이드 시각화 생성
        guide_filename = f"reading_guide_{i}_{passage['level'][:4].replace(' ', '_')}"
        
        # JSONL 저장
        lx.io.save_annotated_documents(
            [result], 
            output_dir=".", 
            output_name=f"{guide_filename}.jsonl"
        )
        
        # HTML 시각화 생성 (독해 가이드 특화)
        html_content = lx.visualize(f"{guide_filename}.jsonl", 
                                   animation_speed=2.0,  # 독해를 위해 느리게
                                   show_legend=True)
        
        with open(f"{guide_filename}.html", "w", encoding="utf-8") as f:
            f.write(html_content)
        
        print(f"✅ 독해 가이드 생성: {guide_filename}.html")
        all_guides.append(guide_filename)
    
    # 종합 독해 가이드 활용법 생성
    usage_guide = create_reading_guide_manual()
    
    print("\n" + "=" * 60)
    print("🎓 영어 독해 가이드 활용법:")
    print(usage_guide)
    
    print(f"\n📚 생성된 독해 가이드 파일들:")
    for guide in all_guides:
        print(f"   📖 {guide}.html")
    
    print(f"\n🖱️  독해 가이드 사용법:")
    print("   1. 개별 가이드: start reading_guide_1_중급.html")
    print("   2. 모든 가이드: Get-ChildItem reading_guide_*.html | ForEach-Object { start $_.Name }")
    print("   3. 단계별 학습: 초중급 → 중급 → 고급 순서로 진행")
    
    return all_guides

def create_reading_guide_manual():
    """독해 가이드 사용 매뉴얼"""
    return """
    📋 독해 가이드 활용 전략:
    
    🔄 1단계: 전체 훑어보기 (Skimming)
       - 시각화에서 주제문과 결론문 먼저 확인
       - 전체 구조와 흐름 파악
    
    🔍 2단계: 세부 분석 (Scanning)  
       - 핵심어휘와 고급어휘 집중 학습
       - 복잡한 문장구조 단계별 분석
    
    🧠 3단계: 심화 이해 (Deep Reading)
       - 논리연결어를 통한 논증구조 파악
       - 문맥추론 연습으로 어휘력 확장
    
    💡 4단계: 적용 및 확장 (Application)
       - 학습한 표현을 활용한 요약 작성
       - 유사 주제 텍스트로 연습 확장
    """

if __name__ == "__main__":
    guides = asyncio.run(english_reading_guide_generator())
    print(f"\n🎉 총 {len(guides)}개의 영어 독해 가이드 생성 완료!")
    print("🌟 혁신적인 AI 기반 독해 학습을 시작하세요!")
