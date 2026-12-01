print("enter a string :")
s = input()
s1 = s.lower()

vowels = 0
consonants = 0
digits = 0
spaces = 0


for c in s1:
    if c in "aeiou":
        vowels += 1
    elif c>= "a" and c<= "z":
        consonants += 1
    elif c>= "0" and c<="9":
        digits += 1
    elif c == " ":
        spaces +=1
print("vowels = ",vowels)           
print("consonants = ",consonants)           
print("digits = ",digits)           
print("spaces = ",spaces)           
            
