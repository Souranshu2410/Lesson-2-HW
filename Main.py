def removeSpaces(s):
    result = ""
    li = ["    ", " "]
    for i in range(len(s)):
        if s[i] in li:
            result = result + ""
        else:
            result = result + s[i]
    return result

inp = input("Enter string with or without spaces: ")
print(removeSpaces(inp))