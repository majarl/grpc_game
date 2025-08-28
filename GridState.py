from termcolor import colored


def render_val(val) -> str:
    if val == 0:
        return colored("·", "green", 'on_black')
    elif val == 1:
        return colored("X", "light_yellow")
    elif val == 2:
        return colored("O", "light_red")


class GridState:

    def __init__(self, grid: list[int] = None):
        if grid is None:
            self.x_size = 16
            self.y_size = 16
            self.grid = [0 for _ in range(self.x_size * self.y_size)]
        else:
            if len(grid) != 16 * 16:
                self.x_size = 0
                self.y_size = 0
                self.grid = []
            else:
                self.x_size = 16
                self.y_size = 16
                self.grid = grid

    def print_grid(self):
        for y in range(self.y_size):
            for x in range(self.x_size):
                val = self.val_at(x, y)
                print(f" {render_val(val)}", end=" ")
            print()

    def inside(self, x: int, y: int) -> bool:
        return x in range(self.x_size) and y in range(self.y_size)

    def coord_to_index(self, x: int, y: int) -> int:
        return x + y * self.x_size

    def set_at(self, val: int, x: int, y: int):
        if not self.inside(x, y):
            print(f"Warning: Outside range: {x,y}")
            return
        if val not in range(10):
            print(f"Warning: Outside accepted values: {val}")
            return
        self.grid[self.coord_to_index(x, y)] = val

    def val_at(self, x: int, y: int) -> int:
        if not self.inside(x, y):
            return -1
        return self.grid[self.coord_to_index(x, y)]


if __name__ == "__main__":
    grid_state = GridState()
    grid_state.print_grid()
    grid_state.set_at(3, 1, 1)
    grid_state.set_at(9, 5, 15)
    grid_state.set_at(1,15,15)
    grid_state.print_grid()