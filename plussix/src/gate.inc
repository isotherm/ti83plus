; In Home the caller saves appBackUpScreen.
; A = relative page, DE = argument. Return A. Page zero calls the
; Home arithmetic core. Other pages have a JP at $4000.
dispatch:
        ld ($989e),a
        ld hl,gate
        ld de,$9872
        ld bc,gateEnd-gate
        ldir
        in a,(6)
        if defined BASIC_GATE
        add a,2
        endif
        ld ($989f),a
        if defined BASIC_GATE
        ld a,($989e)
        cp 6
        ld a,1
        jr z,toGate
        ld a,4
toGate:
        else
        ld a,($989e)
        cp 10
        ld a,1
        jr c,toGate
        ld a,4
toGate:
        endif
        jp $9872
gate:   ld c,a
        in a,(6)
        push af
        ld a,($989f)
        sub c
        out (6),a
        ex de,hl
        ld a,c
        or a
        jr z,coreCall
        call $4000
        jr gateDone
coreCall:
        call evaluate
gateDone:
        ld c,a
        pop af
        out (6),a
        ld a,c
        ret
gateEnd:
