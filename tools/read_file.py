import sys

def read_file() -> str:
  var_input = sys.argv[1]
  return open(var_input, mode='r').read()

def read_and_transform() -> list[str]:
  var_input = sys.argv[1]
  with open(var_input, mode='r') as f:
    content = f.read()
  return list(content.split('\n'))

def read_line(content: str, start_idx: int) -> str:
  i = 0;
  while start_idx + i < len(content) and content[start_idx + i] != '\n': i += 1
  return content[start_idx:start_idx+i]
