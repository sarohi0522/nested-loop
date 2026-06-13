string = input("Enter a word:")
char = input("Enter a character:")

i = 0
count = 0
while i < len(string):
    if string[i] == char:
        count = count + 1
    i = i + 1
print("The charectar occured", count, "times in the word")