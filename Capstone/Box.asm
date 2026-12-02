// Box.asm
// Student: Trushi Kataria
// Roll number: 2501730455
// K = 55; start row = 55; height = 20 rows; width = 64 pixels (4 words).
// While a key is pressed, draw the box. When released, clear it.

(CHECK_KEY)
    @KBD
    D=M
    @SET_BLACK
    D;JGT

// No key is pressed: select white (0) to erase the box.
    @COLOR
    M=0
    @DRAW_BOX
    0;JMP

(SET_BLACK)
    @COLOR
    M=-1

(DRAW_BOX)
    @20
    D=A
    @ROWS
    M=D

    @18144
    D=A
    @SCREEN_PTR
    M=D

(ROW_LOOP)
    @4
    D=A
    @COLS
    M=D

(WORD_LOOP)
    @COLOR
    D=M
    @SCREEN_PTR
    A=M
    M=D

    @SCREEN_PTR
    M=M+1

    @COLS
    MD=M-1
    @WORD_LOOP
    D;JGT

    // Move from the end of the four-word box to the same
    // horizontal position on the next screen row: +28 words.
    @28
    D=A
    @SCREEN_PTR
    M=D+M

    @ROWS
    MD=M-1
    @ROW_LOOP
    D;JGT

    @CHECK_KEY
    0;JMP

// Variables allocated by the assembler starting at RAM address 16:
// COLOR, ROWS, SCREEN_PTR, COLS.
