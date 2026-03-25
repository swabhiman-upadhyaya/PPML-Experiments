def vowels(str):
    count = 0
    for ch in "aieou":
        if (ch.lower() in "aeiou"):
            count += 1
    return count

text = input("Enter a string: ")
print(f"Vowel count: {vowels(text)}")