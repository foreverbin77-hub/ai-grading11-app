import re
import streamlit as st

# ==========================================
# 1. 페이지 기본 설정
# ==========================================
st.set_page_config(
    page_title="2회고사 대비 서논술형 자동 채점 시스템",
    page_icon="📝",
    layout="wide",
)

st.title("📝 국어과 서·논술형 문항 자동 채점 시스템")
st.caption(
    "성취기준 [9국03-01], [9국06-03] 기반 모의 문항 자동 채점 및 피드백 프로그램"
)

# 사이드바 세트 선택
set_option = st.sidebar.selectbox(
    "채점할 문제 세트를 선택하세요",
    [
        "세트 1: 과제 난이도와 학습 전략",
        "세트 2: 정전기의 특징",
        "세트 3: AI 그림과 예술의 가치",
    ],
)

st.markdown("---")


# ==========================================
# 2. 채점 로직 함수 정의
# ==========================================


# ----- [세트 1 채점 함수] -----
def grade_set_1(q1_a, q1_b, q1_c, q2_1, q2_2, q3_1_a, q3_1_eff, q3_2_b, q3_2_eff):
    score = 0
    feedback = []

    # [문항 1] 총 3점
    s1 = 0
    if any(k in q1_a for k in ["쉬운", "쉬운 과제", "노력", "친숙", "낮은 난이도"]):
        s1 += 1
    else:
        feedback.append(
            "1번 (1) ㉠: '쉬운 과제' 또는 '노력이 적게 드는 과제'의 의미가 부족합니다."
        )

    if "혼자" in q1_b and any(
        k in q1_b for k in ["집중", "연습", "시간", "공부", "차분"]
    ):
        s1 += 1
    else:
        feedback.append(
            "1번 (2) ㉡: '혼자 차분히 집중한다'는 의미가 명확히 드러나지 않았습니다."
        )

    if "사회적 억제" in q1_c.replace(" ", ""):
        s1 += 1
    else:
        feedback.append("1번 (3) ㉢: 정확한 용어인 '사회적 억제'를 입력해야 합니다.")

    score += s1

    # [문항 2] 총 4점
    s2 = 0
    m1_has_kw = any(k in q2_1 for k in ["쉬운", "친숙", "도서관", "커피숍", "함께"])
    m1_has_method = any(
        k in q2_1 for k in ["예시", "예를 들어", "대조", "달리", "비교", "구분"]
    )
    if m1_has_kw and m1_has_method:
        s2 += 2
    else:
        feedback.append(
            "2번 (1): 지문의 내용(쉬운 과제/환경)과 적절한 설명 방법(표현/명칭)이 갖춰지지 않았습니다."
        )

    m2_has_kw = any(k in q2_2 for k in ["어려운", "도전", "혼자", "집중"])
    m2_has_method = any(
        k in q2_2 for k in ["대조", "반면", "인과", "때문에", "예시"]
    )
    if m2_has_kw and m2_has_method:
        s2 += 2
    else:
        feedback.append(
            "2번 (2): 어렵고 복잡한 과제의 특성과 그에 맞는 설명 방법 구성이 부족합니다."
        )

    score += s2

    # [문항 3] 총 6점
    s3 = 0
    v_has_plan = any(
        k in q3_1_a for k in ["혼자", "방", "공간", "독립", "인물", "클로즈업"]
    )
    v_has_eff = any(
        k in q3_1_eff for k in ["효율", "집중", "어려운", "방해", "시각"]
    )
    if v_has_plan and v_has_eff:
        s3 += 3
    elif v_has_plan or v_has_eff:
        s3 += 1.5
        feedback.append(
            "3번 (1) 시각: 연출 계획 또는 지문 근거 기반 효과 서술 중 일부가 부족합니다."
        )
    else:
        feedback.append(
            "3번 (1) 시각: [장면 1]과 대비되는 차분한 혼자만의 연출과 효과 서술이 필요합니다."
        )

    a_has_plan = any(
        k in q3_2_b
        for k in ["잔잔", "차분", "고요", "정적", "클래식", "소리 없음", "초침"]
    )
    a_has_eff = any(
        k in q3_2_eff for k in ["몰입", "안정", "집중", "분위기", "청각"]
    )
    if a_has_plan and a_has_eff:
        s3 += 3
    elif a_has_plan or a_has_eff:
        s3 += 1.5
        feedback.append(
            "3번 (2) 청각: 연출 계획 또는 효과 서술 내용이 미흡합니다."
        )
    else:
        feedback.append(
            "3번 (2) 청각: 과제 집중을 돕는 정숙/차분한 음향 연출 및 효과가 필요합니다."
        )

    score += s3
    return score, feedback


