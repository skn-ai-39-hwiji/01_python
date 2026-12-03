# my_todo_list.py
"""
# streamlit, 파일 입출력 등을 이용해서
# Todo List 바이브 코딩 해보기

# - 입력된 내용(할 일 목록) 을 파일에 저장
# - 서버를 킬 때 "할 일 목록"이 저장된 파일을 다시 읽어옴
"""


from pathlib import Path

import streamlit as st


# 실행 위치와 관계없이 이 파이썬 파일 옆에 저장합니다.
todo_file = Path(__file__).with_name("todos.txt")

st.title("할 일 목록")

with st.form("add_todo", clear_on_submit=True):
    todo = st.text_input("할 일")
    submitted = st.form_submit_button("추가")

if submitted:
    todo = todo.strip()
    if todo:
        try:
            # 이어쓰기 모드로 기존 목록을 보존합니다.
            with todo_file.open("a", encoding="utf-8") as file:
                file.write(todo + "\n")
        except OSError as error:
            st.error(f"할 일을 저장하지 못했습니다. {error}")
        else:
            st.success("할 일을 추가했습니다.")
    else:
        st.warning("할 일을 입력해 주세요.")

# 화면을 표시할 때마다 저장된 목록을 읽습니다.
try:
    todos = todo_file.read_text(encoding="utf-8").splitlines()
except FileNotFoundError:
    st.info("아직 등록된 할 일이 없습니다.")
except (OSError, UnicodeError) as error:
    st.error(f"할 일 목록을 읽지 못했습니다. {error}")
else:
    if todos:
        for index, item in enumerate(todos):
            item_column, action_column = st.columns([4, 1])
            item_column.text(f"{index + 1}. {item}")
            if action_column.button("삭제", key=f"delete_{index}_{item}"):
                remaining = todos.copy()
                del remaining[index]
                try:
                    with todo_file.open("w", encoding="utf-8") as file:
                        for remaining_item in remaining:
                            file.write(remaining_item + "\n")
                except OSError as error:
                    st.error(f"할 일을 삭제하지 못했습니다. {error}")
                else:
                    st.rerun()
    else:
        st.info("아직 등록된 할 일이 없습니다.")



