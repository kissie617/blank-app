import streamlit as st
import plotly.express as px
import pandas as pd
import os

# -------------------------
# 1. 기본 설정
# -------------------------
st.set_page_config(
    page_title="AQUA INSIGHT",
    page_icon="🌊",
    layout="wide"
)

# -------------------------
# 2. 디자인
# -------------------------
st.markdown("""
<style>

/* 전체 앱 배경 */
.stApp {
    background-color: #071A2A;
    color: #EAF5FF;
}

/* 상단 헤더 */
[data-testid="stHeader"] {
    background-color: transparent;
}

/* 메인 화면 여백 */
[data-testid="stMainBlockContainer"] {
    max-width: 100% !important;
    padding-top: 1rem !important;
    padding-bottom: 1rem !important;
}

/* 기본 글씨 */
h1, h2, h3, p, label {
    color: #EAF5FF;
}

/* 버튼 */
div.stButton > button {
    background-color: #087EAD;
    color: white;
    border: none;
    border-radius: 12px;
    height: 55px;
    font-size: 18px;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #16A4D8;
    color: white;
    border: none;
}

/* 사이드바 전체 배경 */
[data-testid="stSidebar"] {
    background-color: #071A2A !important;
    opacity: 1 !important;
    border-right: 1px solid #35566C;
}

/* 사이드바 내부 */
[data-testid="stSidebar"] > div {
    background-color: #071A2A !important;
}

/* 사이드바 텍스트 */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #FFFFFF !important;
}

/* 사이드바 제목 */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #45D8F0 !important;
}

/* 라디오 버튼 선택 원 */
[data-testid="stSidebar"] input {
    accent-color: #45D8F0;
}
[data-testid="stMetricDelta"] {
    color: #45D8F0 !important;
}

[data-testid="stMetricDelta"] svg {
    fill: #45D8F0 !important;
}
</style>
""", unsafe_allow_html=True)


# -------------------------
# 3. 국가 데이터
# -------------------------
countries = pd.DataFrame({
    "country": [
        "Panama", "Canada", "Colombia", "South Korea", "Sri Lanka",
        "United Kingdom", "Portugal", "New Zealand", "Burundi", "Morocco"
    ],
    "iso": [
        "PAN", "CAN", "COL", "KOR", "LKA",
        "GBR", "PRT", "NZL", "BDI", "MAR"
    ],
    "highlight": ["Target countries"] * 10
})


# -------------------------
# 4. 국가별 좌표
# -------------------------
country_coords = {
    "Panama": {"lat": 8.5, "lon": -80.0},
    "Canada": {"lat": 56.0, "lon": -106.0},
    "Colombia": {"lat": 4.0, "lon": -72.0},
    "South Korea": {"lat": 36.5, "lon": 127.5},
    "Sri Lanka": {"lat": 7.8, "lon": 80.7},
    "United Kingdom": {"lat": 54.0, "lon": -2.0},
    "Portugal": {"lat": 39.5, "lon": -8.0},
    "New Zealand": {"lat": -41.0, "lon": 174.0},
    "Burundi": {"lat": -3.5, "lon": 30.0},
    "Morocco": {"lat": 31.5, "lon": -6.0}
}
# -------------------------
# 5. Simulation settings
# -------------------------
SIMULATION_DATA = {
    "Panama": {
        "pH": 7.30873,
        "DO": 6.69619,
        "BOD": 1.87819,
        "policy": "Wastewater Treatment Improvement"
    },
    "Colombia": {
        "pH": 7.01661,
        "DO": 6.57865,
        "BOD": 3.4804,
        "policy": "Constructed Wetlands & Retention Ponds"
    },
    "United Kingdom": {
        "pH": 7.6792,
        "DO": 10.0252,
        "BOD": 1.93317,
        "policy": "Agricultural Nutrient Management"
    }
}

SIMULATION_EFFECT = {
    "pH": 0.00,
    "DO": 0.05,
    "BOD": -0.20
}


