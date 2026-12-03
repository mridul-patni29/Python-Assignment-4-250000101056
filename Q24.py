def count_vowels(s):
    return sum(1 for ch in s.lower() if ch in "aeiou")
 
print("Vowels in 'Programming Language' =", count_vowels("Programming Language"))