# ----- [세트 2 채점 함수] -----
def grade_set_2(q1_a, q1_b, q1_c, q2_1, q2_2, q3_1_a, q3_1_eff, q3_2_b, q3_2_eff):
    score = 0
    feedback = []

    # [문항 1] 총 3점
    s1 = 0
    if "고여" in q1_a or "고인" in q1_a:
        s1 += 1
    else:
        feedback.append("1번 (1) ㉠: '고여 있는 물' 비유 표현이 포함되어야 합니다.")

    if "이동하지" in q1_b or "머물" in q1_b or "정지" in q1_b:
        s1 += 1
    else:
        feedback.append(
            "1번 (2) ㉡: 전하가 '머물러 있음/이동하지 않음'의 특성을 적어야 합니다."
        )

    if "위험하지" in q1_c or "피해가 없" in q1_c:
        s1 += 1
    else:
        feedback.append(
            "1번 (3) ㉢: 위험성 유무에 대한 결론('위험하지 않음')이 명확해야 합니다."
        )

    score += s1

    # [문항 2] 총 4점
    s2 = 0
    if "정전기" in q2_1 and "이동한다" in q2_1 and "않" not in q2_1:
        feedback.append("2번 (1) [오개념 경고]: 정전기는 전하가 이동하지 않습니다.")
    else:
        if any(k in q2_1 for k in ["흐르는", "고여", "전하", "정전기", "전기"]):
            s2 += 2

    if any(k in q2_2 for k in ["위험", "전압", "머물", "높은"]):
        s2 += 2

    score += s2

    # [문항 3] 총 6점
    s3 = 0
    if any(k in q3_1_a for k in ["고여", "정지", "멈춰", "절벽", "높은"]):
        if any(k in q3_1_eff for k in ["전하", "머물", "비유", "시각"]):
            s3 += 3
        else:
            s3 += 1.5
            feedback.append(
                "3번 (1) 시각: 지문 근거(전하가 머무름)에 따른 효과 서술이 필요합니다."
            )
    else:
        feedback.append(
            "3번 (1) 시각: 정전기의 특성을 나타내는 '고여 있는 물/정지 상태' 연출이 필요합니다."
        )

    if any(k in q3_2_b for k in ["고요", "정적", "조용", "소리 없음"]):
        if any(k in q3_2_eff for k in ["위험하지 않", "조용", "靜", "청각"]):
            s3 += 3
        else:
            s3 += 1.5
            feedback.append(
                "3번 (2) 청각: 위험성이 없거나 조용하다는 근거 서술이 부족합니다."
            )
    else:
        feedback.append(
            "3번 (2) 청각: [장면 1]의 큰 소리와 대비되는 조용하고 고요한 연출이 필요합니다."
        )

    score += s3
    return score, feedback


