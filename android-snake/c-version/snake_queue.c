/*
 * ============================================================
 *  Snake Game Using Queue Data Structure
 *  Data Structures Mini Project - pure C (C99), no graphics library
 * ============================================================
 *
 *  Data structures used:
 *    1. QUEUE (circular queue implemented with an array)
 *       Stores the snake body positions. The snake moves exactly
 *       like a queue works: a new head position is ENQUEUED at the
 *       rear every step, and the old tail position is DEQUEUED
 *       from the front - unless food is eaten, in which case the
 *       tail is kept and the snake grows by one.
 *    2. 2D ARRAY
 *       The game board. board[row][col] holds ' ', '#', 'O' or '*'
 *       so drawing the screen and checking collisions is O(1).
 *    3. STRUCT
 *       A Position {row, col} is one element of the queue.
 *
 *  Controls:  W/A/S/D or Arrow Keys to move, P pause, Q quit
 *
 *  Build:  gcc -std=c99 -Wall -Wextra -O2 -o snake_queue snake_queue.c
 *  Run:    ./snake_queue          (Windows: snake_queue.exe)
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

/* ---------- Platform-specific console input / sleep ---------- */
#ifdef _WIN32
#include <conio.h>
#include <windows.h>
#define SLEEP_MS(ms) Sleep(ms)
#else
#include <termios.h>
#include <unistd.h>
#include <sys/select.h>
#define SLEEP_MS(ms) usleep((ms) * 1000)
#endif

/* ------------------------- Constants ------------------------ */
#define BOARD_ROWS 18
#define BOARD_COLS 36
#define QUEUE_CAPACITY (BOARD_ROWS * BOARD_COLS)
#define START_LENGTH 4
#define START_DELAY_MS 180
#define MIN_DELAY_MS 70

/* --------------------- Data structures ---------------------- */
/* One cell position on the board; one element of the queue. */
typedef struct {
    int row;
    int col;
} Position;

/*
 * Circular queue of snake body positions.
 *   front = index of the TAIL (oldest position, dequeued first)
 *   rear  = index where the next HEAD position will be enqueued
 *   size  = current length of the snake
 */
typedef struct {
    Position items[QUEUE_CAPACITY];
    int front;
    int rear;
    int size;
} Queue;

/* ----------------------- Global state ----------------------- */
static char board[BOARD_ROWS][BOARD_COLS]; /* 2D array: the game board */
static Queue snake;                        /* queue: the snake body    */
static Position food;                      /* current food position    */
static int direction_row, direction_col;   /* current movement vector  */
static int score;
static int game_over;

/* ==================== Queue operations ====================== */
/* All queue operations are O(1). */

static void queue_init(Queue *q) {
    q->front = 0;
    q->rear = 0;
    q->size = 0;
}

static int queue_is_full(const Queue *q) {
    return q->size == QUEUE_CAPACITY;
}

/* Add a position at the rear (the snake's new head). */
static int enqueue(Queue *q, Position p) {
    if (queue_is_full(q)) return 0;
    q->items[q->rear] = p;
    q->rear = (q->rear + 1) % QUEUE_CAPACITY; /* circular wrap */
    q->size++;
    return 1;
}

/* Remove and return the position at the front (the snake's tail). */
static Position dequeue(Queue *q) {
    Position p = q->items[q->front];
    q->front = (q->front + 1) % QUEUE_CAPACITY; /* circular wrap */
    q->size--;
    return p;
}

/* Look at the head (most recently enqueued position). */
static Position queue_head(const Queue *q) {
    int idx = (q->rear - 1 + QUEUE_CAPACITY) % QUEUE_CAPACITY;
    return q->items[idx];
}

/* Check whether a position is already part of the snake body. */
static int queue_contains(const Queue *q, Position p) {
    int i;
    for (i = 0; i < q->size; i++) {
        Position cur = q->items[(q->front + i) % QUEUE_CAPACITY];
        if (cur.row == p.row && cur.col == p.col) return 1;
    }
    return 0;
}

/* ==================== Board functions ======================= */

/* Fill the board array with empty cells. */
static void board_clear(void) {
    int r, c;
    for (r = 0; r < BOARD_ROWS; r++)
        for (c = 0; c < BOARD_COLS; c++)
            board[r][c] = ' ';
}

/*
 * Rebuild the board array from the queue + food, then print it.
 * 'O' = snake head, 'o' = snake body, '*' = food, '#' = wall.
 */
