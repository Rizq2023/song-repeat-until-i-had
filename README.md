# Until I Had

A one-line entry for the make.fun bounty "The Song on Repeat in Your
Headphones the Longest".

`main.py` writes a single line to `entry.txt` inside the directory named by
`MAKEFUN_OUTPUT_DIR` (falling back to `ENTRY_OUT`, then the current
directory). The line names the song, the play count that kept it in the
headphones, the lyric moment that caused each replay, and what changed by
the time the replaying stopped.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

No dependencies beyond the Python standard library.
