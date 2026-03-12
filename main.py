import random
import curses
import traceback
import time
from point import Point
from matrix import Matrix
from stack import Stack

def generate_maze(width, height):
    visited = Matrix(width, height, False)
    horizontal_wall = Matrix(width + 1, height, True)
    vertical_wall = Matrix(width, height + 1, True)
    wall = Matrix(2 * width + 1, 2 * height + 1, False)
    current = Point(random.randint(0, width - 1), random.randint(0, height - 1))
    visited[current] = True
    stack = [current]
    while len(stack) > 0:
        current = stack.pop()
        neighbors = []
        if current.x > 0 and not visited[current.left]:
            neighbors.append(current.left)
        if current.x < width - 1 and not visited[current.right]:
            neighbors.append(current.right)
        if current.y > 0 and not visited[current.below]:
            neighbors.append(current.below)
        if current.y < height - 1 and not visited[current.above]:
            neighbors.append(current.above)
        if len(neighbors) <= 0:
            continue
        neighbor = random.choice(neighbors)
        if neighbor.x < current.x:
            horizontal_wall[current] = False
        if neighbor.x > current.x:
            horizontal_wall[current.right] = False
        if neighbor.y < current.y:
            vertical_wall[current] = False
        if neighbor.y > current.y:
            vertical_wall[current.above] = False
        visited[neighbor] = True
        stack.append(current)
        stack.append(neighbor)
    for y in range(wall.height):
        if y % 2 == 0:
            for x in range(wall.width):
                point = Point(x // 2, y // 2)
                if x % 2 == 0:
                    wall[Point(x, y)] = True
                else:
                    wall[Point(x, y)] = True if vertical_wall[point] else False
        else:
            for x in range(wall.width):
                point = Point(x // 2, y // 2)
                if x % 2 == 0:
                    wall[Point(x, y)] = True if horizontal_wall[point] else False
                else:
                    wall[Point(x, y)] = False
    wall[Point(wall.width - 1, wall.height - 1)] = False
    return wall

def cost(target):
    def total(point):
        return point[1] + abs(target.x - point[0].x) + abs(target.y - point[0].y)
    return total

def find_path(walls, start, target):
    opened = Stack()
    closed = Stack()
    opened.append([start, 0, 0])
    while True:
        opened.sort(key = cost(target))
        closed.append(opened.pop(0))
        current, distance, _ = closed[-1]
        if current == target:
            break
        neighbors = [current.left, current.right, current.above, current.below]
        for direction, neighbor in enumerate(neighbors):
            if neighbor.x < 0 or neighbor.x >= walls.width:
                continue
            if neighbor.y < 0 or neighbor.y >= walls.height:
                continue
            if walls[neighbor] or neighbor in closed:
                continue
            if neighbor in opened:
                if distance + 1 > opened[neighbor][1]:
                    continue
                opened[neighbor][1:] = distance + 1, direction + 1
            else:
                opened.append([neighbor, distance + 1, direction + 1])
    path = []
    current = target
    while True:
        direction = closed[current][2] - 1
        path.append([current, direction])
        if current == start:
            break
        neighbors = [current.right, current.left, current.below, current.above]
        current = neighbors[direction]
    return path

try:

    # Initialization
    stdscr = curses.initscr()
    curses.noecho()
    curses.cbreak()
    stdscr.timeout(50)
    stdscr.keypad(True)

    # Start
    width = 10
    height = 10
    player = Point(1, 1)
    path = []
    maze = generate_maze(width, height)

    # Wall Sprites
    wall = [
        "  ", "═ ", " ═", "══", " ║", "═╝", " ╚", "═╩",
        " ║", "═╗", " ╔", "═╦", " ║", "═╣", " ╠", "═╬"]

    # Direction Sprites
    arrow = [" >", " <", " ^", " v"]

    # Draw Title
    title = [
        "█   █   █   █████ █████",
        "██ ██  █ █      █ █    ",
        "█ █ █  █ █   ███  █████",
        "█   █ █▀▀▀█ █     █    ",
        "█   █ █   █ █████ █████"]
    offset = max(2, maze.width - len(title[0]))
    for y in range(len(title)):
        for x in range(len(title[y])):
            stdscr.addstr(2 + y, offset + 2 * x, title[y][x])
            stdscr.addstr(2 + y, offset + 2 * x + 1, title[y][x])
    stdscr.refresh()
    
    # Draw Help   
    offset = len(title) + 3
    stdscr.addstr(
        offset, 0, 
        "  Maze by Hilmi Yafi Al-Faruq 2020" 
        + "\n  Email: hilmiyafia@gmail.com" 
        + "\n  Press arrow keys to move, 'r' to restart, "
        + "'h' to show the solution, 'q' to quit.\n")
    stdscr.refresh()
    
    # Draw Maze
    offset = len(title) + 7
    def draw_maze(animate=False):
        for y in range(maze.height):
            for x in range(maze.width):
                point = Point(x, y)
                if maze[point]:
                    index = 0
                    if x > 0 and maze[point.left]:
                        index += 1
                    if x < maze.width - 1 and maze[point.right]:
                        index += 2
                    if y > 0 and maze[point.below]:
                        index += 4
                    if y < maze.height - 1 and maze[point.above]:
                        index += 8
                    stdscr.addstr(offset + y, 2 * x, wall[index])
                else:
                    stdscr.addstr(offset + y, 2 * x, "  ")
            stdscr.refresh()
            if animate:
                time.sleep(0.1)
    draw_maze(True)
    
    # Main Loop
    key = ""
    lastFrame = time.time()
    while key != ord("q"):
        stdscr.addstr(offset + player.y, 2 * player.x, "  ")
        if key == curses.KEY_LEFT and not maze[player.left]:
            player.x -= 1
        if key == curses.KEY_RIGHT and not maze[player.right]:
            player.x += 1
        if key == curses.KEY_UP and not maze[player.below]:
            player.y -= 1
        if key == curses.KEY_DOWN and not maze[player.above]:
            player.y += 1
        if key == ord("h"):
            path = find_path(maze, Point(2 * width - 1, 2 * height - 1), player)
            draw_maze()
        if key == ord("r"):
            player = Point(1, 1)
            maze = generate_maze(width, height)
            path.clear()
            draw_maze(True)
        if len(path) > 0 and time.time() - lastFrame > 0.025:
            point, direction = path.pop(0)
            stdscr.addstr(offset + point.y, 2 * point.x, arrow[direction])
            lastFrame = time.time()
        stdscr.addstr(offset + player.y, 2 * player.x, " ■")
        key = stdscr.getch()

except:

    # Traceback
    traceback.print_exc()

finally:

    # Cleaning Up
    curses.echo()
    curses.nocbreak()
    stdscr.keypad(False)
    curses.endwin()
