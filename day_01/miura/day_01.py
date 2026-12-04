# template inicial 
import sys

var_input = sys.argv[1]

with open(var_input, mode='r') as f:
    content = f.read()
    
content = list(map(lambda x: eval(x), content.split('\n')))

# tratando e identificando ocorrencias de cada id
x = {}
for i in content:
    if i in x:
        x[i] = x[i] + 1
    else:
        x[i] = 1
result = sorted(tuple(x.items()),key = lambda x: x[1])

part1 = result[-3:]
part2 = result[:3]

print(part1[0][0] * part1[1][0] * part1[2][0])
print(part2[0][0] * part2[1][0] * part2[2][0])