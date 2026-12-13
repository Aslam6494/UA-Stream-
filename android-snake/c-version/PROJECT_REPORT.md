# Snake Game Using Queue Data Structure

**Data Structures Mini Project — pure C (C99)**
Prepared for: Aslam Hossain (Professor)

---

## 1. Problem Statement

Design and implement a console-based Snake game in the C programming
language that demonstrates a real, practical use of the **Queue** data
structure. The snake's body must be stored and managed using queue
operations (enqueue/dequeue), the game board must be represented with
arrays, food must appear at random positions, and the program must
include a score counter, collision detection, and a menu-driven
interface. The code must be modular and well commented.

## 2. Objectives

1. Use a Queue to store snake body positions.
2. Use Arrays for the game board.
3. Console-based game (no graphics library).
4. Food appears randomly.
5. Score counter.
6. Collision detection (walls and self).
7. Well-commented code.
8. Modular functions.
9. Menu-driven program.
10. Explain which data structures are used and why.

## 3. Data Structures Used and Why

### 3.1 Queue (circular queue, array-based) — the snake body

The snake moves exactly the way a queue works:

- Every step, the snake's **new head position is enqueued** at the rear.
- The **old tail position is dequeued** from the front, so the length
  stays the same while moving.
- When food is eaten, the dequeue is **skipped**, so the snake grows
  by one — this is the growth mechanism, with no extra code.

A *circular* queue is used so the array indices wrap around with the
modulo operator and memory is never wasted. Enqueue and dequeue are
both **O(1)** operations, which keeps every game step fast and simple.
A linked list could also work, but the array-based circular queue is
simpler, has no dynamic-memory bugs, and its capacity is exactly the
board size (18 × 36 = 648 cells), which is the maximum possible
snake length.

### 3.2 Two-dimensional Array — the game board

`char board[18][36]` represents every cell of the playing area.
It is rebuilt each frame from the queue and the food position, then
printed. Array indexing gives **O(1)** access to any cell, which
makes drawing the screen and checking what is at a position trivial.

### 3.3 Structure — one queue element

```c
typedef struct {
    int row;
    int col;
} Position;
```

Each element stored in the queue is a `Position`, so a body segment's
row and column always travel together as one unit.

### 3.4 Summary table

| Data structure | Used for | Why |
|---|---|---|
| Circular Queue | Snake body positions | Movement = enqueue head + dequeue tail; growth = skip dequeue; O(1) operations |
| 2D Array | Game board | O(1) cell access for drawing and collision checks |
| Struct | Position {row, col} | Keeps one body segment's coordinates together |

## 4. Algorithm

### 4.1 Main program (menu-driven)

```
Step 1: Seed the random number generator with the current time.
Step 2: Display the menu:
          1. Start Game
          2. How to Play
          3. About Data Structures
          4. Exit
Step 3: Read the user's choice and call the matching function.
Step 4: Repeat until the user chooses Exit.
```

### 4.2 Game initialisation

```
Step 1: Initialise an empty queue.
Step 2: Enqueue 4 starting body positions (tail first, head last)
        at the centre of the board.
Step 3: Set direction = right, score = 0.
Step 4: Place food at a random cell that is not on the snake.
```

### 4.3 One game step (repeated in the game loop)

```
Step 1: Draw the board from the queue and food position.
Step 2: Wait briefly for a key press (W/A/S/D or Arrow Keys);
        update direction, ignoring a direct 180-degree reverse.
Step 3: Compute the next head position = head + direction.
Step 4: Collision detection:
          - Next head outside the board  -> game over (wall).
          - Next head on the snake body  -> game over (self).
Step 5: Enqueue the next head position.
Step 6: If the next head is on the food:
          - score = score + 10
          - place new food randomly
          - do NOT dequeue the tail (snake grows by one)
        Else:
          - dequeue the tail (length stays the same)
Step 7: Increase speed slightly as the score grows.
Step 8: Repeat until game over or the player presses Q.
```

