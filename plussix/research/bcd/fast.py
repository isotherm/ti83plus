"""Column experiments. Shadow variants require interrupts enabled on entry."""
from aligned import build,index_code

def column(rows,bcd,shadow):
    lookup=index_code(bcd)
    if not bcd:
        lookup=lookup.replace('ld l,a\n        ld h,#0x44\n        ld a,c','ld l,a\n        dec h\n        ld a,c')
    else:
        lookup=lookup.replace('inc h\n        inc h\n        ld a,b','ld h,#0x46\n        ld a,b')
    if shadow:
        start="""di
        ex af,af'
        ld a,c
        exx
        ld c,a
        exx
        ld a,(de)
        inc de
        exx
        ld b,a
        add a,c"""
        carry="ex af,af'"
        dst=high='exx'
        finish='exx\n        ei'
    else:
        # The two source pointer bytes are free until the end of the column.
        start="""push de
        push hl
        push af
        ld a,(de)
        ld d,a
        add a,c"""
        lookup=(lookup.replace('ld a,b','ld a,d').replace('sub b','sub d')
                .replace('ld c,(hl)','ld e,(hl)').replace('ld b,(hl)','ld d,(hl)')
                .replace('ld a,c\n        sub (hl)','ld a,e\n        sub (hl)'))
        carry='pop af\n        pop hl'
        dst=high=''
        finish='pop de\n        inc de'
    # D is at most $98. INC may leave a low nibble of A. The final ADC
    # adds at most one more, so DAA corrects both carries in one step.
    loop=f"""
        {start}
{lookup}        {carry}
        add a,e
        daa
        jr nc,qs_store
        inc d
qs_store:
        {dst}
        add a,(hl)
        daa
        ld (hl),a
        inc hl
        {high}
        ld a,d
        adc a,#0
        daa
        {finish}
"""
    return rows[:rows.index('qs_col:')+7]+loop+rows[rows.index('\tdjnz\tqs_col'):]

if __name__=='__main__':
    for shadow in (False,True):
        for bcd in (True,False):
            build(bcd,('shadow' if shadow else 'main')+('b' if bcd else 'c'),
                  lambda rows,b: column(rows,b,shadow))
