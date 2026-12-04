from tools.read_file import read_file, read_line

def main():
  positions_dict = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6
  }

  keys_count = {}

  last_position_value = positions_dict[list(positions_dict.keys())[-1]]

  content = "r" + read_line(read_file(), 0) ## Robô sempre sai do R
  print(f"Entry -> {content}")

  for k in content:
    if k in keys_count:
      keys_count[k] += 1
    else:
      keys_count[k] = 1

  print(keys_count)

  arranged_content = ""

  entry = content[0]
  if entry in keys_count:
    arranged_content += entry * keys_count[entry]
    keys_count.pop(entry)

  while len(keys_count.keys()) > 0:
    next_key = get_most_distance_in_dict(entry, positions_dict, keys_count)
    arranged_content += next_key * keys_count[next_key]
    keys_count.pop(next_key)
    entry = next_key

  for k in content:
    if k not in keys_count: continue ## ponto que pode melhorar
    if len(list(keys_count.keys())) == 0: break

  print(arranged_content)

  sum = 0
  for idx in range(len(arranged_content) - 1):
    a = arranged_content[idx]
    b = arranged_content[idx + 1]
    sum += distance(positions_dict[a], positions_dict[b], last_position_value)
    # print(f"{a} -> {b} = {distance(positions_dict[a], positions_dict[b], last_position_value)}")

  print(f"Final Sum -> {sum}")

def get_most_distance_in_dict(currently: str, positions: dict, keys_count: dict):
  print(f"--- Proximo do {currently}")
  positions_list = list(positions.keys())
  currently_position = positions[currently] - 1
  for i in range(1, len(positions_list)):
    print(f"{positions_list[currently_position - i]} in keys_count == {positions_list[currently_position - i] in keys_count}")
    if positions_list[currently_position - i] in keys_count: ## ponto que pode melhorar
      return positions_list[currently_position - i]

  return ""


def distance(pos_a: int, pos_b: int, last_position_value: int):
  if (pos_a == pos_b): return last_position_value

  if pos_b > pos_a:
    return abs(pos_b - pos_a) % last_position_value

  return (last_position_value - pos_a) + pos_b

if __name__ == "__main__":
  main()
