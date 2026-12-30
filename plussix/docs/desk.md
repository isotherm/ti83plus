# Math desk

Open APPS → PlusSix → 5. The standard Home hook remains available after
leaving the desk. The desk is a separate exact editor with its own
history. Its results leave the native numeric Ans unchanged.

![TilEm Math desk](images/desk.png)

Enter up to 40 tokens with the usual keys. ENTER evaluates. Left and
right move the insertion point, DEL removes the current token or the
last one at the end. Up and Down recall six recent submissions for
editing. CLEAR empties the line, then exits. MODE toggles Exact and
Auto for decimal input. TRACE pages through long answers.

TI-OS VPutMap draws proportional characters directly on the LCD. The
editor raises literal powers and square tokens and draws a radical
glyph. Results with a short numerator and denominator use three lines.
The input is a token editor, with linear division and parentheses.
This is a bounded display, without arbitrary nested mathematical boxes.

A versioned 295-byte PLUS6H AppVar holds history, a definition slot
and settings. It is created on normal desk exit. The app checks type,
length, signature and record bounds before loading. An archived or
incompatible book is left alone and the desk reports a failed save.
The active desk uses appBackUpScreen. A short RAM trampoline calls
other Flash pages relative to the installed app page. The ordinary
Home callback never needs the desk's RAM or history.
