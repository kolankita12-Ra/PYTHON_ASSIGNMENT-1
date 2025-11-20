amount = int(input())
denomination_input = input()
fifty_notes = amount // 50
remaining = amount % 50
twenty_notes = remaining // 20
remaining %= 20
ten_notes = remaining// 10
remaining %= 10
five_notes = remaining // 5
remaining %= 5
two_notes = remaining // 2
remaining%= 2
one_notes = remaining// 1
print(f"50 rupees note: {fifty_notes}")
print(f"20 rupees note: {twenty_notes}")
print(f"10 rupees note: {ten_notes}")
print(f"5 rupees note: {five_notes}")
print(f"2 rupees note: {two_notes}")
print(f"1 rupees note: {one_notes}")
