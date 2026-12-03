import sys

var_input = sys.argv[1]
with open(var_input, mode='r') as f:
    content = f.read()
    
content = list(map(lambda x: eval(x), content.split('\n')))

x = {}
for i in content:
    if i in x:
        x[i] = x[i] + 1
    else:
        x[i] = 1
result = sorted(tuple(x.items()),key = lambda x: x[1])[-3:]
final = result[0][0] * result[1][0] * result[2][0]
print(final)