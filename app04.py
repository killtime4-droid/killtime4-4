"""
라면 종합 건강 영향 분석기 — Streamlit 버전
실행: streamlit run app.py
"""
 
import streamlit as st
 
st.set_page_config(
    page_title="🍜 라면 종합 건강 영향 분석기",
    page_icon="🍜",
    layout="centered",
)
 
# ── 라면 데이터베이스 ──────────────────────────────────────────────────────────
RAMEN_DB = {
    "농심 신라면 봉지":         dict(brand="농심", cat=["농심"],              kcal=505, na=1790, carbo=80, sugar=4,  fat=16,  sat_fat=7,   pro=11, ingredients="밀가루, 팜유, 변성전분, 소금, 쇠고기분말, 고추분, 대두단백",       allergy=["밀","대두","쇠고기"]),
    "농심 신라면컵":            dict(brand="농심", cat=["농심","컵라면"],      kcal=370, na=1490, carbo=58, sugar=4,  fat=12,  sat_fat=6,   pro=8,  ingredients="밀가루, 팜유, 쇠고기분말, 고추분, 소금",                          allergy=["밀","대두","쇠고기"]),
    "농심 너구리":              dict(brand="농심", cat=["농심"],              kcal=505, na=1900, carbo=79, sugar=2,  fat=15,  sat_fat=7,   pro=11, ingredients="밀가루, 팜유, 다시마, 가쓰오부시, 소금",                          allergy=["밀","대두","조개류"]),
    "농심 짜파게티":            dict(brand="농심", cat=["농심","비빔/볶음"],   kcal=555, na=1350, carbo=86, sugar=8,  fat=16,  sat_fat=7,   pro=11, ingredients="밀가루, 팜유, 카라멜소스, 양파분말, 대두",                       allergy=["밀","대두"]),
    "농심 안성탕면":            dict(brand="농심", cat=["농심"],              kcal=505, na=1790, carbo=80, sugar=4,  fat=15,  sat_fat=7,   pro=11, ingredients="밀가루, 팜유, 소고기분말, 된장분말",                             allergy=["밀","대두","쇠고기"]),
    "농심 멸치칼국수":          dict(brand="농심", cat=["농심"],              kcal=360, na=1790, carbo=74, sugar=4,  fat=1.7, sat_fat=0.5, pro=12, ingredients="밀, 대두, 멸치추출물, 조개류",                                  allergy=["밀","대두","조개류"]),
    "농심 육개장 사발면":       dict(brand="농심", cat=["농심","컵라면"],      kcal=310, na=1380, carbo=50, sugar=2,  fat=9,   sat_fat=4,   pro=7,  ingredients="밀가루, 팜유, 쇠고기분말, 고추분",                              allergy=["밀","대두","쇠고기"]),
    "농심 왕뚜껑":              dict(brand="농심", cat=["농심","컵라면"],      kcal=380, na=1570, carbo=58, sugar=3,  fat=13,  sat_fat=6,   pro=8,  ingredients="밀가루, 팜유, 돼지고기분말, 대두",                              allergy=["밀","대두","돼지고기"]),
    "농심 튀김우동":            dict(brand="농심", cat=["농심"],              kcal=530, na=1660, carbo=85, sugar=5,  fat=15,  sat_fat=7,   pro=11, ingredients="밀가루, 팜유, 어육, 대두, 계란",                               allergy=["밀","대두","계란","어류"]),
    "농심 새우깡라면":          dict(brand="농심", cat=["농심"],              kcal=490, na=1710, carbo=79, sugar=3,  fat=14,  sat_fat=6,   pro=10, ingredients="밀가루, 팜유, 새우분말, 대두",                                  allergy=["밀","대두","갑각류"]),
    "오뚜기 진라면 매운맛":     dict(brand="오뚜기", cat=["오뚜기"],          kcal=505, na=1780, carbo=81, sugar=4,  fat=15,  sat_fat=7,   pro=10, ingredients="밀가루, 팜유, 고추분, 소고기분말, 대두",                        allergy=["밀","대두","쇠고기"]),
    "오뚜기 진라면 순한맛":     dict(brand="오뚜기", cat=["오뚜기"],          kcal=505, na=1700, carbo=82, sugar=4,  fat=14,  sat_fat=6,   pro=10, ingredients="밀가루, 팜유, 소고기분말, 대두",                               allergy=["밀","대두","쇠고기"]),
    "오뚜기 참깨라면":          dict(brand="오뚜기", cat=["오뚜기"],          kcal=540, na=1580, carbo=82, sugar=5,  fat=18,  sat_fat=8,   pro=11, ingredients="밀가루, 팜유, 참깨, 대두",                                    allergy=["밀","대두","참깨"]),
    "오뚜기 스낵면":            dict(brand="오뚜기", cat=["오뚜기"],          kcal=365, na=990,  carbo=64, sugar=3,  fat=8,   sat_fat=3.5, pro=8,  ingredients="밀가루, 팜유, 닭고기분말, 대두",                               allergy=["밀","대두","닭고기"]),
    "오뚜기 콕콕콕 컵라면":     dict(brand="오뚜기", cat=["오뚜기","컵라면"], kcal=300, na=1250, carbo=50, sugar=2,  fat=8,   sat_fat=3.5, pro=6,  ingredients="밀가루, 팜유, 소고기분말",                                     allergy=["밀","대두","쇠고기"]),
    "오뚜기 진짜쫄면":          dict(brand="오뚜기", cat=["오뚜기","비빔/볶음"], kcal=490, na=1230, carbo=89, sugar=10, fat=9,  sat_fat=3.5, pro=10, ingredients="밀가루, 팜유, 고추장, 대두",                                allergy=["밀","대두"]),
    "삼양 삼양라면 오리지널":   dict(brand="삼양", cat=["삼양"],              kcal=500, na=1840, carbo=81, sugar=4,  fat=14,  sat_fat=6,   pro=10, ingredients="밀가루, 팜유, 소고기분말, 대두",                               allergy=["밀","대두","쇠고기"]),
    "삼양 불닭볶음면":          dict(brand="삼양", cat=["삼양","비빔/볶음"],   kcal=530, na=1290, carbo=82, sugar=7,  fat=14,  sat_fat=6,   pro=12, ingredients="밀가루, 팜유, 닭고기분말, 고추분, 간장",                      allergy=["밀","대두","닭고기"]),
    "삼양 불닭볶음탕면":        dict(brand="삼양", cat=["삼양"],              kcal=510, na=1810, carbo=79, sugar=5,  fat=14,  sat_fat=6,   pro=11, ingredients="밀가루, 팜유, 닭고기분말, 고추분",                             allergy=["밀","대두","닭고기"]),
    "삼양 까르보불닭볶음면":    dict(brand="삼양", cat=["삼양","비빔/볶음"],   kcal=690, na=1100, carbo=91, sugar=8,  fat=27,  sat_fat=13,  pro=14, ingredients="밀가루, 팜유, 치즈분말, 크림분말, 닭고기분말",                allergy=["밀","대두","우유","닭고기"]),
    "삼양 치즈불닭볶음면":      dict(brand="삼양", cat=["삼양","비빔/볶음"],   kcal=560, na=1290, carbo=83, sugar=7,  fat=17,  sat_fat=8,   pro=12, ingredients="밀가루, 팜유, 치즈분말, 닭고기분말",                          allergy=["밀","대두","우유","닭고기"]),
    "팔도 비빔면":              dict(brand="팔도", cat=["팔도","비빔/볶음"],   kcal=470, na=1080, carbo=86, sugar=14, fat=9,   sat_fat=4,   pro=9,  ingredients="밀가루, 팜유, 고추장, 사과농축액, 대두",                      allergy=["밀","대두"]),
    "팔도 왕뚜껑":              dict(brand="팔도", cat=["팔도","컵라면"],      kcal=330, na=1440, carbo=53, sugar=2,  fat=10,  sat_fat=4.5, pro=7,  ingredients="밀가루, 팜유, 돼지고기분말, 대두",                            allergy=["밀","대두","돼지고기"]),
    "팔도 틈새라면":            dict(brand="팔도", cat=["팔도"],              kcal=510, na=1980, carbo=79, sugar=3,  fat=16,  sat_fat=8,   pro=11, ingredients="밀가루, 팜유, 쇠고기분말, 고추분",                             allergy=["밀","대두","쇠고기"]),
    "풀무원 자연은맛있다 정면": dict(brand="풀무원", cat=["풀무원","저나트륨"], kcal=415, na=1080, carbo=77, sugar=4,  fat=8,   sat_fat=2.5, pro=9,  ingredients="밀가루(비GMO), 식물성 건면, 대두",                           allergy=["밀","대두"]),
    "풀무원 생면식감 우동":     dict(brand="풀무원", cat=["풀무원","저나트륨"], kcal=380, na=980,  carbo=72, sugar=3,  fat=5,   sat_fat=1.5, pro=10, ingredients="밀가루, 대두, 어묵",                                         allergy=["밀","대두","어류"]),
}
 