static void draw_board(void) {
    int r, c, i;
    Position head = queue_head(&snake);

    board_clear();
    for (i = 0; i < snake.size; i++) {
        Position p = snake.items[(snake.front + i) % QUEUE_CAPACITY];
        board[p.row][p.col] = 'o';
    }
    board[head.row][head.col] = 'O';
    board[food.row][food.col] = '*';

#ifdef _WIN32
    system("cls");
#else
    printf("\033[H\033[J"); /* ANSI: move home + clear screen */
#endif

    printf("  SNAKE GAME USING QUEUE        Score: %d   Length: %d\n",
           score, snake.size);
    printf("  ");
    for (c = 0; c < BOARD_COLS + 2; c++) putchar('#');
    putchar('\n');
    for (r = 0; r < BOARD_ROWS; r++) {
        printf("  #");
        for (c = 0; c < BOARD_COLS; c++) putchar(board[r][c]);
        printf("#\n");
    }
    printf("  ");
    for (c = 0; c < BOARD_COLS + 2; c++) putchar('#');
    printf("\n  W/A/S/D or Arrow Keys: move    P: pause    Q: quit\n");
}

/* Place food on a random empty cell (never on the snake). */
static void place_food(void) {
    Position p;
    do {
        p.row = rand() % BOARD_ROWS;
        p.col = rand() % BOARD_COLS;
    } while (queue_contains(&snake, p));
    food = p;
}

/* ===================== Game functions ======================= */

/* Reset queue, board, score and direction for a new game. */
static void game_init(void) {
    int i;
    int mid_row = BOARD_ROWS / 2;
    int mid_col = BOARD_COLS / 2;

    queue_init(&snake);
    /* Enqueue the starting body: tail first, head last. */
    for (i = START_LENGTH - 1; i >= 0; i--) {
        Position p;
        p.row = mid_row;
        p.col = mid_col - i;
        enqueue(&snake, p);
    }

    direction_row = 0;
    direction_col = 1; /* start moving right */
    score = 0;
    game_over = 0;
    place_food();
}

/*
 * Move the snake one step.
 *   1. Compute the new head position.
 *   2. Collision check: wall or own body -> game over.
 *   3. Enqueue the new head.
 *   4. If food was eaten: score++, new food, keep the tail
 *      (snake grows). Otherwise dequeue the tail, so the
 *      length stays the same - this is the queue in action.
 */
static void game_step(void) {
    Position head = queue_head(&snake);
    Position next;
    next.row = head.row + direction_row;
    next.col = head.col + direction_col;

    /* Wall collision */
    if (next.row < 0 || next.row >= BOARD_ROWS ||
        next.col < 0 || next.col >= BOARD_COLS) {
        game_over = 1;
        return;
    }

    /* Self collision (the tail cell is safe: it moves away,
       unless the snake is about to grow by eating food) */
    if (queue_contains(&snake, next)) {
        Position tail = snake.items[snake.front];
        int eats = (next.row == food.row && next.col == food.col);
        if (eats || next.row != tail.row || next.col != tail.col) {
            game_over = 1;
            return;
        }
    }

    enqueue(&snake, next); /* new head enters the queue */

    if (next.row == food.row && next.col == food.col) {
        score += 10;
        if (queue_is_full(&snake)) {
            game_over = 1; /* board completely filled: you win */
            return;
        }
        place_food();      /* tail NOT dequeued -> snake grows */
    } else {
        dequeue(&snake);   /* old tail leaves the queue */
    }
}

/* Change direction, ignoring a direct 180-degree reverse. */
static void set_direction(int dr, int dc) {
    if (dr == -direction_row && dc == -direction_col) return;
    direction_row = dr;
    direction_col = dc;
}

/* ================== Console input handling ================== */
#ifndef _WIN32
static struct termios old_termios;
static int raw_mode_on = 0;

/* Put the terminal into raw mode so keys are read instantly. */
static void terminal_raw_on(void) {
    struct termios raw;
    if (tcgetattr(STDIN_FILENO, &old_termios) != 0) return;
    raw = old_termios;
    raw.c_lflag &= ~(ICANON | ECHO);
    raw.c_cc[VMIN] = 0;
    raw.c_cc[VTIME] = 0;
    tcsetattr(STDIN_FILENO, TCSANOW, &raw);
    raw_mode_on = 1;
}

static void terminal_raw_off(void) {
    if (raw_mode_on) tcsetattr(STDIN_FILENO, TCSANOW, &old_termios);
    raw_mode_on = 0;
}
#endif

/*
 * Wait up to delay_ms for a key press.
 * Returns the key code, or -1 if no key was pressed.
 * Arrow keys are returned as 'w', 'a', 's', 'd'.
 */
