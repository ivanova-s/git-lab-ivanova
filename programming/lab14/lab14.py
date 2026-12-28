n = int(input())
words = []
for i in range(n):
    words.extend(input().split())
d = {}
for word in words:
    letter = word[0].lower()
    if letter.isalpha():
        d.setdefault(letter, []).append(word)
sortedd = {}
for key in sorted(d):
    sortedd[key] = sorted(d[key])
print(sortedd)
letter1 = None
maxcount = 0
for key in sortedd:
    if len(sortedd[key]) > maxcount:
        maxcount = len(sortedd[key])
        letter1 = key
print("Больше всего слов начинается на букву", letter1, "-", maxcount)
