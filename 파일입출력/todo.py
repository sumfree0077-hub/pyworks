# 오늘 할 일을 입력받아 파일에 저장하기
with open("todo.txt", "a", encoding="utf-8") as f:

    while True:
        todo = input("오늘 할 일을 입력하세요: ")

        # 빈 줄을 입력하면 반복 종료
        if todo == "":
            break

        # 입력한 할 일을 파일에 한 줄씩 저장
        f.write(todo + "\n")

# 저장된 파일 전체 읽기
with open("todo.txt", "r", encoding="utf-8") as f:

    print("\n[오늘의 할 일 목록]")

    # 할 일에 1번부터 번호 붙이기
    for i, line in enumerate(f, start=1):
        print(f"{i}. {line.strip()}")
















