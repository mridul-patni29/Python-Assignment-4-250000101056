def is_palindrome(s):
    s = s.lower()
    return s == s[::-1]
 
for w in ("madam", "python", "Level"):
    print(w, "->", is_palindrome(w))
