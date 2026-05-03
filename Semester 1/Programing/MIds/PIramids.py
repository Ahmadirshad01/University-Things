for row in range(1,6):
    for col in range(1,6-row):
        print(" " , end = " ")
    for col in range(1,row+1):
        print("*" , end = " ")
    for col in range(2,row+1):
        print("*" , end = " ")
    print()
    
# ================inverted piramid=========================
for row in range(1,6):
    for col in range(2,row+1):
        print(" ", end=" ")
    for col in range(6-row):
        print("*" , end = " ")
    for col in range(1,6-row):
        print("*" , end = " ")
    print()