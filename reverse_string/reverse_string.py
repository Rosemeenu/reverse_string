def reverse_string(s):
    return s[::-1]
def reverse_loop(s):
    result =""
    for char in s:
        result = char + result
    return result
print(reverse_string("hello"))
print(reverse_loop("world"))git 