# ----- [세트 3 채점 함수] -----
def grade_set_3(q1_a, q1_b, q1_c, q2_1, q2_2, q3_1_a, q3_1_eff, q3_2_b, q3_2_eff):
    score = 0
    feedback = []

    # [문항 1] 총 3점
    s1 = 0
    if "로봇" in q1_a and "피겨" in q1_a:
        s1 += 1
    else:
        feedback.append(
            "1번 (1) ㉠: '로봇의 피겨 스케이팅 연기' 비유 대상이 명확해야 합니다."
        )

    if ("아니다" in q1_b or "어렵다" in q1_b) and any(
        k in q1_b for k in ["감정", "철학", "이야기", "경험"]
    ):
        s1 += 1
    else:
        feedback.append(
            "1번 (2) ㉡: 예술이 아닌 이유(감정/철학/이야기 부재)의 근거와 결론을 함께 써야 합니다."
        )

    if "가치가 없다" in q1_c:
        feedback.append(
            "1번 (3) ㉢ [결론 오류]: 지문에서 AI 그림은 상징적 가치와 미술계 변화의 의미가 있다고 했습니다."
        )
    elif any(k in q1_c for k in ["변화", "범주", "확장", "상징", "가치"]):
        s1 += 1

    score += s1

    # [문항 2] 총 4점
    s2 = 0
    if any(k in q2_1 for k in ["벨라미", "에드몽", "알고리즘", "1만", "인공지능"]):
        s2 += 2
    if any(k in q2_2 for k in ["감정", "경험", "한계", "진정한", "가치"]):
        s2 += 2
    score += s2

    # [문항 3] 총 6점
    s3 = 0
    if any(k in q3_1_a for k in ["작가", "인간", "고민", "감동", "눈물", "노력"]):
        if any(k in q3_1_eff for k in ["감정", "철학", "경험", "울림", "가치"]):
            s3 += 3
        else:
            s3 += 1.5
            feedback.append(
                "3번 (1) 시각: 인간 예술 특유의 감정/경험 전달 효과 서술이 부족합니다."
            )
    else:
        feedback.append(
            "3번 (1) 시각: 인간 작가의 노력이나 감동하는 관객의 모습 연출이 필요합니다."
        )

    if any(k in q3_2_b for k in ["따뜻", "감동", "클래식", "울림", "음악"]):
        if any(k in q3_2_eff for k in ["마음", "울림", "대조", "체감"]):
            s3 += 3
        else:
            s3 += 1.5
            feedback.append(
                "3번 (2) 청각: [장면 1]의 기계음과 대조되는 청각적 효과 서술이 필요합니다."
            )
    else:
        feedback.append(
            "3번 (2) 청각: 차가운 기계음과 대비되는 따뜻하고 풍부한 음향 연출이 필요합니다."
        )

    score += s3
    return score, feedback


# ==========================================
# 3. Streamlit 화면 UI 구성
# ==========================================

