n = int(input())
row = [ 1 ]
for _ in range (n) :
    print(*row)
    row = [ 1 ] + row[ i ] + row[ i+1 ] 