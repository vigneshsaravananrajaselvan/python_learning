s = input().split()
nums = []
for word in s:
    clean_word = word.strip(".,!?")
    if clean_word.isdigit():
        nums.append(int(clean_word))
print(max(nums))