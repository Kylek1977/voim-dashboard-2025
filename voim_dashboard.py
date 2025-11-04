import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, date
import json
import os

# 페이지 설정
st.set_page_config(
    page_title="VOIM 2025 실행전략 대시보드",
    page_icon="📊",
    layout="wide"
)

# CSS 스타일 적용
st.markdown("""
<style>
    .main {
        padding: 0rem 1rem;
    }
    .stButton>button {
        background-color: #1e3a5f;
        color: white;
    }
    .stSelectbox>div>div {
        background-color: #f0f2f6;
    }
    div[data-testid="metric-container"] {
        background-color: #f0f2f6;
        border: 1px solid #cccccc;
        padding: 10px;
        border-radius: 5px;
        margin: 5px;
    }
</style>
""", unsafe_allow_html=True)

# 데이터 파일 경로
DATA_FILE = "voim_strategy_data.json"

# 초기 데이터 구조
def get_initial_data():
    return {
        "kpis": {
            "revenue": {"target": 350, "current": 275, "unit": "억원"},
            "profit_rate": {"target": 10, "current": -1.8, "unit": "%"},
            "customers": {"target": 110, "current": 67, "unit": "개"},
            "solutions": {"target": 2, "current": 0, "unit": "개"}
        },
        "actions": [
            {
                "id": 1,
                "strategy": "실행전략1: 기존사업 Cross-Sell",
                "sub_strategy": "1-1. 신분증/스캐너/OCR/PPR Cross-Sell",
                "action": "10개 고객사 Cross-Sell 실행",
                "owner": "김현준",
                "pm": "김현준",
                "start_date": "2025-01-01",
                "end_date": "2025-12-31",
                "status": "대기중",
                "progress": 0,
                "kpi": "Cross-Sell 고객수: 10개",
                "note": "연중 지속 과제"
            },
            {
                "id": 2,
                "strategy": "실행전략1: 기존사업 Cross-Sell",
                "sub_strategy": "1-1. 신분증/스캐너/OCR/PPR Cross-Sell",
                "action": "차세대 AI OCR활용 시범사업(2개)",
                "owner": "오용철",
                "pm": "김현준",
                "start_date": "2025-03-01",
                "end_date": "2025-12-31",
                "status": "대기중",
                "progress": 0,
                "kpi": "AI OCR 시범사업: 2개",
                "note": ""
            },
            {
                "id": 3,
                "strategy": "실행전략1: 기존사업 Cross-Sell",
                "sub_strategy": "1-1. 신분증/스캐너/OCR/PPR Cross-Sell",
                "action": "10억규모 신규고객증대-2건확보",
                "owner": "김현준",
                "pm": "김현준",
                "start_date": "2025-01-01",
                "end_date": "2025-07-31",
                "status": "진행중",
                "progress": 30,
                "kpi": "신규고객 매출: 10억원",
                "note": "1분기 영업활동 중"
            },
            {
                "id": 4,
                "strategy": "실행전략1: 기존사업 Cross-Sell",
                "sub_strategy": "1-1. 신분증/스캐너/OCR/PPR Cross-Sell",
                "action": "Sales Lead 누락(0) 주요획득(3건)",
                "owner": "조유진",
                "pm": "김현준",
                "start_date": "2025-01-01",
                "end_date": "2025-12-31",
                "status": "대기중",
                "progress": 0,
                "kpi": "주요 Sales Lead: 3건",
                "note": "CRM 시스템 구축 필요"
            },
            {
                "id": 5,
                "strategy": "실행전략2: NEW 가치솔루션",
                "sub_strategy": "2-1. 민원창구 업무통합 솔루션",
                "action": "MVP 출시 및 예산 확보",
                "owner": "김현준",
                "pm": "김현준",
                "start_date": "2025-06-01",
                "end_date": "2025-11-30",
                "status": "대기중",
                "progress": 0,
                "kpi": "MVP 출시: 1건",
                "note": "정부 예산 확보 중요"
            },
            {
                "id": 6,
                "strategy": "실행전략2: NEW 가치솔루션",
                "sub_strategy": "2-2. 대면 S.W+H.W 결합",
                "action": "신형 네트워크 스캐너 출시",
                "owner": "이재성",
                "pm": "김현준",
                "start_date": "2025-04-01",
                "end_date": "2025-09-30",
                "status": "대기중",
                "progress": 0,
                "kpi": "신제품 출시: 1건",
                "note": "H/W 개발 진행"
            },
            {
                "id": 7,
                "strategy": "실행전략3: 사업수익 창출",
                "sub_strategy": "3-1. 고부가가치 사업 집중",
                "action": "주요사업 구조개선/대체재 확보",
                "owner": "CEO",
                "pm": "CEO",
                "start_date": "2025-01-01",
                "end_date": "2025-11-30",
                "status": "대기중",
                "progress": 0,
                "kpi": "구조개선 완료: 100%",
                "note": "전략적 의사결정"
            },
            {
                "id": 8,
                "strategy": "실행전략3: 사업수익 창출",
                "sub_strategy": "3-3. 철저한 성과관리",
                "action": "조직성과체계 고도화",
                "owner": "송현희",
                "pm": "송현희",
                "start_date": "2025-03-01",
                "end_date": "2025-11-30",
                "status": "대기중",
                "progress": 0,
                "kpi": "시스템 구축: 100%",
                "note": "KPI/OKR 시스템"
            }
        ]
    }

