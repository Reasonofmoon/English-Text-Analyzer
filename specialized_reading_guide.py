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

async def create_specialized_reading_strategies():
    """특수 목적 독해 전략 생성"""
    
    load_env()
    import langextract as lx
    
    api_key = os.environ.get("LANGEXTRACT_API_KEY")
    
    # 특수 목적 지문들
    specialized_texts = [
        {
            "type": "학술논문_초록",
            "purpose": "대학생/대학원생 논문 읽기",
            "text": """
            Abstract: This study investigates the efficacy of machine learning algorithms 
            in predicting climate change patterns through the analysis of oceanographic data 
            spanning three decades. We employed a hybrid approach combining convolutional 
            neural networks (CNNs) with long short-term memory (LSTM) networks to process 
            both spatial and temporal features of sea surface temperature anomalies. 
            Our methodology involved preprocessing satellite imagery data from NOAA databases, 
            implementing data augmentation techniques to enhance model robustness, 
            and conducting extensive hyperparameter optimization using Bayesian methods. 
            Results indicate a 23% improvement in prediction accuracy compared to traditional 
            statistical models, with particularly strong performance in forecasting 
            El Niño and La Niña events. The implications of this research extend beyond 
            meteorology, offering potential applications in agricultural planning, 
            disaster preparedness, and renewable energy optimization.
            """
        },
        {
            "type": "뉴스기사_분석",
            "purpose": "시사영어 및 비판적 읽기",
            "text": """
            Tech Giant's New AI Chatbot Raises Privacy Concerns Among Experts
            
            Silicon Valley-based MegaCorp unveiled its latest artificial intelligence chatbot yesterday, 
            claiming it represents a "revolutionary leap" in conversational AI technology. 
            However, privacy advocates are sounding alarm bells over the company's data collection practices. 
            The chatbot, which can engage in human-like conversations on virtually any topic, 
            requires users to provide personal information including email addresses, 
            location data, and conversation histories. Dr. Sarah Chen, a cybersecurity expert 
            at Stanford University, warns that "while the technology is impressive, 
            users should be extremely cautious about what information they share." 
            MegaCorp's spokesperson defended the data collection, stating it's necessary 
            for improving the chatbot's performance. Critics, however, argue that the company 
            has a history of prioritizing profits over user privacy, citing last year's 
            $2.8 billion settlement over unauthorized data sharing. The chatbot is expected 
            to launch globally next month, pending regulatory approval in several countries.
            """
        },
        {
            "type": "문학작품_분석",
            "purpose": "영미문학 독해 및 해석",
            "text": """
            The old man sat by the window, watching the rain trace lazy patterns 
            down the glass. Each droplet seemed to carry with it a memory—
            some bright, others shadowed with regret. He had spent forty years 
            in this house, forty years watching seasons change beyond this very window. 
            The garden, once his wife's pride and joy, now lay dormant under 
            autumn's gray blanket. Weeds had claimed the rose bushes she had tended 
            so carefully, their thorns now guarding nothing but empty soil. 
            He pressed his weathered palm against the cool glass, and for a moment, 
            he could almost see her there, kneeling among the flowers, 
            her laughter mixing with the sound of summer rain. 
            But the vision faded as quickly as it had come, leaving him alone 
            with the persistent drumming of water against the window 
            and the weight of years he could never reclaim.
            """
        }
    ]
    
    # 특수 목적별 분석 프롬프트
    specialized_prompt = """
    다음 지문을 특수 목적 독해 관점에서 전문적으로 분석하세요:

    **장르별 특성 분석:**
    1. 텍스트 유형별 구조와 특징
    2. 목적에 맞는 읽기 전략
    3. 장르 특화 어휘 및 표현
    4. 독자가 알아야 할 배경지식

    **비판적 읽기 요소:**
    5. 작가의 관점과 편향성
    6. 논증의 논리성과 근거
    7. 함축적 의미와 숨겨진 메시지
    8. 반박 가능한 지점들

    **언어 기능 분석:**
    9. 설득, 정보전달, 감정표현 등 언어기능
    10. 수사법과 문체적 특징
    11. 어조와 분위기 조성 기법
    12. 독자와의 관계 설정 방식

    **실용적 활용법:**
    13. 핵심 정보 빠른 추출법
    14. 요약 및 정리 전략
    15. 추가 학습 방향 제시
    16. 유사 텍스트 접근법

    각 분석은 해당 장르의 특성을 반영한 구체적이고 실용적인 가이드를 포함하세요.
    """
    
    print("🎯 특수 목적 영어 독해 전략 생성")
    print("=" * 50)
    
    for i, text_data in enumerate(specialized_texts, 1):
        print(f"\n📚 [{i}] {text_data['type']} 독해 전략")
        print(f"🎯 목적: {text_data['purpose']}")
        print("-" * 40)
        
        result = lx.extract(
            text_or_documents=text_data['text'],
            prompt_description=specialized_prompt,
            examples=[
                # 특수 목적 독해 예시
                lx.data.ExampleData(
                    text="The results of this experiment strongly suggest that...",
                    extractions=[
                        lx.data.Extraction(
                            extraction_class="학술텍스트_특징",
                            extraction_text="strongly suggest",
                            attributes={
                                "기능": "주장의_확신도_표현",
                                "학술적_헤지": "완전한_확신_피하는_표현",
                                "독해전략": "결론의_강도_파악",
                                "유사표현": "indicate, demonstrate, imply"
                            }
                        )
                    ]
                )
            ],
            model_id="gemini-2.5-flash",
            api_key=api_key,
            temperature=0.25  # 정확한 분석을 위해
        )
        
        print("📋 전문 독해 전략:")
        if result.extractions:
            strategy_types = {}
            for ext in result.extractions:
                category = ext.extraction_class.split('_')[0]
                if category not in strategy_types:
                    strategy_types[category] = []
                strategy_types[category].append(ext)
            
            for category, extractions in strategy_types.items():
                print(f"\n  🔍 {category.upper()} 전략:")
                for ext in extractions[:2]:  # 상위 2개
                    print(f"    ✓ {ext.extraction_text[:50]}...")
                    if ext.attributes:
                        for key, value in ext.attributes.items():
                            if key in ['기능', '독해전략', '활용법']:
                                print(f"      └─ {key}: {value}")
        
        # 특수 목적 독해 가이드 시각화
        filename = f"specialized_{i}_{text_data['type']}"
        lx.io.save_annotated_documents([result], output_dir=".", output_name=f"{filename}.jsonl")
        html_content = lx.visualize(f"{filename}.jsonl", animation_speed=3.0)  # 느린 속도로 정독
        
        with open(f"{filename}.html", "w", encoding="utf-8") as f:
            f.write(html_content)
        
        print(f"✅ 전문 독해 가이드: {filename}.html")
    
    print(f"\n🎓 특수 목적 독해 가이드 완성!")
    print("📖 생성된 전문 가이드:")
    print("   • specialized_1_학술논문_초록.html")
    print("   • specialized_2_뉴스기사_분석.html") 
    print("   • specialized_3_문학작품_분석.html")

if __name__ == "__main__":
    asyncio.run(create_specialized_reading_strategies())
