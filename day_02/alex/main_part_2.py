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

  for k in content:
    if k in keys_count:
      keys_count[k] += 1
    else:
      keys_count[k] = 0

  arranged_content = ""

  for k in content:
    if k not in keys_count: continue ## ponto que pode melhorar
    if len(list(keys_count.keys())) == 0: break
    next_key = get_most_distance_in_dict(k, positions_dict, keys_count)
    arranged_content += next_key * keys_count[next_key]
    keys_count.pop(next_key)

  print(arranged_content)


  sum = 0
  for idx in range(len(content) - 1):
    a = content[idx]
    b = content[idx + 1]
    sum += distance(positions_dict[a], positions_dict[b], last_position_value)
    print(f"{a} -> {b} = {distance(positions_dict[a], positions_dict[b], last_position_value)}")

  print(f"Final Sum -> {sum}")

  # print(distance(positions_dict["r"], positions_dict["y"], last_position_value))
  # print(distance(positions_dict["y"], positions_dict["r"], last_position_value))
  # print(distance(positions_dict["v"], positions_dict["r"], last_position_value)) # 6 -> 1 = 1
  # print(distance(positions_dict["b"], positions_dict["r"], last_position_value)) # 5 -> 1 = 2
  # print(distance(positions_dict["g"], positions_dict["r"], last_position_value)) # 4 -> 1 = 3
  # print(distance(positions_dict["y"], positions_dict["r"], last_position_value)) # 3 -> 1 = 4
  # print(distance(positions_dict["o"], positions_dict["r"], last_position_value)) # 2 -> 1 = 5
  # print(distance(positions_dict["b"], positions_dict["v"], last_position_value))
  # print(distance(positions_dict["o"], positions_dict["r"], last_position_value))

def get_most_distance_in_dict(currently: str, positions: dict, keys_count: dict):
  positions_list = list(positions.keys())
  currently_position = positions[currently] - 1
  for i in range(len(positions_list)):
    if positions_list[currently_position - i] in keys_count: ## ponto que pode melhorar
      return positions_list[currently_position - i]


def distance(pos_a: int, pos_b: int, last_position_value: int):
  if (pos_a == pos_b): return last_position_value

  if pos_b > pos_a:
    return abs(pos_b - pos_a) % last_position_value

  return (last_position_value - pos_a) + pos_b

if __name__ == "__main__":
  main()