# 데이터 저장/로드 함수
def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    else:
        initial_data = get_initial_data()
        save_data(initial_data)
        return initial_data

# 세션 상태 초기화
if 'data' not in st.session_state:
    st.session_state.data = load_data()

# 헤더
st.markdown("""
<h1 style='text-align: center; color: #1e3a5f;'>VOIM 2025년 실행전략 관리 대시보드</h1>
<p style='text-align: center; font-size: 18px;'>고객이 먼저 찾는 대체 불가능한 보임</p>
""", unsafe_allow_html=True)

# 탭 생성
tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 대시보드", "📋 액션관리", "📈 진행현황", "🎯 KPI 관리", "📥 데이터 관리"])

# 탭1: 대시보드
with tab1:
    # KPI 카드
    st.subheader("핵심 KPI")
    col1, col2, col3, col4 = st.columns(4)
    
    kpis = st.session_state.data['kpis']
    
    with col1:
        revenue_rate = (kpis['revenue']['current'] / kpis['revenue']['target']) * 100
        st.metric(
            "매출액",
            f"{kpis['revenue']['current']}{kpis['revenue']['unit']}",
            f"{revenue_rate:.1f}% / 목표 {kpis['revenue']['target']}{kpis['revenue']['unit']}"
        )
    
    with col2:
        st.metric(
            "영업이익률",
            f"{kpis['profit_rate']['current']}{kpis['profit_rate']['unit']}",
            f"목표 {kpis['profit_rate']['target']}{kpis['profit_rate']['unit']}"
        )
    
    with col3:
        customer_rate = (kpis['customers']['current'] / kpis['customers']['target']) * 100
        st.metric(
            "핵심거래 고객수",
            f"{kpis['customers']['current']}{kpis['customers']['unit']}",
            f"{customer_rate:.1f}% / 목표 {kpis['customers']['target']}{kpis['customers']['unit']}"
        )
    
    with col4:
        st.metric(
            "혁신솔루션 런칭",
            f"{kpis['solutions']['current']}{kpis['solutions']['unit']}",
            f"목표 {kpis['solutions']['target']}{kpis['solutions']['unit']}"
        )
    
    # 전략별 진행현황
    st.subheader("전략별 진행현황")
    
    df = pd.DataFrame(st.session_state.data['actions'])
    
    # 전략별 진행률 계산
    strategy_progress = df.groupby('strategy')['progress'].mean().reset_index()
    
    fig = px.bar(strategy_progress, x='strategy', y='progress',
                 title="실행전략별 평균 진행률(%)",
                 color='progress',
                 color_continuous_scale=['red', 'yellow', 'green'])
    fig.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig, use_container_width=True)
    
    # 상태별 현황
    col1, col2 = st.columns(2)
    
    with col1:
        status_counts = df['status'].value_counts()
        fig_pie = px.pie(values=status_counts.values, names=status_counts.index,
                        title="액션아이템 상태 분포")
        fig_pie.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        # 담당자별 업무 현황
        owner_counts = df['owner'].value_counts().head(10)
        fig_bar = px.bar(x=owner_counts.values, y=owner_counts.index,
                        orientation='h', title="담당자별 액션아이템 수")
        st.plotly_chart(fig_bar, use_container_width=True)

