#define CALC_BANK
#include "polynomial.h"
#include "calculus.h"
#include "methods.h"
U entry(void *scratch) {
    Arena *w=scratch;
    U op=desk->command,n=desk->edit.n,*s=desk->edit.t;
    desk->length=desk->split=desk->status=0;
    if(!n || n>CAP) return 0;
    if(methods(w,s,n,op) && !desk->status) return 1;
    if(desk->status) return 0;
    desk->length=0;
    if(calculus(w,s,n,op) && !desk->status) return 1;
    desk->length=0;
    return 0;
}
