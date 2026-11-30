def inputs(dt):
    while True:
        try:
            return float(input(dt))
        except Exception:
            print("that seems wrong, try again? only type numbers ")
def calcdelta(a,b,c):
    return b**2 -4*a*c
def solveifdelta(a,b,c,delta):
    return {(-b - (delta)**0.5)/(2*a) ,  (-b + (delta**0.5))/(2*a)}
def solve(a,b,c):
    if a == 0:
        if b == 0:
            if c == 0:
                return {"R"}
            return {}
        return {-c/b}
    delta = calcdelta(a,b,c)
    if delta >= 0:
        return solveifdelta(a,b,c,delta)
    return {}

    
a = inputs("value of a: ")
b = inputs("value of b: ")
c = inputs("value of c: ")
solution = solve(a,b,c)
if len(solution) == 1:
    print(f"the solution is: {list(solution)[0]}")
elif len(solution) == 2:
    print(f"the solutions are {list(solution)[0]} and {list(solution)[1]}")
else:
    print("no solutions")
