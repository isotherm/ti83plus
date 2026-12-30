; Disposable diagnostic callback replacing the test app's Home handler.
; The host fills the source block with a converted PlusSix result.
        org $41f4
        or a
        jr nz,yieldOS          ; keep native keys and submission
        push hl
        ld hl,($8478)
        ld a,l
        or a
        jr nz,other
        ld a,h
        cp $80
        jr nz,other
        ld a,($847a)
        cp $80                 ; trigger for the test input 8
        jr nz,other
        push de
        push bc
        push ix
        ld hl,source
        ld de,$848e
        ld bc,finish-source
        ldir
        ld hl,$848e
        ld bc,finish-source-1
        set 2,(iy+$49)         ; match 38:7B7A and 38:7B83
        res 6,(iy+$49)
        ld a,$18
        rst $28
        dw $53c8               ; native result writer, no direct private calls
        res 2,(iy+$49)
        res 5,(iy+0)           ; skip the extra Done path at 38:7B96
        pop ix
        pop bc
        pop de
        pop hl
        ld a,1
        or a
        ret
other:  pop hl
        xor a
yieldOS:
        cp a
        ret
source: db 0
finish:
