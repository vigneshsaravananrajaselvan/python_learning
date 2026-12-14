h, w = map(int, input().strip().split())
h_m = h / 100
bmi = round(w / (h_m * h_m), 1)
print(f"{bmi:.1f}")
if bmi < 19:
    print("Follow a Calorie Surplus Diet Plan")
elif bmi <= 25:
    print("Maintain your Current Diet Plan")
else:
    print("Follow a Calorie Deficit Diet Plan")