# ── 개인별 일일 권장 기준 ────────────────────────────────────────────────────
REF_PROFILES = {
    ("남성", "성인 (19~64세)"):  dict(na=2000, sat_fat=15, kcal=2600, carbo=325, sugar=50, fat=65),
    ("여성", "성인 (19~64세)"):  dict(na=2000, sat_fat=12, kcal=2000, carbo=260, sugar=40, fat=50),
    ("남성", "노인 (65세 이상)"): dict(na=1700, sat_fat=12, kcal=2200, carbo=275, sugar=40, fat=55),
    ("여성", "노인 (65세 이상)"): dict(na=1700, sat_fat=10, kcal=1800, carbo=225, sugar=35, fat=45),
    ("남성", "청소년 (12~18세)"): dict(na=2000, sat_fat=15, kcal=2700, carbo=340, sugar=55, fat=65),
    ("여성", "청소년 (12~18세)"): dict(na=2000, sat_fat=12, kcal=2200, carbo=275, sugar=45, fat=55),
}
 
CONDITION_NOTES = {
    "고혈압":   {"나트륨": "고혈압 환자: 나트륨 1,500mg 미만 권장 — 이 제품은 각별한 주의가 필요합니다."},
    "당뇨":     {"탄수화물": "당뇨 환자: 라면 면발은 GI(혈당지수)가 높아 혈당 급등 위험이 있습니다.", "당류": "당류 하루 25g 이하 관리를 권장합니다."},
    "고지혈증": {"포화지방": "고지혈증 환자: 포화지방 하루 7g 미만을 강력 권장합니다."},
    "간 질환":  {"지방(총)": "간 질환 환자: 고지방 식품은 간 부담을 증가시킵니다.", "열량": "과도한 열량 섭취는 간 지방 축적을 악화시킵니다."},
}
 
