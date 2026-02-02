import pygame

class Grid:
    def __init__(self, rows, cols, cell_size, start, goal, walls):
        self.rows = rows
        self.cols = cols
        self.cell_size = cell_size
        self.start = start
        self.goal = goal
        self.walls = walls

    # Drawing a grid map
    def initial_state(self, screen):
        rec_cell = []
        for row in range(self.rows):
            for col in range(self.cols):
                color = (255, 255, 255)  # White background

                if (row, col) == self.start:
                    color = (255, 0, 0)  # Red (Starting Cell)
                elif (row, col) in self.goal:
                    color = (0, 255, 0)  # Green (Goal Cell)
                elif (row, col) in self.walls:
                    color = (192, 192, 192)  # Grey (Wall Cell)

                rec = pygame.Rect(col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(screen, color, rec)
                rec_cell.append(rec)

        # Drawing grids
        for i in range(self.rows):
            for j in range(self.cols):
                rec = pygame.Rect(j * self.cell_size, i * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(screen, (0, 0, 0), rec, 1)
                rec_cell.append(rec)

        return rec_cell

    def draw_path(self, screen, path, search_nodes, delay=100, nodes_per_iteration=10):
        rec_cell = self.initial_state(screen)
        pygame.display.update(rec_cell)

        searched_nodes = set()
        search_overlay = pygame.Surface((self.cols * self.cell_size, self.rows * self.cell_size), pygame.SRCALPHA)

        while search_nodes:
            current_batch, search_nodes = search_nodes[:nodes_per_iteration], search_nodes[nodes_per_iteration:]
            updated_batch = []

            for node in current_batch:
                if node in searched_nodes:
                    continue
                searched_nodes.add(node)

                row, col = node
                rec = pygame.Rect(col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(search_overlay, (0, 255, 255), rec)  # Cyan (Visited Nodes)
                updated_batch.append(rec)

            # Copies overlay to screen
            screen.blit(search_overlay, (0, 0))
            pygame.display.update(updated_batch)
            pygame.time.delay(delay)

        # Redraw the grid map
        rec_cell = self.initial_state(screen)
        pygame.display.update(rec_cell)

        # Draw the final path
        current_position = self.start
        direction_deltas = {
            'up': (-1, 0),
            'down': (1, 0),
            'left': (0, -1),
            'right': (0, 1)
        }

        for direction in path:
            move_delta = direction_deltas[direction]
            current_position = (current_position[0] + move_delta[0], current_position[1] + move_delta[1])
            rec = pygame.Rect(current_position[1] * self.cell_size, current_position[0] * self.cell_size, self.cell_size, self.cell_size)
            pygame.draw.rect(screen, (255, 255, 0), rec)  # Yellow (Final Path)
            pygame.display.update([rec])
            pygame.time.delay(delay)
