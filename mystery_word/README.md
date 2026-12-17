# Mystery Word

Run `python -m mystery_word` from the repository root. The program crosses out matches in both directions and reads the unused letters from left to right. The supplied puzzle spells **PYTHON**.

The first line of [example.txt](example.txt) contains the puzzle. Each following line contains a word to remove. Spaces and case are ignored. Order matters because a crossed-out letter is no longer available.

This version checks bounds before indexing and returns the modified lists shown in the examples. The test suite uses the bundled text file in place of missing example paths. [Original archive](../archive/Mystery_word.zip).