static int read_key_timeout(int delay_ms) {
#ifdef _WIN32
    int waited = 0;
    while (waited < delay_ms) {
        if (_kbhit()) {
            int ch = _getch();
            if (ch == 0 || ch == 224) { /* arrow key prefix */
                ch = _getch();
                if (ch == 72) return 'w';
                if (ch == 80) return 's';
                if (ch == 75) return 'a';
                if (ch == 77) return 'd';
                return -1;
            }
            return ch;
        }
        Sleep(10);
        waited += 10;
    }
    return -1;
#else
    fd_set set;
    struct timeval tv;
    char ch;
    FD_ZERO(&set);
    FD_SET(STDIN_FILENO, &set);
    tv.tv_sec = delay_ms / 1000;
    tv.tv_usec = (delay_ms % 1000) * 1000;
    if (select(STDIN_FILENO + 1, &set, NULL, NULL, &tv) <= 0) return -1;
    if (read(STDIN_FILENO, &ch, 1) != 1) return -1;
    if (ch == '\033') { /* escape sequence: arrow keys */
        char seq[2];
        if (read(STDIN_FILENO, &seq[0], 1) != 1) return -1;
        if (read(STDIN_FILENO, &seq[1], 1) != 1) return -1;
        if (seq[0] == '[') {
            if (seq[1] == 'A') return 'w';
            if (seq[1] == 'B') return 's';
            if (seq[1] == 'C') return 'd';
            if (seq[1] == 'D') return 'a';
        }
        return -1;
    }
    return (unsigned char)ch;
#endif
}

/* ======================= Game loop ========================== */
static void play_game(void) {
    int delay = START_DELAY_MS;

    game_init();
#ifndef _WIN32
    terminal_raw_on();
#endif

    while (!game_over) {
        int key;
        draw_board();

        key = read_key_timeout(delay);
        if (key == 'q' || key == 'Q') break;
        if (key == 'p' || key == 'P') {
            printf("\n  Paused. Press any key to continue...");
            fflush(stdout);
            while (read_key_timeout(60000) == -1) { /* wait */ }
            continue;
        }
        if (key == 'w' || key == 'W') set_direction(-1, 0);
        else if (key == 's' || key == 'S') set_direction(1, 0);
        else if (key == 'a' || key == 'A') set_direction(0, -1);
        else if (key == 'd' || key == 'D') set_direction(0, 1);

        game_step();

        /* Speed up slightly as the score grows. */
        delay = START_DELAY_MS - (score / 10) * 4;
        if (delay < MIN_DELAY_MS) delay = MIN_DELAY_MS;
    }

#ifndef _WIN32
    terminal_raw_off();
#endif
    draw_board();
    printf("\n  GAME OVER!  Final score: %d   Snake length: %d\n",
           score, snake.size);
}

/* ==================== Menu-driven main ====================== */
static void show_instructions(void) {
    printf("\n---------------- How to Play ----------------\n");
    printf(" 1. Move the snake with W/A/S/D or Arrow Keys.\n");
    printf(" 2. Eat the food (*) to grow and score 10 points.\n");
    printf(" 3. Do not hit the walls (#) or your own body (o).\n");
    printf(" 4. Press P to pause and Q to quit the game.\n");
    printf(" 5. The snake moves faster as your score grows.\n");
    printf("---------------------------------------------\n");
}

static void show_about(void) {
    printf("\n----------- Data Structures Used ------------\n");
    printf(" QUEUE (circular, array-based): stores the snake\n");
    printf("   body. New head = enqueue, old tail = dequeue.\n");
    printf("   Eating food skips the dequeue, so it grows.\n");
    printf(" 2D ARRAY: the game board for drawing and O(1)\n");
    printf("   cell access during collision checks.\n");
    printf(" STRUCT: Position {row, col}, one queue element.\n");
    printf("---------------------------------------------\n");
}

int main(void) {
    int choice;
    char line[64];

    srand((unsigned int)time(NULL));

    for (;;) {
        printf("\n============================================\n");
        printf("   SNAKE GAME USING QUEUE DATA STRUCTURE\n");
        printf("============================================\n");
        printf("   1. Start Game\n");
        printf("   2. How to Play\n");
        printf("   3. About Data Structures\n");
        printf("   4. Exit\n");
        printf("--------------------------------------------\n");
        printf("   Enter your choice (1-4): ");
        fflush(stdout);

        if (!fgets(line, sizeof(line), stdin)) break;
        if (sscanf(line, "%d", &choice) != 1) choice = 0;

        switch (choice) {
            case 1: play_game(); break;
            case 2: show_instructions(); break;
            case 3: show_about(); break;
            case 4:
                printf("\nThank you for playing. Goodbye!\n");
                return 0;
            default:
                printf("\nInvalid choice. Please enter 1, 2, 3 or 4.\n");
        }
    }
    return 0;
}
