print("--- Fibonacci Sequence ---")
terms = int(input("How many terms? "))
n1, n2 = 0, 1
for _ in range(terms):
    print(n1, end=" ")
    nth = n1 + n2
    n1 = n2
    n2 = nth

print("\nThis Output is Produced by Moh Anas !")