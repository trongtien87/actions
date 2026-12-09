import sys

prices = [20, 35, 30]
total = sum(prices)
expected = 85

print(f"Total is {total}, expected {expected}")
if total != expected:
    print(f"::error::Total {total} does not match {expected}")
    sys.exit(1)
