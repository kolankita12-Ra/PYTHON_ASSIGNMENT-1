import math
def calculate_gcd_lcm(x , y) :
    
    x , y = map(int , input() .split())
    gcd = math.gcd(x , y)
    lcm = (x * y) // gcd
    print(lcm , gcd)