### 4.4 Queue operations

```
Enqueue(p):  if full, fail; items[rear] = p;
             rear = (rear + 1) % CAPACITY; size++
Dequeue():   p = items[front];
             front = (front + 1) % CAPACITY; size--; return p
Head:        items[(rear - 1 + CAPACITY) % CAPACITY]
```

## 5. Complete C Source Code

See the attached file **`snake_queue.c`** (single file, pure C99,
well commented, modular functions: queue operations, board
functions, game functions, input handling, menu).

Build and run:

```bash
gcc -std=c99 -Wall -Wextra -O2 -o snake_queue snake_queue.c
./snake_queue            # Windows: snake_queue.exe
```

Controls: **W/A/S/D** or **Arrow Keys** to move, **P** pause, **Q** quit.

## 6. Output Screens

### 6.1 Main menu

```
============================================
   SNAKE GAME USING QUEUE DATA STRUCTURE
============================================
   1. Start Game
   2. How to Play
   3. About Data Structures
   4. Exit
--------------------------------------------
   Enter your choice (1-4):
```

### 6.2 How to Play screen

```
---------------- How to Play ----------------
 1. Move the snake with W/A/S/D or Arrow Keys.
 2. Eat the food (*) to grow and score 10 points.
 3. Do not hit the walls (#) or your own body (o).
 4. Press P to pause and Q to quit the game.
 5. The snake moves faster as your score grows.
---------------------------------------------
```

### 6.3 Game screen (actual captured output)

```
  SNAKE GAME USING QUEUE        Score: 0   Length: 4
  ######################################
  #                                    #
  #                                    #
  #                                    #
  #                                    #
  #                                    #
  #                                    #
  #                                *   #
  #                                    #
  #               oooO                 #
  #                                    #
  #                                    #
  #                                    #
  #                                    #
  #                                    #
  #                                    #
  #                                    #
  ######################################
  W/A/S/D or Arrow Keys: move    P: pause    Q: quit
```

`O` = snake head, `o` = snake body, `*` = food, `#` = wall.

### 6.4 Game over screen

```
  GAME OVER!  Final score: 120   Snake length: 16
```

## 7. Advantages

1. **Real data-structure application:** the queue is not decorative —
   snake movement and growth are literally enqueue/dequeue.
2. **Efficient:** enqueue, dequeue and board access are all O(1);
   memory use is fixed and known in advance.
3. **No dynamic memory:** the array-based circular queue cannot leak
   memory or crash from bad pointers.
4. **Portable:** pure standard C99 for the game logic; only the
   keyboard/sleep layer has small Windows (`conio.h`) and
   Linux/macOS (`termios`) branches.
5. **Modular and readable:** queue, board, game, input and menu code
   are separate functions, easy to explain in a viva.
6. **Complete game features:** random food, score, speed increase,
   pause, wall and self collision detection, menu system.

## 8. Future Scope

1. **High-score file:** save the best score to a text file and show
   it in the menu.
2. **Levels and obstacles:** add inner walls that appear as the
   score increases.
3. **Special food:** bonus food that appears for a few seconds and
   gives extra points.
4. **Wrap-around mode:** optional mode where hitting a wall makes
   the snake appear on the opposite side.
5. **Colour output:** ANSI colours on Linux/macOS and console colour
   APIs on Windows.
6. **Graphical version:** rebuild the same queue logic with a
   graphics library such as raylib or SDL, or port it to Android.
7. **Two-player mode:** a second snake with its own queue and keys.
8. **Sound effects:** beep on eating food and on game over.

## 9. Conclusion

This project shows that the Queue data structure is a natural fit
for a Snake game: the head is always added at the rear, the tail is
always removed from the front, and growth is simply skipping one
dequeue. Combined with a 2D array board and a `Position` structure,
the result is a complete, efficient and easy-to-explain console game
written in pure C.
