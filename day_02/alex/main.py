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

  around_world = 6
  last_position_value = positions_dict[list(positions_dict.keys())[-1]]

  # "r" -> "r"
  # a -> b
  # 0 -> 0

  content = "r" + read_line(read_file(), 0) ## Robô sempre sai do R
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


def distance(pos_a: int, pos_b: int, last_position_value: int):
  if (pos_a == pos_b): return last_position_value

  if pos_b > pos_a:
    return abs(pos_b - pos_a) % last_position_value

  return (last_position_value - pos_a) + pos_b

if __name__ == "__main__":
  main()
