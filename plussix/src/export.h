/* Native function export. Always allocate a new equation after the
 * algebra frame is released. No graph/editor hooks or existing Y slots
 * are taken. Return the Y token, FF for no slot, or zero on failure. */
static U toLine(void);
static U exportGraph(void) {
    U k,i;
    /* Graphable symbolic output uses the same token converter as Ans.
     * A validated native formula already occupies equation[]. */
    if(!desk->size) {
        if(!toLine()) return 0;
        desk->size=desk->edit.n;
    }
    k=advancedBank(0);
    if(!k) return 0;
    if(k>=0x20) return 1; /* The slot service supplied the notice. */
    /* Show the destination and formula without turning a status
     * into a new symbolic Ans. Keep long confirmations on one row. */
    k=k==0x19?'0':'1'+k-0x10;
#ifdef NATIVE_MP
    if(desk->size<=13) {
        desk->split=255;
        desk->length=desk->size+3;
        desk->answer[2]=0x6a;
        for(i=0;i<desk->size;i++) desk->answer[i+3]=desk->equation[i];
#else
    if(desk->length && desk->length<=13) {
        for(i=desk->length;i;i--) desk->answer[i+2]=desk->answer[i-1];
        desk->length+=3;
        desk->answer[2]='=';
#endif
        desk->answer[0]='Y'; desk->answer[1]=k;
    } else {
        static const char saved[]="SAVED Y";
        for(i=0;i<7;i++) desk->answer[i]=saved[i];
        desk->answer[7]=k;
        desk->length=8;
    }
    return 1;
}
