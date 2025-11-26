def vowel(ch):
    if ch == 'a' or ch == 'A':
        return "is vowel"
    elif ch == 'e' or ch == 'E':
        return "is vowel"
    elif ch == 'i' or ch == 'I':
        return "is vowel"
    elif ch == 'o' or ch == 'O':
        return "is vowel"
    elif ch == 'u' or ch == 'U':
        return "is vowel"
    else:
        return "not vowel"

ch = input("enter a character : ")
print(vowel(ch))
