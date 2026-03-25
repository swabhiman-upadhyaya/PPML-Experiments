def reverese_str(s):
    if len(s) == 0:
        return s
    else:
        return reverese_str(s[1:] + s[0])

print(reverese_str("hello"))
