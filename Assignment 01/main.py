import pygame
import time
from grid import Grid
from algorithm import Search

textFile = 'RobotNav-test.txt' 

def parse_coordinates(text):
    text = text.strip('[]()\n ')
    return tuple(map(int, text.split(',')))

# Read map from text file
def read_grid_setup(filename):
    def parse_coordinates(text):
        return tuple(map(int, text.strip('[]() \n').split(',')))

    with open(filename, 'r') as f:
        lines = f.readlines()

    dimensions = parse_coordinates(lines[0])
    starting_location = parse_coordinates(lines[1])[::-1]  # (x,y) → (row,col)
    goal_states = [parse_coordinates(goal.strip())[::-1] for goal in lines[2].split('|')]

    walls = []
    for line in lines[3:]:
        coords = parse_coordinates(line)
        if len(coords) == 2:
            # Single wall tile (x, y)
            x, y = coords
            walls.append((y, x))  # (row, col)
        elif len(coords) == 4:
            x, y, w, h = coords
            for dx in range(w):
                for dy in range(h):
                    walls.append((y + dy, x + dx))  # (row, col)

    return dimensions, starting_location, goal_states, walls

# Choose algorithm
def wait_for_algorithm_choice(screen, font):
        screen.fill((255, 255, 255))
        instructions = [
            "Choose search algorithm:",
            "1 - DFS",
            "2 - BFS",
            "3 - GBFS",
            "4 - A*",
            "5 - IDDFS",
            "6 - IDA*",
            "Press a number key..."
        ]
        for i, line in enumerate(instructions):
            text = font.render(line, True, (0, 0, 0))
            screen.blit(text, (50, 50 + i * 20))
        pygame.display.flip()

        key_to_algo = {
            pygame.K_1: "dfs",
            pygame.K_2: "bfs",
            pygame.K_3: "gbfs",
            pygame.K_4: "a_star",
            pygame.K_5: "iddfs",
            pygame.K_6: "ida_star"
        }

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.KEYDOWN:
                    algo = key_to_algo.get(event.key)
                    if algo:
                        return algo
                    
def main():
    pygame.init()

    (rows, cols), start, goals, walls = read_grid_setup(textFile)
    cell_size = 80
    screen = pygame.display.set_mode((cols * cell_size, rows * cell_size))
    pygame.display.set_caption("Search Visualizer")

    font = pygame.font.Font("Consolas.ttf", 25)
    algorithm = wait_for_algorithm_choice(screen, font)

    grid = Grid(rows, cols, cell_size, start, goals, walls)
    search = Search(grid)

    # Time that algorithm ran
    start_time = time.time()
    found = getattr(search, algorithm)(start)
    end_time = time.time()
    elapsed_time = end_time - start_time

    # Results
    if found:
        print("Path:", search.path)
        print("Path length:", len(search.path))
        print("Visited nodes:", len(search.movement))
        print(f"Time taken: {elapsed_time:.4f} seconds")
    else:
        print("No path found.")

    # Draw result
    grid.draw_path(screen, search.path, search.movement, delay=150)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.quit()

if __name__ == "__main__":
    main()
