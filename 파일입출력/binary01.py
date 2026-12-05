# 바이너리 파일 - 사진 읽고 복사
with open("output/cat.jpg", "rb") as f1:
    data = f1.read()

with open("output/cat_copy.jpg", "wb") as f2:
    f2.write(data)

print("복사 완료, 크기:", len(data), "B")





















