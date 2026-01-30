n=input("enetr a string:")
vowel=consonent=0
for ch in n:
    if ch.isalpha():
        if ch in "aeiou":
            vowel=vowel+1
        else:
            consonent=consonent+1

print("the vowels in this sentence is:",vowel) 
print("the consonent in this sentence is:",consonent) 
