; Diagnostic only, overlays the disposable app's Home handler.
        org $41f4
active  equ $9872
slot    equ active+1
digits  equ slot+1
oscall macro service
        rst $28
        dw service
        endm
        cp 1
        jr z,key
        cp 3
        jr nz,pass
        push hl
        push de
        call release
        pop de
        pop hl
        xor a
        ld (active),a
pass:   cp a
        ret
key:    push bc
        push de
        push hl
        push ix
        ld hl,($86d7)
        push hl
        ld a,(active)
        cp $a3
        jp z,editing
        bit 7,(iy+$34)
        jp nz,yieldKey
        ld a,b
        cp 3
        jr z,recall
        cp $83                  ; divide at an empty prompt
        jp nz,yieldKey
        oscall $4930
        jp nz,yieldKey
        oscall $4933
        jp nz,yieldKey
        ld hl,slot
        ld b,5
reset:  ld (hl),0
        inc hl
        djnz reset
        jr install
; Up on a complete linear ENTRY. Validate the entire line before clearing.
recall: oscall $4933
        jp nz,yieldKey
        ld hl,($96f6)
        ld de,($96f4)
        or a
        sbc hl,de
        ld bc,9
        or a
        sbc hl,bc
        jp nz,yieldKey
        ex de,hl
        ld ix,pattern
        ld de,digits
        ld b,9
read:   ld a,(ix+0)
        cp 4
        jr nc,literal
        ld a,(hl)
        cp '0'
        jp c,yieldKey
        cp '9'+1
        jp nc,yieldKey
        ld (de),a
        inc de
literal:cp (hl)
        jp nz,yieldKey
        inc hl
        inc ix
        djnz read
        oscall $4762
        ld a,1
        ld (slot),a
install:ld a,21
        ld hl,blink
        oscall $4f60
        ld a,$a3
        ld (active),a
        jp paint
editing:
        ld a,b
        cp 5
        jr z,submit
        cp 9
        jr z,cancel
        ld hl,slot
        cp 1
        jr z,right
        cp 2
        jr z,left
        cp 3
        jr z,up
        cp $84
        jr z,up
        cp 4
        jr z,down
        cp $be
        jr z,down
        cp $80
        jr z,plus
        cp 10
        jr z,remove
        sub $8e
        cp 10
        jp nc,consume
        add a,'0'
        jr write
remove: xor a
write:  ld e,(hl)
        ld d,0
        ld hl,digits
        add hl,de
        ld (hl),a
        jp paint
right:  ld a,(hl)
        cp 3
        jp z,paint
        inc (hl)
        jp paint
left:   ld a,(hl)
        or a
        jp z,paint
        dec (hl)
        jp paint
up:     ld (hl),1
        jp paint
down:   ld (hl),2
        jp paint
plus:   ld (hl),3
        jp paint
cancel: call release
        xor a
        ld (active),a
        oscall $4546
        jr yieldKey
submit: ld hl,digits
        ld b,4
check:  ld a,(hl)
        or a
        jp z,paint
        inc hl
        djnz check
        ld ix,pattern
loop:   ld e,(ix+0)
        ld d,0
        ld a,e
        cp 4
        jr nc,insert
        ld hl,digits
        add hl,de
        ld e,(hl)
insert: push ix
        oscall $4909
        pop ix
        inc ix
        ld a,(ix+0)
        cp $ff
        jr nz,loop
        call release
        xor a
        ld (active),a
        ld a,3
        ld ($844b),a
yieldKey:
        cp a
        jp finish
pattern: db 0,$f0,1,$83,$bc,2,$11,$70,3,$ff
release:ld hl,($9b7c)
        ld de,blink
        or a
        sbc hl,de
        ret nz
        ld a,($9b7e)
        cp 21
        ret nz
        oscall $4f69
        ret
; Only suppress TI's cursor on Home. MODE can bypass Home key dispatch.
blink:  db $83
        ld a,($859a)
        cp $40
        ret
paint:  oscall $45be
        oscall $4540
        ld hl,$0b03
        ld de,$0b14
        oscall $4d62
        ld hl,$0d0a
        ld de,$0d11
        oscall $4d62
        ld hl,$0d0a
        ld de,$130a
        oscall $4d62
        ld hl,$1006
        ld a,'v'
        call glyph
        ld hl,$0818
        ld a,'+'
        call glyph
        ld bc,0
next:   push bc
        ld hl,positions
        add hl,bc
        add hl,bc
        ld e,(hl)
        inc hl
        ld d,(hl)
        push de
        ld hl,digits
        add hl,bc
        ld a,(hl)
        or a
        jr nz,show
        ld a,'_'
show:   ex de,hl
        call glyph
        pop hl
        pop bc
        ld a,(slot)
        cp c
        jr nz,skip
        push bc
        ld de,5
        add hl,de
        ld a,h
        add a,5
        ld d,a
        ld e,l
        oscall $4d62
        pop bc
skip:   inc c
        ld a,c
        cp 4
        jr nz,next
consume:ld a,1
        or a
finish: pop hl
        ld ($86d7),hl
        pop ix
        pop hl
        pop de
        pop bc
        ret
returnPC equ $-1
glyph:  ld ($86d7),hl
        oscall $455e
        ret
positions: dw $0406,$000d,$0e0c,$0820
