import time
import argparse

from GridState import GridState

import grpc
import grid_state_pb2
import grid_state_pb2_grpc


def run_client():
    print(f"Requesting info...")
    with grpc.insecure_channel("localhost:50052") as channel:
        stub = grid_state_pb2_grpc.GridInfoStub(channel)
        response = stub.Info(grid_state_pb2.InfoRequest(client_name="Python client"))
        print(f"Info: From server:")
        print(response.info_message)


def init_game(game: str):
    print(f"Init game...")
    with grpc.insecure_channel("localhost:50052") as channel:
        stub = grid_state_pb2_grpc.GridInfoStub(channel)
        request = grid_state_pb2.InitRequest(client_name="Python", game_name=game)
        response = stub.InitGame(request)
        print(f"InitGame: From server:")
        gs = response.game_state
        game = GridState(grid=gs)
        game.print_grid()


def parse_move(move: str) -> (int, int):
    coords = move.split(",")
    print(coords[0], coords[1])
    return int(coords[0]), int(coords[1])


def move(coord: str, game: str):
    print(f"Move...{coord} @ {game}")

    x_c, y_c = parse_move(coord)

    with grpc.insecure_channel("localhost:50052") as channel:
        stub = grid_state_pb2_grpc.GridInfoStub(channel)
        the_move = grid_state_pb2.Move(x_coord=x_c, y_coord=y_c, in_game=game)
        resp = stub.MakeMove(the_move)
        responded_state = resp.game_state
        game = GridState(grid=responded_state)
        game.print_grid()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--init", type=str, help="Creates a game with a name.")
    parser.add_argument("--move", type=str, help="Makes a move.")
    parser.add_argument("--game", type=str, help="Name of game.")

    args = parser.parse_args()
    if args.init is not None:
        name_of_game = args.init
        init_game(args.init)
    elif args.move is not None:
        if args.game is None:
            print("Missing game name")
            exit(-1)
        else:
            move(args.move, args.game)
