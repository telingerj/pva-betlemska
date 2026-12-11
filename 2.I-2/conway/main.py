import time

class Tile:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.alive = False
        self.alive_next = None


    def get_neighbours(self, map):
        count = 0
        for x in range(self.x - 1, self.x + 2):
            for y in range(self.y - 1, self.y + 2):
                if x == self.x and y == self.y:
                    continue
                if x < 0 or x >= len(map) or y < 0 or y >= len(map[0]):
                    continue
                if map[x][y].alive:
                    count += 1
        return count

    def save_new_state(self, map):
        neighbours = self.get_neighbours(map)
        if self.alive and neighbours < 2:
            self.alive_next = False
        if self.alive and neighbours in [2, 3]:
            self.alive_next = True
        if self.alive and neighbours > 3:
            self.alive_next = False
        if not self.alive and neighbours == 3:
            self.alive_next = True


    def load_new_state(self):
        self.alive = self.alive_next

class Game:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.generate_map()


    def generate_map(self):
        self.map = []
        for i in range(self.width):
            row = []
            for j in range(self.height):
                row.append(Tile(i, j))
            self.map.append(row)


    def draw(self):
        for i in range(self.height):
            for j in range(self.width):
                if self.map[j][i].alive:
                    print("*", end="")
                else:
                    print(".", end="")
            print()
        print()

    def compute_next_state(self):
        for i in range(self.height):
            for j in range(self.width):
                self.map[i][j].save_new_state(self.map)

        for i in range(self.height):
            for j in range(self.width):
                self.map[i][j].load_new_state()



    def switch_tile(self, x, y):
        if x > self.width or x < 0 or y > self.height or y < 0:
            return
        self.map[x][y].alive = not self.map[x][y].alive


    def load_state(self, file_name):
        with open(file_name, "r") as f:
            for line in f.read().split("\n"):
                if line == "":
                    continue
                coordinates = line.split(",")
                x = int(coordinates[0])
                y = int(coordinates[1])
                self.switch_tile(x, y)

g = Game(20, 20)
g.load_state("initial_state")

while True:
    g.compute_next_state()
    g.draw()
    time.sleep(0.5)
