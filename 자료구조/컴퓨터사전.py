
expenses = {
    "식비": 35000,
    "교통비": 12000,
    "카페": 9000,
    "책": 15000,
}

print(expenses.keys()) #dict_keys(['식비', '교통비', '카페', '책'])
print(expenses.values()) #dict_values([35000, 12000, 9000, 15000])
total = sum(expenses.calues()) #비용의 합계
print(f"{total:>7,}원") #71,000

def calculate_total(items):
    """지출 항목들의 금액을 모두 더해 합계를 반환합니다."""
    return sum(items.values())

# 항목별 금액을 일정한 폭으로 정렬해 출력합니다.
print("이번 주 용돈기입장")
print("-" * 24)
for category, amount in expenses.items():
    print(f"{category:<8} {amount:>8,}원")
print("-" * 24)
print(f"{'합계':<8} {calculate_total(expenses):>8,}원")




















