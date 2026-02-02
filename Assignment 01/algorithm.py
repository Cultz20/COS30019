from collections import deque
import math
import heapq

class Search:
    def __init__(self, grid):
        self.grid = grid
        self.visited = set()
        self.movement = []
        self.path = []

    def get_visited_nodes(self):
        return self.visited
    
    def get_search_movement(self):
        return self.movement
    
    # Checks valid grid to move
    def is_valid_move(self, position):
        row, col = position

        # Out of bounds position check
        if row < 0 or row >= self.grid.rows or col < 0 or col >= self.grid.cols:
            return False

        # Wall position check
        if (row, col) in self.grid.walls:
            return False
        return True
 
    # Checks for neighbour
    def get_neighbors(self, position):
        row, col = position
        return [
            neighbor for neighbor in [
                # Up, Left, Down, Right in order
                (row - 1, col),
                (row, col - 1),
                (row + 1, col),
                (row, col + 1)
            ] if self.is_valid_move(neighbor)
        ]

    # Manhattan Heuristic
    def heuristic(self, position, goal):
        x = abs(position[0] - goal[0])
        y = abs(position[1] - goal[1])
        return x + y


    # DFS(recursive)
    # Sample: https://www.datacamp.com/tutorial/depth-first-search-in-python
    def dfs (self, position, visited=None, path=None, depth_limit=None):
        if visited is None:
            visited = set()
        if path is None:
            path = []

        # Depth limit for IDDFS (reusable)
        if depth_limit is not None and depth_limit == 0:
            return False  

        self.visited.add(position)
        self.movement.append(position)

        if position in self.grid.goal:
            self.path = path
            return True
    
        for neighbor in self.get_neighbors(position):
            if neighbor not in self.visited:
                direction = (neighbor[0] - position[0], neighbor[1] - position[1])
                direction_map = {
                    (-1, 0): 'up',
                    (0, -1): 'left',
                    (1, 0): 'down',
                    (0, 1): 'right'
                }
                move_direction = direction_map[direction]

                # Recurse into neighbor
                if self.dfs(neighbor, visited, path + [move_direction], depth_limit - 1 if depth_limit is not None else None):
                    return True

        # Backtrack
        self.visited.remove(position)
        return False
    
    # BFS
    # Sample: https://www.datacamp.com/tutorial/breadth-first-search-in-python

    def bfs (self, start):
        visited = []
        queue = deque([(start, [])])

        while queue:
            position, path = queue.popleft()

            if position not in visited:
                visited.append(position)
                self.movement.append(position)

                if position in self.grid.goal: 
                    self.path = path
                    return True

                for neighbor in self.get_neighbors(position):
                    if neighbor not in visited:
                        direction = (neighbor[0] - position[0], neighbor[1] - position[1])
                        direction_map = {
                            (-1, 0): 'up',
                            (0, -1): 'left',
                            (1, 0): 'down',
                            (0, 1): 'right'
                        }
                        move = direction_map[direction]
                        queue.append( (neighbor, path + [move]) )  # Add step to queue

        return False
    

    # Greedy BFS
    # Sample: https://www.analyticsvidhya.com/blog/2024/06/understanding-the-greedy-best-first-search-gbfs-algorithm-in-python/
    def gbfs (self, start):
        goal = self.grid.goal[0]
        visited = set()
        heap = []
        
        heapq.heappush(heap, (self.heuristic(start, goal), start, []))
        
        while heap:
            h, position, path = heapq.heappop(heap)

            if position in visited:
                continue
            visited.add(position)
            self.movement.append(position)

            if position == goal:
                self.path = path
                return True

            for neighbor in self.get_neighbors(position):
                if neighbor not in visited:
                    direction = (neighbor[0] - position[0], neighbor[1] - position[1])
                    direction_map = {
                        (-1, 0): 'up',
                        (1, 0): 'down',
                        (0, -1): 'left',
                        (0, 1): 'right'
                    }
                    move = direction_map[direction]
                    heapq.heappush(heap, (self.heuristic(neighbor, goal), neighbor, path + [move]))

        return False
    
    # A-star
    # Sample: https://www.alps.academy/a-star-algorithm-python/
    def a_star (self, start):
        goal = self.grid.goal[0]

        open_set = []
        heapq.heappush(open_set, (self.heuristic(start, goal), 0, start, []))  
        # priority = cost + heuristic, cost_so_far, position, path_so_far

        visited = set()

        while open_set:
            _, cost, position, path = heapq.heappop(open_set)

            if position in visited:
                continue

            visited.add(position)
            self.movement.append(position)

            if position == goal:
                self.path = path
                return True

            for neighbor in self.get_neighbors(position):
                if neighbor not in visited:
                    direction = (neighbor[0] - position[0], neighbor[1] - position[1])
                    direction_map = {
                        (-1, 0): 'up',
                        (1, 0): 'down',
                        (0, -1): 'left',
                        (0, 1): 'right'
                    }
                    move = direction_map[direction]
                    new_cost = cost + 1
                    priority = new_cost + self.heuristic(neighbor, goal)
                    heapq.heappush(open_set, (priority, new_cost, neighbor, path + [move]))

        return False
    
    # IDDFS (Iterative Deepening Depth-First Search)
    # Sample: https://www.geeksforgeeks.org/artificial-intelligence/iterative-deepening-search-ids-in-ai/

    def iddfs(self, start):
        depth = 0
        while True:
            visited = set()
            if self.dfs(start, visited, [], depth_limit=depth):
                return True
            depth += 1

    # IDA* (Iterative Deepening A*)
    # Sample: https://algorithmsinsight.wordpress.com/graph-theory-2/ida-star-algorithm-in-general/

    def ida_star(self, start):
        goal = self.grid.goal[0]
        threshold = self.heuristic(start, goal)

        FOUND = object()

        def search(node, g, threshold, visited):
            f = g + self.heuristic(node, goal)

            if f > threshold:
                return f

            if node == goal:
                return FOUND

            min_f = float('inf')
            visited.add(node)
            self.movement.append(node)

            for neighbor in self.get_neighbors(node):
                if neighbor not in visited:
                    temp = search(neighbor, g + 1, threshold, visited)

                    if temp == FOUND:
                        direction = (neighbor[0] - node[0], neighbor[1] - node[1])
                        direction_map = {
                            (-1, 0): 'up',
                            (0, -1): 'left',
                            (1, 0): 'down',
                            (0, 1): 'right'
                        }
                        move = direction_map[direction]
                        self.path.insert(0, move)
                        return FOUND

                    if temp < min_f:
                        min_f = temp

            visited.remove(node)
            return min_f

        while True:
            visited = set()
            result = search(start, 0, threshold, visited)

            if result == FOUND:
                return True
            if result == float('inf'):
                return False

            threshold = result
