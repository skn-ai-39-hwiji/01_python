""" list

- 컨테이너(묶다)형 자료형이자 시퀀스(순서,index) 자료형

- 여러 값(lieral)을 묶어서 관리

- list에 값이 저장된 순서(index)를 기억한다.

- 같은 시퀀스 자료형으로 str, tuple이 있다.
"""

print("--- list ---")
lst = [10, 20, 30] # int 3개를 저장한 list

print(f'lst: {lst} - {type(lst)}')
# lst: [10, 20, 30] - <class 'list'>

print(f'lst[0]: {lst[0]} - {type(lst[0])}')
# lst[0]: 10 - <class 'int'>


print("--- list 요소 추가/삭제  ---")
"""
- list는 값을 추가하거나 삭제할 수 있는 
  mutable 자료형이다.

- mutable 자료형: list, set, dict
- immutable 자료형: int, float, bool, str, tuple
"""

print("--- list mutable 확인 ---")
lst = [1, 2, 3, 4]

# id() 함수: 변수에 저장된 값(객체)의 식별 코드 반환
print(id(lst)) # 1452303719936

before_id = id(lst)

# list.append(값)
# - 지정된 list 제일 끝에 값 추가
lst.append(5)

after_id = id(lst)

print(lst, id(lst)) # 5 추가 확인, id 유지 확인
print(before_id == after_id) # 이전, 현재 id 비교




