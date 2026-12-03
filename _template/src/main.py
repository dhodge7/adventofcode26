import argparse


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Advent of Code ({{FOLDER_NAME}})"
    )
    parser.add_argument(
        "--input",
        type=str,
        help="Path to the input file to process.",
    )

    args = parser.parse_args()

    if args.input:
        with open(args.input, "r", encoding="utf-8") as file:
            data = file.read().strip()
        print(data)


if __name__ == "__main__":
    main()
