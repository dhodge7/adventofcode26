import numpy as np
import argparse

sequence = ["r","o","y","g","b","v"]
sequence_index = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}

def calculate_distance(input_string):
    current_pos = "r"
    total_distance = 0
    for char in input_string:
        total_distance += calculate_step(current_pos, char)
        current_pos = char
    return total_distance


def calculate_step(start, end):
    start_index = sequence_index[start]
    end_index = sequence_index[end]
    if end_index <= start_index:
        end_index+= 6
    return end_index - start_index

def optimize_program(input_string):
    optimized_program = ""
    values, counts = np.unique([*input_string], return_counts=True)
    input_counts = dict(zip(values, counts))
    optimized_program+= "r" * input_counts.get("r", 0)
    optimized_program+= "v" * input_counts.get("v", 0)
    optimized_program+= "b" * input_counts.get("b", 0)
    optimized_program+= "g" * input_counts.get("g", 0)
    optimized_program+= "y" * input_counts.get("y", 0)
    optimized_program+= "o" * input_counts.get("o", 0)

    return optimized_program

def main():
    parser = argparse.ArgumentParser(
        description="Advent of Code Day 2: Calculate the total distance traveled by the robot based on the input program."
    )
    parser.add_argument(
        "--input", type=str, help="Path to the input file to process."
    )

    args = parser.parse_args()

    with open(args.input, "r") as file:
        input_string = file.read().strip()
    result = calculate_distance(input_string)
    print(f"Total distance traveled: {result}")
    optimized_program = optimize_program(input_string)
    print(f"Optimal rearrangement of the program: {optimized_program}")
    result = calculate_distance(optimized_program)
    print(f"Total optimized distance: {result}")


if __name__ == "__main__":
    main()