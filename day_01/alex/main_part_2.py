from functools import reduce

from tools.read_file import read_file, read_line

def main():
  content = read_file()
  start_idx = 0
  numbers_dict = {}

  while start_idx < len(content):
    line_content = read_line(content, start_idx)
    start_idx += len(line_content) + 1

    number = int(line_content)
    if number in numbers_dict:
      numbers_dict[number] = numbers_dict[number] + 1
    else:
      numbers_dict[number] = 0

  keys_list = list(numbers_dict.keys())
  keys_list = merge_sort(keys_list, numbers_dict)

  print(reduce(lambda x, y: x * y, keys_list[-3:]))

def merge_sort(c: list, values_dict: dict):
  if (len(c) == 1): return c
  part_one = merge_sort(c[:len(c) // 2], values_dict)
  part_two = merge_sort(c[(len(c) // 2):], values_dict)

  return _merge(part_one, part_two, values_dict)

def _merge(a: list, b: list, values_dict: dict):
  final = []

  while (len(a) > 0 and len(b) > 0):
    if(values_dict[a[0]] < values_dict[b[0]]):
      final.append(b[0])
      b.pop(0)
    else:
      final.append(a[0])
      a.pop(0)

  while (len(a) > 0):
    final.append(a[0])
    a.pop(0)

  while (len(b) > 0):
    final.append(b[0])
    b.pop(0)

  return final

if __name__ == "__main__":
  main()
