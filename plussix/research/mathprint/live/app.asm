; P6MP is a separate two-page TilEm prototype for monochrome OS 2.53MP.
        org $4000
        db $80,$0f,0,0,0,0
        db $80,$12,1,4
        db $80,$21,1,$80,$31,5
        db $80,$44,"P6MP"
        db $80,$81,2,$80,$90
        db 3,$26,9,4,4,$6f,$1b,$80
        db 2,$0d,$40
        defs 64,0
        db $80,$7f,0,0,0,0

bcall   macro selector
        rst $28
        dw selector
        endm
op1     equ $8478
fps     equ $9824
frame   equ 774+1692
limit   equ 128
record  equ limit+4
borrow  equ 144             ; 16 FPS slots for header + tokens
start:  bcall $4546
        ld hl,0
        ld ($844b),hl
        ld hl,version
        ld de,$0064
        ld b,6
match:  ld a,(de)
        cp (hl)
        jp nz,blocked
        inc hl
        inc de
        djnz match
        bit 4,(iy+$34)
        jr z,install
        ld hl,($9b8c)
        ld de,hook
        or a
        sbc hl,de
        jr nz,blocked
        in a,(6)
        ld hl,$9b8e
        cp (hl)
        jr nz,blocked
        bcall $4fae
        ld hl,offMsg
        jr say
install:
        call find
        jr nc,exists
        bcall $42e5
        ld de,1024
        or a
        sbc hl,de
        jr c,blocked
        call name
        ld hl,4+2*record
        bcall $4e6a
        inc de
        inc de
        ld hl,magic
        ld bc,4
        ldir
exists: call state
        jr c,blocked
        xor a
        ld (hl),a
        ld de,record
        add hl,de
        ld (hl),a
        ld hl,hook
        in a,(6)
        bcall $4fab
        ld hl,onMsg
        jr say
blocked: ld hl,badMsg
say:    ld a,(hl)
        or a
        jr z,waitKey
        inc hl
        push hl
        bcall $4504
        pop hl
        jr say
waitKey:
        bcall $4972
        call $0050
        dw $4027
version: db "2.53MP"
onMsg:  db "P6MP: Home CAS",0
offMsg: db "P6MP off",0
badMsg: db "P6MP unavailable",0
varName: db $15,"P6MPLNG",0
magic:  db "P6M2"
name:   ld hl,varName
        ld de,op1
        ld bc,9
        ldir
        ret
find:   call name
        bcall $42f1
        ret
state:  call find
        ret c
        ld a,b
        or a
        jr nz,invalid
        ex de,hl
        ld de,signature
        ld b,6
verify: ld a,(de)
        cp (hl)
        jr nz,invalid
        inc de
        inc hl
        djnz verify
        or a
        ret
invalid: scf
        ret
signature: dw 4+2*record
        db "P6M2"

hook:   db $83
resume: cp 3
        jr z,handle
        cp 2
        jr z,handle
        or a
        jr z,handle
pass:   cp a
        ret
handle: push hl
        push de
        push bc
        push ix
        ld c,a
        ld hl,op1
        ld b,6
save:   ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        push de
        djnz save
        ld a,c
        or a
        jr z,display
        cp 3
        jr nz,submitted
        ; A trip through Classic can have no event 2 at all.
        bit 5,(iy+$44)
        jp nz,miss
        call state
        jp c,miss
        ld (hl),0
        ld de,record
        add hl,de
        ld (hl),0
        jp miss
submitted:
        ; Event 2 sees closed prgm# and a flattened token stream.
        ; Return NZ only for a completed CAS result, bypassing 38:7B4D.
        call submit
        call state
        jp c,miss
        ld de,record
        add hl,de
        ld a,(hl)
        or a
        jp z,miss
        cp $fe
        jr z,shortFrame
        cp $ff
        jr nz,accepted
        ld (hl),0
        ld a,$fe
        jp restore
shortFrame:    ld (hl),0
        ld a,$fd
        jr restore
accepted:
        ld a,$ff
        jp restore
display:
        bit 5,(iy+$44)
        jp z,miss
        call state
        jp c,miss
        ; A complete pending record follows LAST.
        ; Promote it before any BCALL that could move the AppVar.
        push hl
        ld de,record
        add hl,de
        pop de
        ld a,(hl)
        or a
        jp z,miss
        cp limit+1
        jp nc,miss
        push hl
        ld bc,record
        ldir
        pop hl
        ld (hl),0
        ld de,limit+1
        add hl,de
        ld a,(hl)
        or a
        jr z,stage
        ; Only final integer results have a lossless native scalar here.
        inc hl
        ld e,(hl)
        inc hl
        ld d,(hl)
        ex de,hl
        push af
        bcall $4792             ; unsigned magnitude to OP2
        bcall $4156             ; OP2 to OP1
        pop af
        cp 2
        jr nz,store
        ld hl,op1
        set 7,(hl)
store:  bcall $4abf             ; StoAns
stage:  ld hl,borrow
        bcall $43a8
        call buffer
        ex de,hl
        ld hl,$9891
        ld bc,borrow
        ldir
        call state
        jr nc,ready
        call release
        jr miss
ready:
        ld b,0
        ld c,(hl)
        inc hl
        push bc
        ld de,$9891
        ldir
        pop bc
        ld a,c
        jr restore
miss:   xor a
restore:
        ld c,a
        ld hl,op1+11
        ld b,6
