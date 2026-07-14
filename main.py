import streamlit as st

# ----------------------------
# 데이터: MBTI별 직업 & 포켓몬 추천
# ----------------------------
mbti_data = {
    "INTJ": {
        "description": "전략가 (Architect)",
        "jobs": ["전략 컨설턴트", "데이터 과학자", "건축가", "연구원"],
        "pokemon": {
            "name": "메타몽 (Ditto)",
            "id": 132,
            "reason": "치밀하고 분석적인 성향이 상황에 맞게 변신하는 메타몽과 잘 어울려요."
        }
    },
    "INTP": {
        "description": "논리학자 (Logician)",
        "jobs": ["연구원", "프로그래머", "물리학자", "철학자"],
        "pokemon": {
            "name": "고오스 (Gastly)",
            "id": 92,
            "reason": "독창적이고 호기심 많은 사고방식이 신비로운 고오스와 닮았어요."
        }
    },
    "ENTJ": {
        "description": "통솔자 (Commander)",
        "jobs": ["CEO", "경영 컨설턴트", "변호사", "정치인"],
        "pokemon": {
            "name": "리자몽 (Charizard)",
            "id": 6,
            "reason": "강한 카리스마와 리더십이 리자몽의 위엄과 잘 맞아요."
        }
    },
    "ENTP": {
        "description": "변론가 (Debater)",
        "jobs": ["창업가", "마케터", "변호사", "저널리스트"],
        "pokemon": {
            "name": "치렁이 (Alakazam)",
            "id": 65,
            "reason": "재치있고 논쟁을 즐기는 성향이 지적인 치렁이와 어울려요."
        }
    },
    "INFJ": {
        "description": "옹호자 (Advocate)",
        "jobs": ["심리상담사", "작가", "사회복지사", "인권운동가"],
        "pokemon": {
            "name": "뮤 (Mew)",
            "id": 151,
            "reason": "신비롭고 통찰력 있는 성향이 뮤의 특별한 존재감과 닮았어요."
        }
    },
    "INFP": {
        "description": "중재자 (Mediator)",
        "jobs": ["작가", "예술가", "심리상담사", "번역가"],
        "pokemon": {
            "name": "이브이 (Eevee)",
            "id": 133,
            "reason": "다양한 가능성을 지닌 순수한 감성이 이브이와 잘 맞아요."
        }
    },
    "ENFJ": {
        "description": "선도자 (Protagonist)",
        "jobs": ["교사", "코치", "HR 매니저", "정치인"],
        "pokemon": {
            "name": "루카리오 (Lucario)",
            "id": 448,
            "reason": "타인을 이끌고 돕는 따뜻한 리더십이 루카리오와 닮았어요."
        }
    },
    "ENFP": {
        "description": "활동가 (Campaigner)",
        "jobs": ["마케터", "이벤트 기획자", "배우", "크리에이터"],
        "pokemon": {
            "name": "피카츄 (Pikachu)",
            "id": 25,
            "reason": "활발하고 사교적인 에너지가 피카츄의 밝은 매력과 잘 어울려요."
        }
    },
    "ISTJ": {
        "description": "논리주의자 (Logistician)",
        "jobs": ["회계사", "공무원", "은행원", "품질관리자"],
        "pokemon": {
            "name": "딱구리 (Onix)",
            "id": 95,
            "reason": "신뢰할 수 있고 꾸준한 성향이 단단한 딱구리와 잘 맞아요."
        }
    },
    "ISFJ": {
        "description": "수호자 (Defender)",
        "jobs": ["간호사", "사회복지사", "초등교사", "행정직"],
        "pokemon": {
            "name": "구구 (Pidgey)→피죤투",
            "id": 18,
            "reason": "성실하고 보호본능이 강한 성향이 헌신적인 성격과 잘 어울려요."
        }
    },
    "ESTJ": {
        "description": "경영자 (Executive)",
        "jobs": ["관리자", "군인", "프로젝트 매니저", "판사"],
        "pokemon": {
            "name": "único 마기라스 (Tyranitar)",
            "id": 248,
            "reason": "강한 통솔력과 체계적인 성향이 마기라스의 강력함과 닮았어요."
        }
    },
    "ESFJ": {
        "description": "집정관 (Consul)",
        "jobs": ["교사", "간호사", "이벤트 매니저", "영업직"],
        "pokemon": {
            "name": "또가스 (Wigglytuff)",
            "id": 40,
            "reason": "사교적이고 배려심 많은 성향이 푸근한 매력과 잘 맞아요."
        }
    },
    "ISTP": {
        "description": "만능재주꾼 (Virtuoso)",
        "jobs": ["엔지니어", "파일럿", "정비사", "응급구조사"],
        "pokemon": {
            "name": "쏘드라 (Scyther)",
            "id": 123,
            "reason": "실용적이고 냉철한 문제해결 능력이 날카로운 쏘드라와 닮았어요."
        }
    },
    "ISFP": {
        "description": "모험가 (Adventurer)",
        "jobs": ["디자이너", "예술가", "사진작가", "플로리스트"],
        "pokemon": {
            "name": "라프라스 (Lapras)",
            "id": 131,
            "reason": "온화하고 감성적인 성향이 평화로운 라프라스와 잘 어울려요."
        }
    },
    "ESTP": {
        "description": "사업가 (Entrepreneur)",
        "jobs": ["영업직", "스포츠선수", "트레이더", "이벤트 기획자"],
        "pokemon": {
            "name": "부스터 (Flareon)",
            "id": 136,
            "reason": "열정적이고 행동력이 강한 성향이 불꽃같은 부스터와 닮았어요."
        }
    },
    "ESFP": {
        "description": "연예인 (Entertainer)",
        "jobs": ["연예인", "MC", "이벤트 플래너", "여행 가이드"],
        "pokemon": {
            "name": "또도가스 (Jigglypuff)",
            "id": 39,
            "reason": "밝고 사람들의 이목을 끄는 매력이 인기쟁이 삐삐와 잘 맞아요."
        }
    },
}

# ----------------------------
# Streamlit 앱 UI
# ----------------------------
st.set_page_config(page_title="MBTI 직업 & 포켓몬 추천", page_icon="🎮", layout="centered")

st.title("🔮 MBTI 기반 직업 & 포켓몬 추천기")
st.write("당신의 MBTI를 선택하면, 어울리는 **직업**과 **포켓몬**을 추천해드려요!")

mbti_list = list(mbti_data.keys())
selected_mbti = st.selectbox("당신의 MBTI를 선택하세요", mbti_list)

if selected_mbti:
    data = mbti_data[selected_mbti]
    
    st.markdown("---")
    st.subheader(f"✨ {selected_mbti} - {data['description']}")
    
    # 직업 추천
    st.markdown("### 💼 추천 직업")
    for job in data["jobs"]:
        st.write(f"- {job}")
    
    # 포켓몬 추천
    st.markdown("### 🐾 추천 포켓몬")
    pokemon = data["pokemon"]
    pokemon_id = pokemon["id"]
    image_url = f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/{pokemon_id}.png"
    
    col1, col2 = st.columns([1, 2])
    with col1:
        st.image(image_url, width=200)
    with col2:
        st.write(f"**{pokemon['name']}**")
        st.write(pokemon["reason"])

st.markdown("---")
st.caption("Made with ❤️ using Streamlit")
