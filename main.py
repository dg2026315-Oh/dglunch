import streamlit as st

# 1. 웹 페이지 기본 설정 (브라우저 탭 제목, 아이콘)
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍱",
    layout="centered"
)

# 2. 앱 화면 맨 위에 제목과 날짜 보여주기
st.title("두근두근 급식실 🍱")
st.subheader("📅 12월 21일(월) 점심 메뉴")
st.write("오늘 급식에서 가장 기대되거나 맛있는 메뉴에 하트를 눌러주세요!")
st.divider()  # 가로 구분선 추가

# 3. 오늘의 급식 메뉴 목록 (리스트)
menu_list = [
    "추가밥",
    "영양닭죽",
    "돈육메추리알조림",
    "오징어초무침",
    "동치미",
    "군고구마",
    "흰우유"
]

# 4. 메뉴별 하트 수를 저장할 공간 만들기 (session_state)
# 스트림릿은 버튼을 누를 때마다 코드를 처음부터 다시 실행하므로,
# 숫자가 0으로 초기화되지 않도록 session_state라는 기억 공간에 저장합니다.
if "likes" not in st.session_state:
    # 처음 실행할 때만 모든 메뉴의 하트 수를 0으로 설정합니다.
    st.session_state.likes = {menu: 0 for menu in menu_list}

# 5. 버튼을 눌렀을 때 실행될 함수 정의
def add_like(menu_name):
    """해당 메뉴의 하트 수를 1 증가시키는 함수"""
    st.session_state.likes[menu_name] += 1

# 6. 메뉴를 한 줄씩 화면에 출력하고 하트 버튼 달기
for menu in menu_list:
    # 한 줄을 왼쪽(메뉴 이름, 3 비율)과 오른쪽(하트 버튼, 1 비율)으로 나눕니다.
    col1, col2 = st.columns([3, 1])

    with col1:
        # 메뉴 이름을 글자로 크게 보여줍니다.
        st.markdown(f"#### 🍽️ {menu}")

    with col2:
        # 현재 메뉴에 저장된 하트 수를 가져옵니다.
        count = st.session_state.likes[menu]
        
        # 버튼 생성
        # - label: 버튼에 표시될 글자 (예: ❤️ 0)
        # - key: 스트림릿에서 각 버튼을 구분하기 위한 고유 이름
        # - on_click: 버튼을 클릭했을 때 실행할 함수
        # - args: 함수에 넘겨줄 값 (반드시 튜플 형태여야 해서 뒤에 쉼표 붙임)
        st.button(
            label=f"❤️ {count}",
            key=f"btn_{menu}",
            on_click=add_like,
            args=(menu,),
            use_container_width=True  # 버튼 너비를 오른쪽 칸에 꽉 채움
        )

# 7. 하단 안내 문구
st.divider()
st.caption("※ stlite(브라우저) 환경에서는 새로고침 시 하트 수가 초기화됩니다.")
