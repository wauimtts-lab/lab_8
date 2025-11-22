import re

x = input()

def foo(x):
    ip = r'^((25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\.){3}(25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)$'
    return bool(re.match(ip, x))

print(foo(x))
