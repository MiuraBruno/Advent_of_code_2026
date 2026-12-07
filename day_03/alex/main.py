from tools.read_file import read_file, read_line

def main():
  content = read_file()

  line_width = 1
  while (content[line_width]) != '\n': line_width += 1

  print(f"Line Width: {line_width}")

  trees_qtty = 0
  idx = 0
  while idx < len(content):
    lines_hashs = []
    while (content[idx]) != '\n':
      while (content[idx] == '.'): idx += 1 # Encontrando primeiro #
      if content[idx] != '#': continue # Check caso seja final da linha

      lines_hashs.append(idx)
      idx += 1

      while (content[idx]) != '\n':
        while (content[idx] == '.'): idx += 1
        if content[idx] != '#': continue # Check caso seja final da linha

        for hash_idx in lines_hashs:
          teoric_pos_y_0 = get_pos_y(hash_idx, idx - hash_idx, line_width)
          teoric_pos_y_1 = get_pos_y(idx, idx - hash_idx, line_width)

          if teoric_pos_y_0 < len(content) and teoric_pos_y_1 < len(content) and content[teoric_pos_y_0] == '#' and content[teoric_pos_y_1] == '#':
            trees_qtty += 1
            print(f"With the top: {hash_idx}, {idx}")
            print(f"- x0 == {hash_idx} == {content[hash_idx]}")
            print(f"- x1 == {idx} == {content[idx]}")
            print("We found this bottom:")
            print(f"- y0 == {teoric_pos_y_0} == {content[teoric_pos_y_0]}")
            print(f"- y1 == {teoric_pos_y_1} == {content[teoric_pos_y_0]}")

        lines_hashs.append(idx)
        idx += 1

    idx += 1

  print(f"Final sum: {trees_qtty}")

def get_pos_y(x: int, distance: int, line_width: int):
  # currently_line = (x // line_width) + 1
  teoric_y_pos = x + (line_width * distance)
  teoric_y_pos += (teoric_y_pos // line_width) - (x // line_width) # Ajuste necessário por conta do \n

  return teoric_y_pos

if __name__ == "__main__":
  main()
  # content = read_file()
  # for i in range(len(content)):
  #   print(f"I: {i} == {content[i]}")
