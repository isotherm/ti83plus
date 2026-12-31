;The following additional modifications must be made to ti83plus.inc
;in order for it to be compatible with Assembly Studio / CZ80:
;* add parentheses to two occurences of *2 (no order of operations)
;* comment out macros (no support for macro/.endm directive)

#include "ti83plus.inc"

#define function(mod) .module mod\mod
#define bcall rst 28h\.dw
#define bjump call brt_jump0\.dw
#define AppOnErr(handaddr) ld hl,handaddr\ call APP_PUSH_ERRORH
#define AppOffErr call APP_POP_ERRORH

.plugin intelhex
.org	$4000
.db	$80,$0F,$00,$00,$00,$00		;Program Length	(N/A for unsigned apps)
#ifdef	DEV_ID
.db	$80,$13,DEV_ID >> 16,(DEV_ID & 0xFF00) >> 8,(DEV_ID & 0xFF)
#else
.db	$80,$12,$01,$04			;Program Type	(Shareware, TI-83Plus)
#endif
.db	$80,$21,$01				;App ID		(1)
.db	$80,$31,$01				;App Build		(1)
.db	$80,$48
AppNameStr:
.db	APP_NAME				;App Name		(8 letters)
.db 	$80,$81,$01				;App Pages		(1)
.db	$80,$90				;Splash screen	(none)
#ifdef FAST_SE
.db	$80,$A1,$01				;Hardware level	(Silver Edition)
#endif
.db   $03,$26,$09,$04,$04,$6F		;Date stamp		(N/A, 5/12/1999)
.db	$1B,$80,$02,$0D,$40,$A1,$6B,$99,$F6,$59,$BC,$67
.db	$F5,$85,$9C,$09,$6C,$0F,$B4,$03,$9B,$C9,$03,$32
.db	$2C,$E0,$03,$20,$E3,$2C,$F4,$2D,$73,$B4,$27,$C4
.db	$A0,$72,$54,$B9,$EA,$7C,$3B,$AA,$16,$F6,$77,$83
.db	$7A,$EE,$1A,$D4,$42,$4C,$6B,$8B,$13,$1F,$BB,$93
.db	$8B,$FC,$19,$1C,$3C,$EC,$4D,$E5,$75
.db	$80,$7F,$00,$00,$00,$00		;Image Length	(N/A, 0)
.pad	$4080