def calculate_simulation(country):
    before = SIMULATION_DATA[country]

    after = {}

    for indicator in ["pH", "DO", "BOD"]:
        rate = SIMULATION_EFFECT[indicator]
        after[indicator] = before[indicator] * (1 + rate)

    return before, after

# -------------------------
# 5. 화면 상태
# -------------------------
if "page" not in st.session_state:
    st.session_state.page = "home"

if "selected_country" not in st.session_state:
    st.session_state.selected_country = None


# -------------------------
# 6. 첫 화면
# -------------------------
if st.session_state.page == "home":

    st.markdown(
        "<h1 style='text-align:center; font-size:55px;'>🌊 AQUA INSIGHT</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center; color:#45D8F0; "
        "letter-spacing:3px;'>GLOBAL WATER QUALITY EXPLORER</p>",
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown(
        "<h2 style='text-align:center;'>EXPLORE THE WORLD'S WATER</h2>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center; font-size:18px;'>"
        "세계 수질 데이터를 탐색하고 오염 문제를 분석하며, "
        "더 나은 해결책을 찾아보세요."
        "</p>",
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

    left, center, right = st.columns([1, 2, 1])

    with center:
        if st.button("START EXPLORING →", use_container_width=True):
            st.session_state.page = "map"
            st.rerun()



# -------------------------
# 7. 세계 지도 화면
# -------------------------
elif st.session_state.page == "map":

    from streamlit_plotly_events import plotly_events

    # 왼쪽 국가 선택 패널
    with st.sidebar:
        st.markdown(
            "<h2>🌊 AQUA INSIGHT</h2>",
            unsafe_allow_html=True
        )

        st.markdown("### SELECT A COUNTRY")
        st.caption("분석할 국가를 선택하세요.")

        sidebar_selected = st.radio(
            "국가 목록",
            list(country_coords.keys()),
            index=None,
            key="country_radio",
            label_visibility="collapsed"
        )

    # WORLD VIEW
    if st.button("WORLD VIEW", use_container_width=True):
        st.session_state.selected_country = None
        st.session_state.country_radio = None
        st.rerun()

    # 사이드바 국가 선택
    if sidebar_selected is not None:
        if sidebar_selected != st.session_state.selected_country:
            st.session_state.selected_country = sidebar_selected
            st.rerun()

        if st.button("COUNTRY ANALYSIS →", use_container_width=True):
            st.session_state.page = "analysis"
            st.rerun()

    # 지도 제목
    st.markdown(
        "<h2 style='color:#45D8F0;'>🌍 GLOBAL WATER MAP</h2>",
        unsafe_allow_html=True
    )

    # 세계 지도 생성
    fig = px.choropleth(
        countries,
        locations="iso",
        locationmode="ISO-3",
        color="highlight",
        hover_name="country",
        color_discrete_map={
            "Target countries": "#45D8F0"
        },
        projection="natural earth"
    )

    # 지도 디자인 및 이동 설정
    fig.update_layout(
        paper_bgcolor="#071A2A",
        plot_bgcolor="#071A2A",
        font_color="#EAF5FF",
        margin=dict(l=0, r=0, t=0, b=0),
        coloraxis_showscale=False,
        height=750,
        autosize=True,
        dragmode="pan"
    )

      # 선택 국가에 따른 지도 중심
    if st.session_state.selected_country is None:
        map_center = {"lat": 20, "lon": 0}
        map_scale = 1
    else:
        map_center = country_coords[
            st.session_state.selected_country
        ]
        map_scale = 4


    # 지도 세부 설정
    fig.update_geos(
        bgcolor="#071A2A",
        showocean=True,
        oceancolor="#071A2A",
        showland=True,
        landcolor="#16344A",
        showcountries=True,
        countrycolor="#35566C",
        showframe=False,
        center=map_center,
        projection_type="natural earth",
        projection_scale=map_scale
    )

    # 지도 클릭 이벤트
    clicked_points = plotly_events(
        fig,
        click_event=True,
        hover_event=False,
        select_event=False,
        key="world_map",
        override_height=750
    )

    st.write("CLICK EVENT:", clicked_points)

    if clicked_points:
        clicked_point = clicked_points[0]

        point_index = clicked_point.get("pointNumber")

        if point_index is None:
            point_index = clicked_point.get("pointIndex")

        if point_index is not None:
            point_index = int(point_index)

            if 0 <= point_index < len(countries):
                clicked_country = countries.iloc[point_index]["country"]

                st.session_state.selected_country = clicked_country
                st.session_state.page = "analysis"
                st.rerun()
            else:
                st.warning("Country index is out of range.")
        else:
            st.warning("The map click event did not return a point index.")

     

# -------------------------
# 8. 국가별 수질오염 분석 화면
# -------------------------
elif st.session_state.page == "analysis":

    # 분석 화면 제목
    selected_country = st.session_state.selected_country

    st.markdown(
        f"""
        <h1 style='text-align:center; color:#45D8F0;
        font-size:45px;'>
        {selected_country.upper()}
        </h1>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center; color:#A9C7D9;'>"
        "WATER QUALITY ANALYSIS · 2000–2026"
        "</p>",
        unsafe_allow_html=True
    )

    st.divider()

    # 세계 지도로 돌아가기
    if st.button("← BACK TO WORLD MAP"):
        st.session_state.page = "map"
        st.rerun()

    st.write("")

    # 그래프 영역 생성 함수
    def show_graph_section(title, subtitle, indicator):

        st.markdown(
            f"""
            <h3 style='color:#45D8F0;'>
            {title}
            </h3>
            <p style='color:#A9C7D9;'>
            {subtitle}
            </p>
            """,
            unsafe_allow_html=True
        )

        # 그래프가 들어갈 공간
        fig = px.line(
    pd.DataFrame({
        "YEAR": [],
        indicator: []
    }),
    x="YEAR",
    y=indicator,
    labels={"YEAR": "YEAR", indicator: indicator},
    title=f"{indicator} · 2000–2026"
)
        fig.update_layout(
            paper_bgcolor="#071A2A",
            plot_bgcolor="#071A2A",
            font_color="#EAF5FF",
            height=320,
            margin=dict(l=20, r=20, t=50, b=30),
            xaxis=dict(
                range=[2000, 2026],
                tickmode="linear",
                dtick=2,
                gridcolor="#35566C"
            ),
            yaxis=dict(
                gridcolor="#35566C"
            )
        )

        fig.add_annotation(
            text="수질 데이터 연결 후 그래프가 표시됩니다.",
            xref="paper",
            yref="paper",
            x=0.5,
            y=0.5,
            showarrow=False,
            font=dict(
                size=15,
                color="#A9C7D9"
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

        st.divider()

    
   
    
    # -------------------------
    # 1~3. 국가별 수질 그래프 이미지
    # -------------------------

    country_image_names = {
        "panama": "Panama",
        "canada": "Canada",
        "colombia": "Colombia",
        "south korea": "South_Korea",
        "대한민국": "South_Korea",
        "sri lanka": "Sri_Lanka",
        "united kingdom": "United_Kingdom",
        "portugal": "Portugal",
        "new zealand": "New_Zealand",
        "burundi": "Burundi",
        "morocco": "Morocco"
    }

    # 선택한 국가 이름 정리
    country_key = str(selected_country).strip().casefold()
    country_prefix = country_image_names.get(country_key)

    indicators = [
        (
            "01. BOD CHANGE",
            "Biochemical Oxygen Demand · 생물학적 산소요구량",
            "BOD"
        ),
        (
            "02. DO CHANGE",
            "Dissolved Oxygen · 용존산소량",
            "DO"
        ),
        (
            "03. pH CHANGE",
            "Potential of Hydrogen · 수소이온농도",
            "pH"
        )
    ]

    for title, subtitle, indicator in indicators:

        st.markdown(
            f"""
            <h3 style='color:#45D8F0;'>{title}</h3>
            <p style='color:#A9C7D9;'>{subtitle}</p>
            """,
            unsafe_allow_html=True
        )

        if country_prefix is not None:

            image_path = f"images/{country_prefix}_{indicator}.png"

            if os.path.isfile(image_path):
                st.image(
                    image_path,
                    use_container_width=True
                )
            else:
                st.warning(
                    f"이미지를 찾을 수 없습니다: {image_path}"
                )

        else:
            st.warning(
                f"국가 이름을 확인할 수 없습니다: {selected_country}"
            )

        st.divider()




    # 종합 분석 영역
    st.markdown(
        "<h3 style='color:#45D8F0;'>"
        "04. WATER QUALITY INSIGHT"
        "</h3>",
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div style='background-color:#102D42;
        padding:25px; border-radius:15px;
        border:1px solid #35566C;'>
            <p style='color:#A9C7D9;'>
            실제 수질 데이터 분석 결과를 바탕으로
            해당 국가의 수질 변화와 주요 문제점을
            정리할 공간입니다.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    if selected_country in SIMULATION_DATA:

        st.divider()

        st.markdown(
            "<h2 style='color:#45D8F0;'>POLICY SIMULATION</h2>",
            unsafe_allow_html=True
        )

        st.write(
            SIMULATION_DATA[selected_country]["policy"]
        )

        st.caption(
            "Explore a hypothetical policy scenario."
        )

        if st.button("RUN SIMULATION →", use_container_width=True):
            st.session_state.page = "simulation"
            st.rerun()
if st.session_state.page == "simulation":

    country = st.session_state.selected_country

    if country not in SIMULATION_DATA:
        st.warning("Simulation data is unavailable.")

        if st.button("BACK TO MAP"):
            st.session_state.page = "map"
            st.rerun()

    else:
        before, after = calculate_simulation(country)

        st.markdown(
            f"""
            <h1 style='text-align:center; color:#45D8F0;'>
            {country.upper()}
            </h1>
            <p style='text-align:center; color:#A9C7D9;'>
            POLICY SIMULATION RESULT
            </p>
            """,
            unsafe_allow_html=True
        )

        st.divider()

        st.subheader(SIMULATION_DATA[country]["policy"])

        st.caption("Hypothetical scenario · Assumed policy effects")

        for indicator in ["pH", "DO", "BOD"]:

            st.markdown(
                f"<h3 style='color:#45D8F0;'>{indicator} COMPARISON</h3>",
                unsafe_allow_html=True
            )

            chart_data = pd.DataFrame({
                "Period": ["Before", "After"],
                "Value": [
                    before[indicator],
                    after[indicator]
                ]
            })

            fig = px.bar(
                chart_data,
                x="Period",
                y="Value",
                color="Period",
                text="Value",
                color_discrete_map={
                    "Before": "#35566C",
                    "After": "#45D8F0"
                }
            )

            fig.update_traces(
                texttemplate="%{y:.3f}",
                textposition="outside"
            )

            fig.update_layout(
                paper_bgcolor="#071A2A",
                plot_bgcolor="#071A2A",
                font_color="#EAF5FF",
                height=350,
                showlegend=False,
                xaxis_title="",
                yaxis_title=indicator,
                margin=dict(l=20, r=20, t=30, b=30)
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
                config={"displayModeBar": False, "staticPlot": True}
            )

            change = after[indicator] - before[indicator]

            st.markdown(
    f"""
    <p style="color:#45D8F0; font-size:18px; font-weight:bold;">
        {indicator} Change: {change:+.3f}
    </p>
    """,
    unsafe_allow_html=True

            )
            st.divider()

        if st.button("← BACK TO ANALYSIS"):
            st.session_state.page = "analysis"
            st.rerun()