# 세트별 상세 라벨 및 플레이스홀더 데이터 정의
UI_DATA = {
    "세트 1: 과제 난이도와 학습 전략": {
        "q1_a": {
            "label": "(1) ㉠ [사회적 촉진 과제 특성]",
            "ph": "예: 비교적 쉬운 과제, 친숙한 과목 등",
        },
        "q1_b": {
            "label": "(2) ㉡ [사회적 억제 효율적 방법]",
            "ph": "예: 차분하게 혼자 집중하는 시간을 가짐",
        },
        "q1_c": {
            "label": "(3) ㉢ [관련된 심리 현상 용어]",
            "ph": "예: 사회적 억제",
        },
        "q2_1": {
            "label": "(1) 첫 번째 문장 작성",
            "ph": "예: 예를 들어 비교적 쉬운 과제나 친숙한 과목은 도서관에서 공부하는 것이 효율적이다. (예시)",
        },
        "q2_2": {
            "label": "(2) 두 번째 문장 작성 (논리적 연결)",
            "ph": "예: 반면 지나치게 어렵거나 도전이 필요한 과제는 차분하게 혼자 집중해야 한다. (대조)",
        },
        "q3_1_a": {
            "label": "(1) [장면 2] 시각 요소 (Ⓐ 연출 계획)",
            "ph": "예: 조용한 방에서 인물이 혼자 공부에 몰두해 있는 모습을 클로즈업으로 보여줌",
        },
        "q3_1_eff": {
            "label": "(1) 시각 요소 (Ⓐ)의 연출 효과 서술",
            "ph": "예: 어렵고 복잡한 과제는 독립된 공간에서 혼자 집중할 때 효율이 높다는 지문의 내용을 효과적으로 전달함",
        },
        "q3_2_b": {
            "label": "(2) [장면 2] 청각 요소 (Ⓑ 연출 계획)",
            "ph": "예: 잔잔하고 마음을 가라앉혀 주는 클래식 음악이나 정적 소리를 깔아줌",
        },
        "q3_2_eff": {
            "label": "(2) 청각 요소 (Ⓑ)의 연출 효과 서술",
            "ph": "예: 차분한 분위기를 조성하여 도전적인 과제를 다룰 때는 과제에만 오롯이 몰입해야 함을 청각적으로 체감시킴",
        },
    },
    "세트 2: 정전기의 특징": {
        "q1_a": {
            "label": "(1) ㉠ [정전기의 물 비유 상태]",
            "ph": "예: 높은 곳에 고여 있는 물",
        },
        "q1_b": {
            "label": "(2) ㉡ [정전기의 전하 상태]",
            "ph": "예: 전하가 이동하지 않고 머물러 있음",
        },
        "q1_c": {
            "label": "(3) ㉢ [정전기의 위험성 여부]",
            "ph": "예: 전압은 매우 높지만 위험하지 않음",
        },
        "q2_1": {
            "label": "(1) 첫 번째 문장 작성",
            "ph": "예: 실생활 전기가 흐르는 물과 같다면 정전기는 높은 곳에 고여 있는 물과 같다. (비교와 대조)",
        },
        "q2_2": {
            "label": "(2) 두 번째 문장 작성 (논리적 연결)",
            "ph": "예: 정전기는 전하가 이동하지 않고 머물러 있기 때문에 전압이 어마어마하게 높아도 위험하지 않다. (인과)",
        },
        "q3_1_a": {
            "label": "(1) [장면 2] 정전기 시각 요소 (Ⓐ 연출 계획)",
            "ph": "예: 높은 절벽 위에 물이 옴짝달싹 않고 정지하여 조용하게 고여 있는 모습을 보여줌",
        },
        "q3_1_eff": {
            "label": "(1) 시각 요소 (Ⓐ)의 연출 효과 서술",
            "ph": "예: 전하가 이동하지 않고 머물러 있는 정전기의 특성을 고여 있는 물로 시각화하여 지문의 원리를 강조함",
        },
        "q3_2_b": {
            "label": "(2) [장면 2] 정전기 청각 요소 (Ⓑ 연출 계획)",
            "ph": "예: 물소리가 들리지 않거나 침묵에 가까운 고요하고 조용한 분위기의 효과음 사용",
        },
        "q3_2_eff": {
            "label": "(2) 청각 요소 (Ⓑ)의 연출 효과 서술",
            "ph": "예: 정전기의 '정(靜)'이 조용하다는 뜻인 것처럼 위험한 소음 없이 조용한 분위기를 만들어 피해가 없음을 보여줌",
        },
    },
    "세트 3: AI 그림과 예술의 가치": {
        "q1_a": {
            "label": "(1) ㉠ [인공지능 비유 대상]",
            "ph": "예: 로봇이 한 번의 실수 없이 완벽하게 한 피겨 스케이팅 연기",
        },
        "q1_b": {
            "label": "(2) ㉡ [예술 판단 및 근거]",
            "ph": "예: 감정도 느끼지 못하고 독자적인 철학이나 이야기가 없으므로 예술로 보기 어렵다",
        },
        "q1_c": {
            "label": "(3) ㉢ [인공지능 예술의 가치]",
            "ph": "예: 미술계에 큰 변화를 가져왔으며 예술의 범주를 확장하는 상징적 가치가 있다",
        },
        "q2_1": {
            "label": "(1) 첫 번째 문장 작성",
            "ph": "예: 대표적으로 「에드몽 드 벨라미」는 알고리즘과 데이터를 사용해 그려진 인공지능 작품이다. (예시)",
        },
        "q2_2": {
            "label": "(2) 두 번째 문장 작성 (논리적 연결)",
            "ph": "예: 인공지능 작품은 예술의 범주를 확장하지만 작가의 고유한 감정이 담기지 않아 진정한 예술로 보기는 어렵다. (대조)",
        },
        "q3_1_a": {
            "label": "(1) [장면 2] 진정한 예술 시각 요소 (Ⓐ 연출 계획)",
            "ph": "예: 작가가 고민하며 작업을 진행하고 완성된 작품에 감동하여 눈물짓는 감상자의 모습을 보여줌",
        },
        "q3_1_eff": {
            "label": "(1) 시각 요소 (Ⓐ)의 연출 효과 서술",
            "ph": "예: 작가의 감정과 삶의 경험 등 내외부적 요소가 종합적으로 담겨 마음을 울리는 인간 예술의 가치를 강조함",
        },
        "q3_2_b": {
            "label": "(2) [장면 2] 진정한 예술 청각 요소 (Ⓑ 연출 계획)",
            "ph": "예: 따뜻하고 풍부한 감정이 느껴지는 클래식 음악과 감상자의 감탄 소리를 사용함",
        },
        "q3_2_eff": {
            "label": "(2) 청각 요소 (Ⓑ)의 연출 효과 서술",
            "ph": "예: [장면 1]의 차가운 메트로놈 소리와 대조를 이루어 인간의 작품에는 마음을 울리는 힘이 있음을 청각적으로 전달함",
        },
    },
}

