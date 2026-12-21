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

# 3. 오늘의 급식 메뉴 목록과 그림 주소 (딕셔너리 형태)
# "메뉴 이름": "그림 주소" 쌍으로 저장합니다.
menu_items = {
    "추가밥": "https://greatsong.github.io/screens/meal/d/ffd61b1c73.webp",
    "영양닭죽": "https://greatsong.github.io/screens/meal/d/fd51d3a46a.webp",
    "돈육메추리알조림": "https://greatsong.github.io/screens/meal/d/a83c6acd75.webp",
    "오징어초무침": "https://greatsong.github.io/screens/meal/d/800f37310d.webp",
    "동치미": "https://greatsong.github.io/screens/meal/d/79163127dc.webp",
    "군고구마": "https://greatsong.github.io/screens/meal/d/2a390e876f.webp",
    "흰우유": "https://greatsong.github.io/screens/meal/d/d09169bac5.webp"
}

# 4. 메뉴별 하트 수를 저장할 공간 만들기 (session_state)
# 스트림릿은 버튼을 누를 때마다 코드를 처음부터 다시 실행하므로,
# 숫자가 0으로 초기화되지 않도록 session_state라는 기억 공간에 저장합니다.
if "likes" not in st.session_state:
    # 처음 실행할 때만 모든 메뉴의 하트 수를 0으로 설정합니다.
    st.session_state.likes = {menu: 0 for menu in menu_items}

# 5. 버튼을 눌렀을 때 실행될 함수 정의
def add_like(menu_name):
    """해당 메뉴의 하트 수를 1 증가시키는 함수"""
    st.session_state.likes[menu_name] += 1

# 6. 메뉴를 한 줄씩 화면에 출력하기 (그림 + 메뉴 이름 + 하트 버튼)
for menu, img_url in menu_items.items():
    # 한 줄을 3칸으로 나눕니다. (그림: 1, 메뉴 이름: 3, 하트 버튼: 1.2)
    # vertical_alignment="center"는 그림, 글자, 버튼의 세로 가운데를 맞춰줍니다.
    col_img, col_name, col_btn = st.columns([1, 3, 1.2], vertical_alignment="center")

    with col_img:
        # 메뉴 그림을 보여줍니다. (width로 그림 크기를 알맞게 조절합니다.)
        st.image(img_url, width=70)

    with col_name:
        # 메뉴 이름을 글자로 크게 보여줍니다.
        st.markdown(f"#### {menu}")

    with col_btn:
        # 현재 메뉴에 저장된 하트 수를 가져옵니다.
        count = st.session_state.likes[menu]
        
        # 하트 버튼 생성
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
