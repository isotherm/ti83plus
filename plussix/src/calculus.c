#define CALC_BANK
#include "polynomial.h"
#include "calculus.h"
#include "methods.h"
#include "linked_functions.h"
#ifdef __SDCC
#include "curve.h"
#include "links.h"
#endif
U entry(void *scratch) {
    Arena *w=scratch;
    U op=desk->command,n=desk->edit.n,*s=desk->edit.t;
    desk->length=desk->split=desk->status=0;
#ifdef __SDCC
    if(op==0x9f) return restoreSources();
    if(op==0x90) return compileSources(scratch);
#endif
    if(!n || n>CAP) return 0;
    if(op==0x95 || op==0x96) return linkedFunction(w,s,n,op-0x90);
    if(methods(w,s,n,op) && !desk->status) return 1;
    if(desk->status) return 0;
    desk->length=0;
    if(calculus(w,s,n,op) && !desk->status) return 1;
    desk->length=0;
    return 0;
}
