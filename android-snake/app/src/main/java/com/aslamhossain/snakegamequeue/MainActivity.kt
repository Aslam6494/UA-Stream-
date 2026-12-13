package com.aslamhossain.snakegamequeue

import android.app.Activity
import android.content.Context
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.RectF
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.view.Gravity
import android.view.MotionEvent
import android.view.View
import android.widget.Button
import android.widget.LinearLayout
import android.widget.TextView
import kotlin.math.abs
import kotlin.random.Random

/**
 * Snake Game Using Queue Data Structure - Android version.
 *
 * This is the Android (Kotlin) version of the original pure-C project
 * (see c-version/snake_queue.c). The data-structure idea is identical:
 *
 *   QUEUE  -> the snake body. We use ArrayDeque<Position> as the queue:
 *             enqueue head  = snake.addLast(newHead)    (rear of queue)
 *             dequeue tail  = snake.removeFirst()       (front of queue)
 *             eating food   = skip the dequeue, so the snake grows by 1.
 *   BOARD  -> a grid of COLS x ROWS cells, drawn on a Canvas.
 *   STRUCT -> data class Position(row, col), one element of the queue.
 *
 * Controls: swipe on the board, or use the on-screen D-pad buttons.
 */
class MainActivity : Activity() {

    private lateinit var gameView: SnakeGameView
    private lateinit var scoreText: TextView
    private lateinit var startPauseButton: Button

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setBackgroundColor(Color.rgb(10, 18, 28))
            setPadding(24, 24, 24, 24)
        }

        val title = TextView(this).apply {
            text = "🐍 Snake Queue"
            textSize = 30f
            setTextColor(Color.rgb(126, 231, 135))
            gravity = Gravity.CENTER
        }
        root.addView(title)

        scoreText = TextView(this).apply {
            textSize = 18f
            setTextColor(Color.WHITE)
            gravity = Gravity.CENTER
        }
        root.addView(scoreText)

        val howTo = TextView(this).apply {
            text = "Swipe or use D-pad • Eat food to grow • Don't hit walls or yourself"
            textSize = 13f
            setTextColor(Color.rgb(170, 190, 210))
            gravity = Gravity.CENTER
        }
        root.addView(howTo)

        gameView = SnakeGameView(this) { score, length, high, state ->
            scoreText.text = "Score: $score    Length: $length    High: $high"
            startPauseButton.text = when (state) {
                SnakeGameView.State.READY -> "▶ Start"
                SnakeGameView.State.RUNNING -> "⏸ Pause"
                SnakeGameView.State.PAUSED -> "▶ Resume"
                SnakeGameView.State.GAME_OVER -> "↻ Play Again"
            }
        }
        root.addView(
            gameView,
            LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, 0, 1f
            )
        )

        // Start / Pause / Restart row
        val actionRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
        }
        startPauseButton = Button(this).apply {
            text = "▶ Start"
            textSize = 18f
            setOnClickListener { gameView.toggleStartPause() }
        }
        val restartButton = Button(this).apply {
            text = "↻ Restart"
            textSize = 18f
            setOnClickListener { gameView.restart() }
        }
        actionRow.addView(startPauseButton)
        actionRow.addView(restartButton)
        root.addView(actionRow)

        // On-screen D-pad (Android touch controls)
        root.addView(dpadRow("⬆" to { gameView.setDirection(-1, 0) }))
        root.addView(dpadRow("⬅" to { gameView.setDirection(0, -1) },
                             "⬇" to { gameView.setDirection(1, 0) },
                             "➡" to { gameView.setDirection(0, 1) }))

        setContentView(root)
        gameView.notifyState()
    }

    /** One row of the D-pad; null entries become empty spacers. */
    private fun dpadRow(vararg cells: Pair<String, () -> Unit>?): LinearLayout {
        val row = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
        }
        if (cells.size == 1) {
            row.addView(spacer())
            row.addView(dpadButton(cells[0]!!.first, cells[0]!!.second))
            row.addView(spacer())
        } else {
            for (cell in cells) {
                if (cell == null) row.addView(spacer())
                else row.addView(dpadButton(cell.first, cell.second))
            }
        }
        return row
    }

    private fun spacer(): View = View(this).apply {
        layoutParams = LinearLayout.LayoutParams(150, 110)
    }

    private fun dpadButton(label: String, action: () -> Unit): Button =
        Button(this).apply {
            text = label
            textSize = 24f
            layoutParams = LinearLayout.LayoutParams(150, 110)
            setOnClickListener { action() }
        }

    override fun onPause() {
        super.onPause()
        gameView.pauseIfRunning()
    }
}

