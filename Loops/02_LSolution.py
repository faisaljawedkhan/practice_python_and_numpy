sumEvenNUm = range(1, 101)
evensum = 0

for sums in sumEvenNUm:
    if sums % 2 == 0:
        evensum = sums + evensum
    
print(f"Sum of Even Numbers is: {evensum}")