# ── 유틸 함수 ──────────────────────────────────────────────────────────────────
def pct_of_ref(value, ref):
    return round((value / ref) * 100, 1) if ref else 0
 
def risk_label(value, ref):
    p = pct_of_ref(value, ref)
    if p > 100: return "🔴 위험", p
    if p > 50:  return "🟡 주의", p
    return "🟢 양호", p
 
def progress_bar(pct_val, color):
    clamped = min(int(pct_val), 100)
    bar_html = (
        f'<div style="background:#e5e5e5;border-radius:4px;height:8px;width:100%;">'
        f'<div style="background:{color};width:{clamped}%;height:8px;border-radius:4px;"></div>'
        f'</div>'
    )
    st.markdown(bar_html, unsafe_allow_html=True)
 
COLOR_HIGH = "#E24B4A"
COLOR_MID  = "#EF9F27"
COLOR_LOW  = "#1D9E75"
 
def risk_color(pct_val):
    if pct_val > 100: return COLOR_HIGH
    if pct_val > 50:  return COLOR_MID
    return COLOR_LOW
 
# ── UI ────────────────────────────────────────────────────────────────────────
st.title("🍜 라면 종합 건강 영향 분석기")
st.caption("내장 영양성분 데이터 기반으로 4대 만성질환 영향과 개인 프로필별 위험도를 분석합니다. 의료 전문가 상담을 대체하지 않습니다.")
 
# ── 개인 프로필 ──
st.subheader("👤 개인 프로필")
col1, col2, col3 = st.columns(3)
with col1:
    sex = st.selectbox("성별", ["남성", "여성"])