/** One cell position on the board; one element of the queue. */
data class Position(val row: Int, val col: Int)

class SnakeGameView(
    context: Context,
    private val onStateChanged: (score: Int, length: Int, high: Int, state: State) -> Unit
) : View(context) {

    enum class State { READY, RUNNING, PAUSED, GAME_OVER }

    companion object {
        const val COLS = 18
        const val ROWS = 24
        const val START_LENGTH = 4
        const val START_DELAY_MS = 220L
        const val MIN_DELAY_MS = 90L
    }

    // THE QUEUE: front (first) = tail, rear (last) = head.
    private val snake = ArrayDeque<Position>()
    private var food = Position(5, 12)
    private var dirRow = 0
    private var dirCol = 1
    private var pendingDirRow = 0
    private var pendingDirCol = 1
    private var score = 0
    private var state = State.READY

    private val prefs = context.getSharedPreferences("snake_queue", Context.MODE_PRIVATE)
    private var highScore = prefs.getInt("high_score", 0)

    private val handler = Handler(Looper.getMainLooper())
    private val tick = object : Runnable {
        override fun run() {
            if (state != State.RUNNING) return
            step()
            invalidate()
            if (state == State.RUNNING) handler.postDelayed(this, currentDelay())
        }
    }

    private val paint = Paint(Paint.ANTI_ALIAS_FLAG)
    private var touchX = 0f
    private var touchY = 0f

    init {
        resetGame()
        isFocusable = true
    }

    fun notifyState() = onStateChanged(score, snake.size, highScore, state)

    private fun currentDelay(): Long =
        (START_DELAY_MS - (score / 10) * 8L).coerceAtLeast(MIN_DELAY_MS)

    /** Reset queue, score and direction for a new game. */
    private fun resetGame() {
        snake.clear()
        val midRow = ROWS / 2
        val midCol = COLS / 2
        // Enqueue starting body: tail first, head last.
        for (i in START_LENGTH - 1 downTo 0) {
            snake.addLast(Position(midRow, midCol - i)) // enqueue
        }
        dirRow = 0; dirCol = 1
        pendingDirRow = 0; pendingDirCol = 1
        score = 0
        placeFood()
    }

    /** Place food on a random empty cell (never on the snake). */
    private fun placeFood() {
        var p: Position
        do {
            p = Position(Random.nextInt(ROWS), Random.nextInt(COLS))
        } while (snake.contains(p))
        food = p
    }

    fun toggleStartPause() {
        when (state) {
            State.READY -> start()
            State.RUNNING -> pauseIfRunning()
            State.PAUSED -> start()
            State.GAME_OVER -> restart()
        }
        notifyState()
        invalidate()
    }

    private fun start() {
        state = State.RUNNING
        handler.removeCallbacks(tick)
        handler.postDelayed(tick, currentDelay())
    }

    fun pauseIfRunning() {
        if (state == State.RUNNING) {
            state = State.PAUSED
            handler.removeCallbacks(tick)
            notifyState()
            invalidate()
        }
    }

    fun restart() {
        handler.removeCallbacks(tick)
        resetGame()
        state = State.RUNNING
        notifyState()
        invalidate()
        handler.postDelayed(tick, currentDelay())
    }

    /** Change direction, ignoring a direct 180-degree reverse. */
    fun setDirection(dr: Int, dc: Int) {
        if (dr == -dirRow && dc == -dirCol) return
        pendingDirRow = dr
        pendingDirCol = dc
        if (state == State.READY) toggleStartPause()
    }

    /**
     * Move the snake one step - the queue in action:
     *   1. Compute the new head position.
     *   2. Collision check: wall or own body -> game over.
     *   3. Enqueue the new head (addLast).
     *   4. Food eaten: score += 10, new food, keep tail (grow).
     *      Otherwise dequeue the tail (removeFirst).
     */
    private fun step() {
        dirRow = pendingDirRow
        dirCol = pendingDirCol

        val head = snake.last()
        val next = Position(head.row + dirRow, head.col + dirCol)

        // Wall collision
        if (next.row !in 0 until ROWS || next.col !in 0 until COLS) {
            gameOver(); return
        }
        // Self collision (tail cell is safe: it moves away,
        // unless the snake is about to grow by eating food)
        val eats = next == food
        if (snake.contains(next) && (eats || next != snake.first())) {
            gameOver(); return
        }

        snake.addLast(next) // ENQUEUE new head

        if (eats) {
            score += 10
            if (snake.size >= ROWS * COLS) { gameOver(); return }
            placeFood()     // tail NOT dequeued -> snake grows
        } else {
            snake.removeFirst() // DEQUEUE old tail
        }
        notifyState()
    }

    private fun gameOver() {
        state = State.GAME_OVER
        handler.removeCallbacks(tick)
        if (score > highScore) {
            highScore = score
            prefs.edit().putInt("high_score", highScore).apply()
        }
        notifyState()
    }

    /** Swipe controls: swipe up/down/left/right on the board. */
    override fun onTouchEvent(event: MotionEvent): Boolean {
        when (event.action) {
            MotionEvent.ACTION_DOWN -> {
                touchX = event.x; touchY = event.y
                return true
            }
            MotionEvent.ACTION_UP -> {
                val dx = event.x - touchX
                val dy = event.y - touchY
                if (abs(dx) < 40 && abs(dy) < 40) {
                    toggleStartPause() // tap = start/pause
                } else if (abs(dx) > abs(dy)) {
                    setDirection(0, if (dx > 0) 1 else -1)
                } else {
                    setDirection(if (dy > 0) 1 else -1, 0)
                }
                performClick()
                return true
            }
        }
        return super.onTouchEvent(event)
    }

    override fun performClick(): Boolean {
        super.performClick()
        return true
    }

    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)
        val cell = minOf(width.toFloat() / COLS, height.toFloat() / ROWS)
        val boardW = cell * COLS
        val boardH = cell * ROWS
        val ox = (width - boardW) / 2f
        val oy = (height - boardH) / 2f

        // Board background + border (walls)
        paint.style = Paint.Style.FILL
        paint.color = Color.rgb(16, 28, 42)
        canvas.drawRoundRect(RectF(ox, oy, ox + boardW, oy + boardH), 24f, 24f, paint)
        paint.style = Paint.Style.STROKE
        paint.strokeWidth = 6f
        paint.color = Color.rgb(126, 231, 135)
        canvas.drawRoundRect(RectF(ox, oy, ox + boardW, oy + boardH), 24f, 24f, paint)
        paint.style = Paint.Style.FILL

        // Grid dots
        paint.color = Color.rgb(34, 52, 74)
        for (r in 0 until ROWS) for (c in 0 until COLS) {
            canvas.drawCircle(ox + (c + 0.5f) * cell, oy + (r + 0.5f) * cell, 3f, paint)
        }

        // Food
        paint.color = Color.rgb(255, 71, 87)
        canvas.drawCircle(
            ox + (food.col + 0.5f) * cell, oy + (food.row + 0.5f) * cell,
            cell * 0.36f, paint
        )

        // Snake body from the queue: tail (front) -> head (rear)
        val body = snake.toList()
        body.forEachIndexed { index, pos ->
            val isHead = index == body.lastIndex
            paint.color = if (isHead) Color.rgb(255, 209, 102)
                          else Color.rgb(46, 204, 113)
            val inset = cell * 0.08f
            val rect = RectF(
                ox + pos.col * cell + inset, oy + pos.row * cell + inset,
                ox + (pos.col + 1) * cell - inset, oy + (pos.row + 1) * cell - inset
            )
            canvas.drawRoundRect(rect, cell * 0.35f, cell * 0.35f, paint)
            if (isHead) {
                paint.color = Color.rgb(10, 18, 28)
                val cx = ox + (pos.col + 0.5f) * cell
                val cy = oy + (pos.row + 0.5f) * cell
                canvas.drawCircle(cx - cell * 0.14f, cy - cell * 0.08f, cell * 0.07f, paint)
                canvas.drawCircle(cx + cell * 0.14f, cy - cell * 0.08f, cell * 0.07f, paint)
            }
        }

        // Overlay text for menu / pause / game over
        val overlay = when (state) {
            State.READY -> "Snake Queue\nTap Start or swipe"
            State.PAUSED -> "Paused\nTap Resume"
            State.GAME_OVER -> "GAME OVER\nScore: $score\nTap Play Again"
            State.RUNNING -> null
        }
        if (overlay != null) {
            paint.color = Color.argb(170, 5, 10, 18)
            canvas.drawRoundRect(RectF(ox, oy, ox + boardW, oy + boardH), 24f, 24f, paint)
            paint.color = Color.WHITE
            paint.textAlign = Paint.Align.CENTER
            val lines = overlay.split("\n")
            lines.forEachIndexed { i, line ->
                paint.textSize = if (i == 0) 64f else 40f
                canvas.drawText(
                    line, width / 2f,
                    oy + boardH / 2f + (i - lines.size / 2f) * 72f + 24f, paint
                )
            }
            paint.textAlign = Paint.Align.LEFT
        }
    }
}