# 탭2: 액션관리
with tab2:
    st.subheader("액션아이템 관리")
    
    # 필터 섹션
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        strategy_filter = st.selectbox(
            "실행전략 필터",
            ["전체"] + df['strategy'].unique().tolist()
        )
    
    with col2:
        status_filter = st.selectbox(
            "상태 필터",
            ["전체", "대기중", "진행중", "완료", "지연"]
        )
    
    with col3:
        owner_filter = st.selectbox(
            "담당자 필터",
            ["전체"] + sorted(df['owner'].unique().tolist())
        )
    
    # 필터링된 데이터
    filtered_df = df.copy()
    if strategy_filter != "전체":
        filtered_df = filtered_df[filtered_df['strategy'] == strategy_filter]
    if status_filter != "전체":
        filtered_df = filtered_df[filtered_df['status'] == status_filter]
    if owner_filter != "전체":
        filtered_df = filtered_df[filtered_df['owner'] == owner_filter]
    
    # 액션아이템 테이블
    st.subheader(f"액션아이템 목록 (총 {len(filtered_df)}개)")
    
    # 편집 가능한 데이터프레임 표시
    for idx, row in filtered_df.iterrows():
        with st.expander(f"{row['action']} - {row['owner']} ({row['status']})"):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.write(f"**전략:** {row['strategy']}")
                st.write(f"**세부전략:** {row['sub_strategy']}")
                st.write(f"**PM:** {row['pm']}")
            
            with col2:
                st.write(f"**시작일:** {row['start_date']}")
                st.write(f"**종료일:** {row['end_date']}")
                st.write(f"**KPI:** {row['kpi']}")
            
            with col3:
                # 상태 변경
                new_status = st.selectbox(
                    "상태 변경",
                    ["대기중", "진행중", "완료", "지연"],
                    index=["대기중", "진행중", "완료", "지연"].index(row['status']),
                    key=f"status_{row['id']}"
                )
                
                # 진행률 변경
                new_progress = st.slider(
                    "진행률(%)",
                    0, 100, row['progress'],
                    key=f"progress_{row['id']}"
                )
                
                # 업데이트 버튼
                if st.button("업데이트", key=f"update_{row['id']}"):
                    # 데이터 업데이트
                    for action in st.session_state.data['actions']:
                        if action['id'] == row['id']:
                            action['status'] = new_status
                            action['progress'] = new_progress
                            break
                    save_data(st.session_state.data)
                    st.success("업데이트 완료!")
                    st.rerun()

# 탭3: 진행현황
with tab3:
    st.subheader("월별 진행현황")
    
    # 간트 차트 생성
    gantt_data = []
    for action in st.session_state.data['actions']:
        gantt_data.append({
            'Task': action['action'][:30] + '...' if len(action['action']) > 30 else action['action'],
            'Start': action['start_date'],
            'Finish': action['end_date'],
            'Resource': action['owner'],
            'Progress': action['progress'],
            'Status': action['status']
        })
    
    df_gantt = pd.DataFrame(gantt_data)
    
    # Plotly 간트 차트
    fig = px.timeline(df_gantt, x_start="Start", x_end="Finish", y="Task",
                     color="Status", hover_data=["Resource", "Progress"])
    fig.update_layout(height=800, title="액션아이템 타임라인")
    st.plotly_chart(fig, use_container_width=True)
    
    # 월별 완료 예정 현황
    st.subheader("월별 완료 예정 현황")
    monthly_data = []
    for action in st.session_state.data['actions']:
        end_month = pd.to_datetime(action['end_date']).strftime('%Y-%m')
        monthly_data.append({
            '월': end_month,
            '전략': action['strategy'],
            '액션': action['action']
        })
    
    df_monthly = pd.DataFrame(monthly_data)
    monthly_counts = df_monthly.groupby(['월', '전략']).size().reset_index(name='건수')
    
    fig_monthly = px.bar(monthly_counts, x='월', y='건수', color='전략',
                        title="월별 완료 예정 액션아이템")
    st.plotly_chart(fig_monthly, use_container_width=True)

