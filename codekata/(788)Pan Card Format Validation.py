pan = input().strip()
if (len(pan) == 10 and 
    pan[:5].isalpha() and 
    pan[5:9].isdigit() and 
    pan[9].isalpha()):
    print("Yes")
else:
    print("No")