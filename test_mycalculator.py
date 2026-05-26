from calculator_mine import mul, div

def main():
    test_signage()

def test_signage():
    assert mul(6, 8) == 48
    assert div(2,9) == 0.2222222222222222

main()