# 탭4: KPI 관리
with tab4:
    st.subheader("KPI 관리")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("### 현재 KPI 설정")
        for kpi_name, kpi_data in st.session_state.data['kpis'].items():
            st.write(f"**{kpi_name}**")
            st.write(f"- 목표: {kpi_data['target']}{kpi_data['unit']}")
            st.write(f"- 현재: {kpi_data['current']}{kpi_data['unit']}")
            st.write("---")
    
    with col2:
        st.write("### KPI 업데이트")
        kpi_to_update = st.selectbox(
            "업데이트할 KPI 선택",
            list(st.session_state.data['kpis'].keys())
        )
        
        if kpi_to_update:
            current_kpi = st.session_state.data['kpis'][kpi_to_update]
            new_current = st.number_input(
                f"현재 실적 ({current_kpi['unit']})",
                value=float(current_kpi['current']),
                step=0.1
            )
            
            if st.button("KPI 업데이트"):
                st.session_state.data['kpis'][kpi_to_update]['current'] = new_current
                save_data(st.session_state.data)
                st.success("KPI가 업데이트되었습니다!")
                st.rerun()

# 탭5: 데이터 관리
with tab5:
    st.subheader("데이터 관리")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("### 새 액션아이템 추가")
        with st.form("new_action"):
            new_strategy = st.selectbox(
                "실행전략",
                ["실행전략1: 기존사업 Cross-Sell",
                 "실행전략2: NEW 가치솔루션",
                 "실행전략3: 사업수익 창출"]
            )
            new_sub_strategy = st.text_input("세부전략")
            new_action = st.text_input("액션아이템")
            new_owner = st.text_input("담당자")
            new_pm = st.text_input("PM")
            new_start = st.date_input("시작일")
            new_end = st.date_input("종료일")
            new_kpi = st.text_input("KPI/목표")
            new_note = st.text_area("비고")
            
            if st.form_submit_button("추가"):
                new_id = max([a['id'] for a in st.session_state.data['actions']]) + 1
                st.session_state.data['actions'].append({
                    "id": new_id,
                    "strategy": new_strategy,
                    "sub_strategy": new_sub_strategy,
                    "action": new_action,
                    "owner": new_owner,
                    "pm": new_pm,
                    "start_date": new_start.strftime("%Y-%m-%d"),
                    "end_date": new_end.strftime("%Y-%m-%d"),
                    "status": "대기중",
                    "progress": 0,
                    "kpi": new_kpi,
                    "note": new_note
                })
                save_data(st.session_state.data)
                st.success("새 액션아이템이 추가되었습니다!")
                st.rerun()
    
    with col2:
        st.write("### 데이터 내보내기/가져오기")
        
        # CSV 다운로드
        df_export = pd.DataFrame(st.session_state.data['actions'])
        csv = df_export.to_csv(index=False, encoding='utf-8-sig')
        st.download_button(
            label="CSV로 다운로드",
            data=csv,
            file_name=f"voim_actions_{datetime.now().strftime('%Y%m%d')}.csv",
            mime='text/csv'
        )
        
        # JSON 백업
        json_str = json.dumps(st.session_state.data, ensure_ascii=False, indent=2)
        st.download_button(
            label="전체 데이터 백업 (JSON)",
            data=json_str,
            file_name=f"voim_backup_{datetime.now().strftime('%Y%m%d')}.json",
            mime='application/json'
        )

# 푸터
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>보임테크놀러지(주) | 2025 실행전략 관리 시스템</p>
</div>
""", unsafe_allow_html=True)