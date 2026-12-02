#Angelina Del Vicario
#Date: 12/2/2026
#Lab 12
#Week 12

sentence = input("Enter a sentence or phrase: ")

csentence = sentence.strip()
print("Cleaned sentence:", csentence)

print("First character:", csentence[0])
print("Last Character: ", csentence[-1])

print("Length:", len(csentence))

print("First 3 letters:", csentence[0:3])
print("Letters 2 to 5:", csentence[1:5])

print("Uppercase:", csentence.upper())
print("Lowercase:",csentence.lower())

print("Replaced with some dashes:",csentence.replace("","-"))

words = csentence.split()
print("Words:", words)

print("Each word on a new line:")
for word in words:
    print(word)