with col2:
    age = st.selectbox("연령대", ["성인 (19~64세)", "노인 (65세 이상)", "청소년 (12~18세)"])
with col3:
    condition = st.selectbox("기저질환", ["없음", "고혈압", "당뇨", "고지혈증", "간 질환"])
 
ref = REF_PROFILES.get((sex, age), REF_PROFILES[("남성", "성인 (19~64세)")])
cond_notes = CONDITION_NOTES.get(condition, {})
 
# ── 라면 선택 ──
st.subheader("🔍 라면 선택")
cat_options = ["전체", "농심", "오뚜기", "삼양", "팔도", "풀무원", "컵라면", "비빔/볶음", "저나트륨"]
selected_cat = st.radio("브랜드 / 카테고리", cat_options, horizontal=True)
 
if selected_cat == "전체":
    filtered = list(RAMEN_DB.keys())
elif selected_cat in ["컵라면", "비빔/볶음", "저나트륨"]:
    filtered = [k for k, v in RAMEN_DB.items() if selected_cat in v["cat"]]
else:
    filtered = [k for k, v in RAMEN_DB.items() if v["brand"] == selected_cat]
 
col_sel, col_por = st.columns(2)
with col_sel:
    selected_ramen = st.selectbox("라면 선택", filtered)
with col_por:
    portion = st.slider(
        "섭취량 비율 (1.0 = 전량 섭취)",
        min_value=0.3, max_value=1.5, value=1.0, step=0.1,
        help="국물을 남기면 나트륨 등 섭취량이 줄어듭니다.",
    )
 
# ── 계산 ──
d = RAMEN_DB[selected_ramen]
v = {
    "열량":    round(d["kcal"]    * portion),
    "나트륨":  round(d["na"]      * portion),
    "탄수화물": round(d["carbo"]  * portion, 1),
    "당류":    round(d["sugar"]   * portion, 1),
    "지방(총)": round(d["fat"]    * portion, 1),
    "포화지방": round(d["sat_fat"]* portion, 1),
    "단백질":  round(d["pro"]     * portion, 1),
}
ref_map = {
    "열량":    (ref["kcal"],    "kcal"),
    "나트륨":  (ref["na"],      "mg"),
    "탄수화물": (ref["carbo"],  "g"),
    "당류":    (ref["sugar"],   "g"),
    "지방(총)": (ref["fat"],    "g"),
    "포화지방": (ref["sat_fat"],"g"),
}
 
# ── 핵심 지표 카드 ──
st.subheader(f"📋 '{selected_ramen}' 섭취 기준 분석 (x{portion})")
m1, m2, m3, m4 = st.columns(4)
for col, key in zip([m1, m2, m3, m4], ["열량", "나트륨", "탄수화물", "포화지방"]):
    rref, unit = ref_map[key]
    label, pct_val = risk_label(v[key], rref)
    with col:
        st.metric(label=key, value=f"{v[key]} {unit}", delta=f"일일 {pct_val}%", delta_color="off")
        st.markdown(f"**{label}**")
 
# ── 4대 만성질환 분석 ──
st.subheader("🫀 4대 만성질환별 영향 분석")
 
disease_data = [
    ("🩺 간 건강", [
        ("포화지방", v["포화지방"], ref["sat_fat"], "g", "간 지방 축적 위험"),
        ("열량",    v["열량"],    ref["kcal"],    "kcal", "비알코올성 지방간 연관"),
        ("지방(총)", v["지방(총)"], ref["fat"],    "g", "지방간 유발 가능"),
    ], ["지방(총)", "열량"]),
    ("💉 콜레스테롤", [
        ("포화지방", v["포화지방"], ref["sat_fat"], "g", "LDL 콜레스테롤 상승"),
        ("지방(총)", v["지방(총)"], ref["fat"],    "g", "혈중 지질 농도 영향"),
    ], ["포화지방"]),
    ("🍬 당뇨 (혈당)", [
        ("탄수화물", v["탄수화물"], ref["carbo"], "g", "혈당 급등 가능"),
        ("당류",    v["당류"],    ref["sugar"], "g", "인슐린 분비 자극"),
    ], ["탄수화물", "당류"]),
    ("❤️ 심혈관", [
        ("나트륨",  v["나트륨"],  ref["na"],       "mg", "혈압 상승 주요 위험"),
        ("포화지방", v["포화지방"], ref["sat_fat"], "g", "동맥경화 위험 증가"),
    ], ["나트륨"]),
]
 
