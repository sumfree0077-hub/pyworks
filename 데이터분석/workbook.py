
from openpyxl import Workbook

#새 엑셀 파일 만들고 쓰기
wb = Workbook() # 새 통합문서
ws = wb.active # 기본시트 선택
ws.title = "출석부" # 시트이름 "출석부"

ws["A1"] = "이름" # 셀 주소로 쓰기
ws["B1"] = "출석일수"
ws.append(["김민준", 5]) # 한 행 추가
ws.append(["이서연", 5])
ws.append(["박지훈", 5])


wb.save("출석부.xlsx")#파일로저장
















