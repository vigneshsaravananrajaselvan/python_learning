n = int(input())
words = input().split()
stack = []
for word in words:
    if stack and stack[-1] == word:
        stack.pop()
    else:
        stack.append(word)
print(len(stack))