cols = st.columns(2)
for i, (title, rows, cond_keys) in enumerate(disease_data):
    with cols[i % 2]:
        with st.container(border=True):
            st.markdown(f"**{title}**")
            for (label, val, rref, unit, desc) in rows:
                pct_val = pct_of_ref(val, rref)
                lbl, _ = risk_label(val, rref)
                color = risk_color(pct_val)
                st.markdown(f"`{label}` **{val}{unit}** &nbsp; {lbl} &nbsp; _{pct_val}%_", unsafe_allow_html=True)
                progress_bar(pct_val, color)
                st.caption(desc)
            for key in cond_keys:
                if key in cond_notes:
                    st.warning(cond_notes[key])
 
# ── 종합 위험도 ──
st.subheader("⚠️ 종합 위험도 판정")
verdict_items = [
    ("나트륨",  v["나트륨"],   ref["na"]),
    ("포화지방", v["포화지방"], ref["sat_fat"]),
    ("열량",    v["열량"],    ref["kcal"]),
    ("탄수화물", v["탄수화물"], ref["carbo"]),
    ("당류",    v["당류"],    ref["sugar"]),
]
vcols = st.columns(5)
for col, (name, val, rref) in zip(vcols, verdict_items):
    lbl, pct_val = risk_label(val, rref)
    with col:
        st.metric(name, lbl, f"{pct_val}%", delta_color="off")
 
st.caption("※ 일일 권장량 대비 비율 기준. 개인 건강 상태에 따라 달라질 수 있습니다.")
 
# ── 정밀 영양성분표 ──
st.subheader("📊 정밀 영양성분표 (1회 섭취 기준)")
nutr_rows = []
for key, (rref, unit) in ref_map.items():
    val = v[key]
    pct_val = pct_of_ref(val, rref)
    lbl, _ = risk_label(val, rref)
    nutr_rows.append({
        "영양소": key,
        "함량": f"{val} {unit}",
        "일일 권장": f"{rref} {unit}",
        "비율(%)": pct_val,
        "위험도": lbl,
    })
nutr_rows.append({"영양소": "단백질", "함량": f"{v['단백질']} g", "일일 권장": "—", "비율(%)": "—", "위험도": "—"})
st.dataframe(nutr_rows, use_container_width=True, hide_index=True)
 
# ── 알레르기 ──
st.subheader("🧾 알레르기 유발물질")
st.write(f"**원재료명:** {d['ingredients']}")
pills = "  ".join([f"`{a}`" for a in d["allergy"]])
st.markdown(f"**알레르기 유발물질:** {pills}")
 
# ── 건강 팁 ──
st.subheader("💡 건강한 섭취 팁")
tips = [
    "✅ 국물을 절반 이상 남기면 나트륨 섭취량을 30~50% 줄일 수 있습니다.",
    "✅ 달걀·두부·채소를 추가해 단백질과 식이섬유를 보충하세요.",
    "✅ 라면 후 물 2잔 이상을 마시면 나트륨 배출에 도움이 됩니다.",
    "✅ 주 1~2회 이내 섭취, 야식보다 점심 시간대가 혈당 관리에 유리합니다.",
]
if condition == "고혈압":
    tips.append("⚠️ 고혈압 환자는 국물을 최소화하고 저나트륨 제품(풀무원 등)을 우선 선택하세요.")
elif condition == "당뇨":
    tips.append("⚠️ 당뇨 환자는 섭취 후 혈당 모니터링을 권장하며, 면 양을 줄이고 채소 비율을 높이세요.")
elif condition == "고지혈증":
    tips.append("⚠️ 고지혈증 환자는 포화지방이 낮은 제품을 선택하고 기름진 건더기 스프를 줄이세요.")
elif condition == "간 질환":
    tips.append("⚠️ 간 질환 환자는 튀긴 면보다 비유탕면(건면) 제품을 선택하는 것이 유리합니다.")
 
for tip in tips:
    st.markdown(tip)