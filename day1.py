def string_reversal(s):
    return s[::-1], "".join(reversed(s))


print(string_reversal("Hello!"))

def is_palindrome(s):
    return s == s[::-1]

print(is_palindrome("racecar"))

def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)
print(factorial(5))

def fibonacci(n):
    if n<=0:
        return 0
    elif n==1:
        return 1
    else:
        return fibonacci(n-1)+fibonacci(n-2)

print(fibonacci(10))