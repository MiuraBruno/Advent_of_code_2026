# trecho de código que permite parametrizar o nome do arquivo na chamada via terminal 
import sys
var_input = sys.argv[1]

#Trecho de código para ler e formatar arquivo com facilidade
def trata_input(file):
    with open(file, mode='r') as f:
        content = f.read()
    return list(content.split('\n'))
