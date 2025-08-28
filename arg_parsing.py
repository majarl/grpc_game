import argparse


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--init", type=str, help="Creates a game with a name")
    parser.add_argument("--move", type=str, help="Makes a move")

    args = parser.parse_args()
    print(args)
