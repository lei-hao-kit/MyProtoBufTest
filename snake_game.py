
import curses
from random import randint

def draw_menu(stdscr):
    h, w = stdscr.getmaxyx()
    title = "Python Console Snake Game"
    subtitle = "Press Enter to start"
    stdscr.addstr(h//2, w//2 - len(title)//2, title)
    stdscr.addstr(h//2 + 1, w//2 - len(subtitle)//2, subtitle)
    stdscr.refresh()
    stdscr.getch()

def main(stdscr):
    # Initialization
    curses.curs_set(0)
    stdscr.nodelay(1)
    stdscr.timeout(100)

    sh, sw = stdscr.getmaxyx()
    
    # Create a new window for the game border
    win = curses.newwin(sh, sw, 0, 0)
    win.keypad(1)
    win.border(0)

    # Initial snake body (head at the center)
    snake = [[sh//2, sw//2 + 1], [sh//2, sw//2], [sh//2, sw//2 - 1]]
    
    # Initial food
    food = [sh//2, sw//2 + 5]
    win.addch(food[0], food[1], curses.ACS_PI)

    # Initial direction (right)
    key = curses.KEY_RIGHT

    score = 0
    
    while True:
        win.border(0)
        win.addstr(0, 2, f' Score: {score} ')
        
        # Get next key press
        next_key = win.getch()
        key = key if next_key == -1 else next_key

        # Check for collision with walls
        if snake[0][0] in [0, sh-1] or snake[0][1] in [0, sw-1]:
            break

        # Check for collision with self
        if snake[0] in snake[1:]:
            break

        # Calculate new head position
        new_head = [snake[0][0], snake[0][1]]

        if key == curses.KEY_DOWN:
            new_head[0] += 1
        elif key == curses.KEY_UP:
            new_head[0] -= 1
        elif key == curses.KEY_LEFT:
            new_head[1] -= 1
        elif key == curses.KEY_RIGHT:
            new_head[1] += 1

        # Insert new head
        snake.insert(0, new_head)

        # Check if snake ate food
        if snake[0] == food:
            score += 10
            # Generate new food position
            food = None
            while food is None:
                nf = [randint(1, sh-2), randint(1, sw-2)]
                if nf not in snake:
                    food = nf
            win.addch(food[0], food[1], curses.ACS_PI)
        else:
            # Remove tail if no food was eaten
            tail = snake.pop()
            win.addch(tail[0], tail[1], ' ')

        # Draw snake head
        win.addch(snake[0][0], snake[0][1], curses.ACS_CKBOARD)
        
        # Speed up the game
        win.timeout(100 - (len(snake) // 5) % 80)

    # Game Over
    msg = f"Game Over! Final Score: {score}"
    win.addstr(sh//2, sw//2 - len(msg)//2, msg)
    win.nodelay(0)
    win.getch()

if __name__ == '__main__':
    try:
        curses.wrapper(main)
    except curses.error:
        print("Terminal too small or not supported. Try maximizing your terminal.")
    