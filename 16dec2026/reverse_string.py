def reverse_string(s):
    if len(s)<=1:
        return s
    return reverse_string(s[1:]) + [s[0]]
s=["h","e","l","l","o"]
op=reverse_string(s)