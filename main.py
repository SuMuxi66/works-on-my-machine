"""Works on My Machine - make.fun entry."""
import os
LINE='My machine has seen this code at its worst and stayed; yours is meeting it for the first time and, frankly, reacting normally.'
assert 1 <= len(LINE) <= 280 and "\n" not in LINE
os.makedirs("/output",exist_ok=True)
open("/output/entry.txt","w",encoding="utf-8").write(LINE+"\n")
