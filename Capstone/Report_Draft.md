# Capstone Project: Make the Computer Draw a Box
**Course:** Nand to Tetris – I (ETCCNT301)  
**Name:** Trushi Kataria  
**Roll No.:** 2501730455  
**Personal number:** K = 55

## 1. Objective
The objective of this project is to build the Hack computer using HDL components, write a two-pass assembler in Python, and create a Hack assembly program that displays a black rectangular box while a keyboard key is pressed. The box is cleared when the key is released.

## 2. Personal calculations and box dimensions
The personal number is the last two digits of the roll number:
K = 55.

K mod 3 = 1, so the additional assembler feature is clear error reporting with the source line number. K mod 4 = 3, so the width is 16 × (3 + 1) = 64 pixels. The box starts at row 55 and is 20 rows tall, covering rows 55 to 74.

One screen row contains 32 words. Therefore, the starting address is SCREEN + 32 × 55 = 16384 + 1760 = 18144. The box is 64 pixels wide, which is four 16-bit screen words per row.

## 3. Part A — Building the computer
The required HDL integration consists of CPU.hdl, Memory.hdl, and Computer.hdl. The CPU combines the ALU, registers, control logic, and program counter. Memory connects the required RAM and memory-mapped screen and keyboard. Computer integrates the CPU, memory, and ROM interface.

**Insert your actual test screenshots here:** CPU.tst, Memory.tst, ComputerAdd.tst, ComputerMax.tst, and ComputerRect.tst.  
Record whether each official test passed. If a built-in chip was used instead of an earlier lab chip, identify it here.

## 4. Part B — Python assembler
The assembler uses two passes. In the first pass, it removes comments and blank lines and records label names with their ROM addresses. In the second pass, it converts A-instructions and C-instructions into 16-bit binary machine instructions. New variables are assigned RAM addresses beginning at 16.

Because K mod 3 = 1, the assembler's additional feature is line-numbered error reporting. For an invalid instruction, it prints a message in the format `Line 7: invalid instruction` instead of displaying an unhandled traceback.

**Insert comparison/test evidence here:** Add.asm, Max.asm, Rect.asm, and Pong.asm output comparisons with the official assembler.

## 5. Part C — Box program
The Box.asm program repeatedly checks the keyboard memory address. If a key is pressed, it selects -1 as the screen word value, making all 16 pixels in each word black. If no key is pressed, it selects 0, clearing the rectangle.

The program writes four consecutive words on each of 20 rows. After writing a row, it advances the screen pointer by 28 words so that the next row begins 32 words after the previous row's start. The first row begins at address 18144. The program then repeats the keyboard check.

**Insert your CPU Emulator screenshot here:** Show the box while a key is pressed. Also test that it disappears after the key is released.

## 6. Mistake fixed
Replace this paragraph with a genuine mistake you encountered while testing. Explain the incorrect result, how you identified the cause, the correction you made, and the result after correction. Do not claim a test or debugging experience that you did not perform.

## 7. Conclusion
This project connects digital logic design, computer architecture, assembly language, and assembler implementation. The personalized values derived from K = 55 determine the box position, dimensions, and assembler error-reporting feature. The final submission should include the tested HDL files, assembler.py, Box.asm, Box.hack, and the required screenshots.
