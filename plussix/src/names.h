/* Only these BB suffixes decode to the ROM's placeholder on both
 * supported systems. Never borrow the punctuation or subscript glyphs. */
static const U shortNames[]={0x5c,0x5d,0x5e,0x5f,0x60,0x61,0x62,0x63,0x6d,0x7e,0xaa,0xef,0xbb};
static U shortCode(U c) {
    U i;
    for(i=0;i<sizeof(shortNames);i++) if(shortNames[i]==c) return i+1;
    return 0;
}
static U lowerLetter(U c) {
    return c>=0xb0 && c<=0xca && c!=0xbb?'a'+c-0xb0-(c>0xbb):0;
}
