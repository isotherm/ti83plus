; Before the evaluator uses the temporary string, test its entire payload.
        push de
        ex de,hl
        inc hl
        inc hl
        ld d,h
        ld e,l
        inc de
        ld (hl),$a5
        ld bc,6143
        ldir
probeEnd:
        pop de
