### STRINGS ARE IMMUTABLE
text = "python"
print(text[0])   # reading a character is fine -> 'p'
text = "j" + text[1:]   # build a NEW string: 'j' + 'ython' = 'jython', then point `text` at it
# text[0] = 'j'          # this would fail: TypeError, strings cannot be modified in place
print(text[0])
print(text)