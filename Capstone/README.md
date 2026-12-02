# Trushi Kataria — Nand to Tetris Capstone

Roll number: 2501730455  
K = 55

## Calculated requirements
- Starting row: 55
- Height: 20 rows (rows 55 through 74)
- Width: 16 × ((55 mod 4) + 1) = 64 pixels = 4 Hack words
- Starting screen address: SCREEN + 32 × 55 = 16384 + 1760 = 18144
- K mod 3 = 1: assembler must report invalid instructions with the original source line number.

## Part B — Assembler
Run:
```bash
python assembler.py Box.asm
```
This creates `Box.hack` beside `Box.asm`. The assembler uses two passes:
1. Removes comments/blank lines and records labels at ROM addresses.
2. Encodes A- and C-instructions into 16-bit binary words and allocates new variables from RAM address 16.

For K=55, invalid instructions produce a message such as `Line 7: invalid instruction`.

## Part C — Box program
`Box.asm` checks the keyboard continuously. It writes four words on each of 20 screen rows, beginning at address 18144. A pressed key selects -1 (all black pixels); no key selects 0 (white/cleared pixels).

## Part A — Important
The PDF asks you to combine your previously completed lab chips into `CPU.hdl`, `Memory.hdl`, and `Computer.hdl`, then run the official test scripts. Those lab chip files and test results were not included with the assignment PDF, so they cannot be truthfully completed or represented as tested in this starter package. Add your own course/lab HDL files and screenshots.

## Validation checklist
- [ ] Run `assembler.py` on `Add.asm`, `Max.asm`, `Rect.asm`, and `Pong.asm`.
- [ ] Compare each output with the official assembler output.
- [ ] Run `CPU.tst`, `Memory.tst`, `ComputerAdd.tst`, `ComputerMax.tst`, and `ComputerRect.tst`; save screenshots.
- [ ] Assemble `Box.asm` using this assembler, open `Box.hack` in the CPU Emulator, and test with a key pressed and released.
- [ ] Add screenshots and one real example of a mistake you fixed to the report.
