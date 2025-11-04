abecedario = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
alma = []
for i in range(0,len(abecedario)):
    a = (i + 1) % 3
    if a != 0:
        alma.append(abecedario[i])
print(alma)