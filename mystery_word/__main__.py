from pathlib import Path
from .word_search_program import word_search_main

print(word_search_main(Path(__file__).with_name("example.txt")))
