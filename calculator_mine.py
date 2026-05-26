# Build a calculator that does mul, div, add, sub
import math

def main():
    x = int(input("input x : "))
    y = int(input("Does your process require a 2nd int? If yes: "))

    sign = input("input method : ")
# Find a way to implement the signage with user's inputted number and sign
    if sign == "*":
        val = mul(x,y)
        print("Your multiple is", val)
    elif sign == "/":
        value = div(x, y)
        print("Answer: ", value)

    elif sign in signage:
        ans = signage[sign](x)
        print(ans)
    else:
        print("Unrecognizable sign")

def mul(val1, val2): 
    val = val1 * val2
    return val

def div(val1, val2):
    val = val1 / val2
    return val

signage = {
    "sqrt" : math.sqrt,
    "tan" : math.tan,
    "sin" : math.sin,
    "cos" : math.cos,
    "!" : math.factorial,
    "^" : math.pow,
    "log" : math.log,
    "*" : mul,
    "/" : div
}

if __name__ == "__main__":
    main()