back:   pop de
        ld (hl),d
        dec hl
        ld (hl),e
        dec hl
        djnz back
        ld a,c
        or a
        jp z,leave
        cp $fd
        jr z,failMemory
        cp $fe
        jr z,reject
        cp $ff
        jr nz,paint
        ld a,2
        or a
        jp leave
; In MP mode type 02 reads $82B3 bytes from $9891 (37:6FEE,7013).
paint:  push bc
        ld hl,($82b3)
        push hl
        ld hl,$9891
        ld ($82b3),bc
        set 2,(iy+$49)
        res 6,(iy+$49)
        ld a,2
        bcall $53c8
        pop hl
        ld ($82b3),hl
        pop bc
        call recall
        call release
        res 2,(iy+$49)
clearDone: res 5,(iy+0)
        ld a,1
        or a
        jp leave
failMemory:
        pop ix
        pop bc
        pop de
        pop hl
        bcall $44b9
reject: pop ix
        pop bc
        pop de
        pop hl
        bcall $44bc
leave:  pop ix
        pop bc
        pop de
        pop hl
        ret

buffer: ld hl,(fps)
        ld de,borrow
        or a
        sbc hl,de
        ret
release: call buffer
        ld de,$9891
        ld bc,borrow
        ldir
        ld de,borrow
        bcall $43a2
        ret

; Type 02 paints but ENTER on the selected row does not insert it.
; 37:7297 copies $86EC to RAM page 83:$577E, newest first.
; Compare header and payload before changing only the recall type.
recall: ld a,($86f3)
        cp 2
        ret nz
        ld hl,($86f5)
        or a
        sbc hl,bc
        ret nz
        ld a,c
        add a,11             ; checked length 1..128 plus record header
        ld c,a
        push bc
        ld hl,$577e
        ld de,$9891
        call $1881
        pop bc
        ld hl,$86ec
        ld de,$9891
compare: ld a,(de)
        cp (hl)
        ret nz
        inc hl
        inc de
        dec c
        jr nz,compare
        ld hl,$9891
        ld (hl),$18
        ld de,$5785
        ld bc,1
        call $1881
        ret

submit: call state
        ret c
        push hl
        ld de,record
        add hl,de
        ld (hl),0
        bit 0,(iy+20)           ; full-screen Home only, as in 4.9
        jp nz,drop
        bit 5,(iy+$44)
        jp z,drop
        bcall $42e5
        ld de,frame+1024
        or a
        sbc hl,de
        jr nc,enough
        ; Under pressure refuse potentially exact expressions rather than
        ; allowing an unannounced numeric projection. Keep simple native
        ; operations available (including freeing list storage).
        call current
        jr c,drop
        ld a,b
        or a
        jr nz,drop
        ex de,hl
        ld c,(hl)
        inc hl
        ld b,(hl)
scan:   ld a,b
        or c
        jr z,drop
        inc hl
        dec bc
        ld a,(hl)
        cp 4                    ; allow a trailing STO X without a CAS frame
        jr nz,operand
        ld a,b
        or a
        jr nz,scan
        ld a,c
        cp 1
        jr nz,scan
        inc hl
        ld a,(hl)
        cp 'X'
        jr z,drop
        dec hl
        jr scan
operand:
        cp 'X'
        jr z,needRam
        cp $72
        jr nz,other
        pop de
        push de
        ld a,(de)               ; native Ans needs no CAS frame
        or a
        jr z,scan
        jr needRam
other:
        cp $bc
        jr z,needRam
        cp $83
        jr z,needRam
        cp $ef
        jr nz,scan
needRam:
        pop hl
        ld de,record
        add hl,de
        ld (hl),$fe
        ret
enough: pop hl
        ; 774 bytes for the 768-byte backup plus alignment, 1692 for Work.
        ld hl,frame
        bcall $43a8
        call base
        ex de,hl
        ld hl,$9872
        ld bc,768
        ldir
        call evaluate
        call base
        ld de,$9872
        ld bc,768
        ldir
        ld de,frame
        bcall $43a2
        ret
drop:   pop hl
        ld (hl),0
        ret
base:   ld hl,(fps)
        ld de,frame
        or a
        sbc hl,de
        ret
evaluate:
        call state
        ret c
        ; The RAM trampoline and two arguments live in appBackUpScreen.
        ld ($989a),hl
        ; An existing X belongs to TI. Never shadow a real or complex X.
        ld hl,$5800
        ld (op1),hl
        ld hl,0
        ld (op1+2),hl
        bcall $42f1
        ld a,0
        jr c,unbound
        inc a
unbound: ld ($989c),a
        call current
found:  jr c,forget
        ld a,b
        or a
        jr nz,forget
        ld ($9898),de
        ld hl,gate
        ld de,$9872
        ld bc,gateEnd-gate
        ldir
        ld hl,(fps)
        ld de,1692
        or a
        sbc hl,de
        call $9872
forget: ld hl,($989a)
        ld de,record
        add hl,de
        ld a,(hl)
        or a
        ret nz
        ld hl,($989a)
        ld (hl),0
        ret
current:
        ld hl,$2305
        ld (op1),hl
        ld hl,0
        ld (op1+2),hl
        bcall $42f1
        ret
gate:   in a,(6)
        push af
        dec a
        out (6),a
        call $4000
        pop af
        out (6),a
        ret
gateEnd:
        defs $8000-$,$ff
        incbin "build/mp/adapter.bin"