curr_ui = UI_DATA[set_option]

st.subheader(f"📌 {set_option} 답안 작성란")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 📝 [서·논술형 1번] 요약 및 구조화")
    st.caption("지문에서 알맞은 내용을 찾아 정확히 작성하세요.")
    q1_a = st.text_input(
        curr_ui["q1_a"]["label"], placeholder=curr_ui["q1_a"]["ph"]
    )
    q1_b = st.text_input(
        curr_ui["q1_b"]["label"], placeholder=curr_ui["q1_b"]["ph"]
    )
    q1_c = st.text_input(
        curr_ui["q1_c"]["label"], placeholder=curr_ui["q1_c"]["ph"]
    )

    st.markdown("---")
    st.markdown("#### ✍️ [서·논술형 2번] 설명문 작성")
    st.caption(
        "💡 **<조건>** 서로 다른 설명 방법을 사용하고 문장 끝 괄호 안에 명칭을 표기하세요."
    )
    q2_1 = st.text_area(
        curr_ui["q2_1"]["label"],
        placeholder=curr_ui["q2_1"]["ph"],
        height=90,
    )
    q2_2 = st.text_area(
        curr_ui["q2_2"]["label"],
        placeholder=curr_ui["q2_2"]["ph"],
        height=90,
    )

with col2:
    st.markdown("#### 🎬 [서·논술형 3번] 영상 기획안 및 효과")
    st.caption("💡 **<조건>** 반드시 윗글의 내용을 근거로 포함하여 서술하세요.")

    st.write("**[1] 시각 요소 (Ⓐ)**")
    q3_1_a = st.text_input(
        curr_ui["q3_1_a"]["label"], placeholder=curr_ui["q3_1_a"]["ph"]
    )
    q3_1_eff = st.text_area(
        curr_ui["q3_1_eff"]["label"],
        placeholder=curr_ui["q3_1_eff"]["ph"],
        height=90,
    )

    st.write("**[2] 청각 요소 (Ⓑ)**")
    q3_2_b = st.text_input(
        curr_ui["q3_2_b"]["label"], placeholder=curr_ui["q3_2_b"]["ph"]
    )
    q3_2_eff = st.text_area(
        curr_ui["q3_2_eff"]["label"],
        placeholder=curr_ui["q3_2_eff"]["ph"],
        height=90,
    )

st.markdown("---")

# 채점 버튼
if st.button("🚀 자동 채점 실행하기", use_container_width=True):
    if "세트 1" in set_option:
        score, feedback = grade_set_1(
            q1_a, q1_b, q1_c, q2_1, q2_2, q3_1_a, q3_1_eff, q3_2_b, q3_2_eff
        )
    elif "세트 2" in set_option:
        score, feedback = grade_set_2(
            q1_a, q1_b, q1_c, q2_1, q2_2, q3_1_a, q3_1_eff, q3_2_b, q3_2_eff
        )
    else:
        score, feedback = grade_set_3(
            q1_a, q1_b, q1_c, q2_1, q2_2, q3_1_a, q3_1_eff, q3_2_b, q3_2_eff
        )

    # 채점 리포트
    st.subheader("📊 채점 결과 리포트")
    st.metric(label="총점 (13점 만점)", value=f"{score} 점")

    if score == 13:
        st.balloons()
        st.success("🎉 만점입니다! 모든 조건과 성취기준 요소를 완벽하게 충족했습니다.")
    else:
        st.warning("⚠️ 감점 및 피드백 사항이 있습니다. 아래 내용을 확인하세요.")
        for fb in feedback:
            st.write(f"- {fb}")
