from concurrent import futures
import logging
import time
import random

from GridState import GridState

import grpc
import grid_state_pb2
import grid_state_pb2_grpc


class GridInfo(grid_state_pb2_grpc.GridInfoServicer):

    games = {}

    def Info(self, request, context):
        now = time.thread_time()
        client_id = request.client_name
        print(f"Now is {now}. Getting request from {client_id}")
        return grid_state_pb2.InfoReply(info_message=f"[{now}] > Hello from grid_server to {client_id}.")

    def InitGame(self, request, context):
        client_name = request.client_name
        game_name = request.game_name
        print(f"Creating game '{game_name}'")
        new_game = GridState()
        self.games[game_name] = new_game
        return grid_state_pb2.InitReply(
            game_name=game_name,
            game_state=new_game.grid)

    def ai_move(self, game):
        x_rand = random.randrange(game.x_size)
        y_rand = random.randrange(game.y_size)
        print(f"AI: {x_rand}, {y_rand}")
        game.set_at(2, x_rand, y_rand)
        return game

    def MakeMove(self, request, context):
        game = self.games[request.in_game]
        game.set_at(1, request.x_coord, request.y_coord)
        game.print_grid()
        self.ai_move(game)

        self.games[request.in_game] = game

        print(self.games)

        reply = grid_state_pb2.MoveReply(move=request, in_game="Test", game_state=game.grid)
        return reply


def start_server():
    port = "50052"
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=8))
    grid_state_pb2_grpc.add_GridInfoServicer_to_server(GridInfo(), server)
    server.add_insecure_port("[::]:" + port)
    server.start()
    print(f"Grid server has started and using port = {port}")
    server.wait_for_termination()


if __name__ == "__main__":
    logging.basicConfig()
    start_server()
