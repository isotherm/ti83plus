/* All math uses a clipped 96 by 56 viewport. y is the top of the
 * seven-row font cell. The mathematical axis is y+3. */
#include "viewport.h"
#include "names.h"
static const char *callName(U code) {
    static const char *const names[]={
        "expand(","factor(","solve(","divide(","value(","define(","F(",
        "d(","\x08(","defInt(","limit(","taylor(","partial(",
        "plot(","plotD(","tangent(","shift(","slope(",
        "det(","inv(","linear(","prod(","quot(","deSol(","mirror(","even("
    };
    U id=shortCode(code),c=lowerLetter(code);
    if(id) return names[id-1];
    if(c) {
        static const char letters[]="a\0b\0c\0d\0e\0f\0g\0h\0i\0j\0k\0l\0m\0n\0o\0p\0q\0r\0s\0t\0u\0v\0w\0x\0y\0z\0";
        return letters+2*(c-'a');
    }
    return code>=0xdb && code<=0xf4?names[code-0xdb]:"?(";
}
static U isCall(Record *r) { return r->in>=2 && r->t[0]==0xbb; }
/* y=0 is a measuring pass. Draw radical roofs across the radicand,
 * and move a complete literal exponent above its base. */
static int span(U *s,U n,int x,U y) {
    int origin=x,start[3];
    U i,up=0,roots=0,depth=0,level[3],roof[3];
    for(i=0;i<n;i++) {
        U c=s[i];
        if(y && !measuring && REQUEST==6 && x>=96) break;
        const char *name=word(c);
        if(c==0xbb && i+1<n) name=callName(s[++i]);
        /* A single level of exponents fits Home. Keep parentheses
         * when the argument itself needs another level of layout. */
        if(c==0xbf) {
            U j=i+1;
            while(j<n && (letter(s[j]) || (s[j]>='0' && s[j]<='9') ||
                          s[j]==0xb0 || s[j]==0x70 || s[j]==0x71)) ++j;
            if(j>i+1 && j<n && s[j]==17) {
                x+=letterAt('e',x,y);
                while(++i<j) x+=powerAt(character(s[i]),x,y);
                up=0;
                continue;
            }
        }
        if(c==0xf0 && i+1<n && s[i+1]>='0' && s[i+1]<='9') { up=1; continue; }
        if(c<'0'||c>'9') up=0;
        if(c==13) up=1;
        if(c==0xbc) {
            U j=i+1,h=1,d=1;
            if(roots==3) return 96;
            /* Reserve two pixels per nested bar and clear superscripts. */
            while(j<n && d) {
                U t=s[j++];
                if(t==0xbc || t==16 || word(t)) ++d;
                if(t==17) --d;
                if(t==0xbc && h<5) h+=2;
                if((t==13 || t==0xf0 || t==0xbf) && h<3) h=3;
            }
            if(y) {
                if(h>y) h=1;
                bar(x,y+3,2);
                bar(x+1,y+4,2);
                stem(x+3,y-h,y+4);
                bar(x+2,y+5,2);
            }
            roof[roots]=y-h; start[roots]=x+3; level[roots++]=++depth;
            x+=5;
            continue;
        } else if(c==16 || (name && c!=0x72)) ++depth;
        else if(c==17 && depth) {
            if(roots && depth==level[roots-1]) {
                --depth; --roots;
                if(y) bar(start[roots],roof[roots],x-start[roots]);
                continue;
            }
            --depth;
        }
        if(c==0x70 || c==0x71) ++x;
        if(name) {
            while(*name) x+=letterAt(*name++,x,y);
        } else if(up) x+=powerAt(character(c),x,y);
        else x+=letterAt(c==6?0xc1:character(c),x,y);

        if(s[i]==13) up=0;
    }
    while(y && roots) { --roots; bar(start[roots],roof[roots],x-start[roots]); }
    return x-origin;
}
/* Measure denominator ascent in its own coordinate system so the
 * tallest exponent or radical clears the bar, even in later terms. */
static int denominator(U *s,U n,U *rise) {
    U m=measuring,lo=firstRow,hi=pastRow;
    int width;
    measuring=1; firstRow=16;
    width=span(s,n,0,16);
    *rise=16-firstRow;
    firstRow=lo; pastRow=hi; measuring=m;
    return width;
}
/* A top-level sum is a sequence of terms. Each term can carry its own
 * fraction. Parentheses and function arguments protect internal signs. */
static int formula(U *s,U n,int x,U y) {
    /* One baseline for the whole sum, even across a fraction. */
    U i=0,a,b,depth,line=y,rise;
    int top,bottom,w,origin=x;
    while(i<n) {
        if(s[i]==0x6a || s[i]==0x2b) {
            x+=letterAt(character(s[i++]),x,line);
            continue;
        }
        a=i; depth=b=0;
        do {
            U t=s[i];
            if(t==0xbb && i+1<n) { if(!lowerLetter(s[++i])) ++depth; }
            else if(t==16 || t==0xbc || (t!=0x72 && word(t))) ++depth;
            if(t==17 && depth) --depth;
            if(!depth && t==0x83) { if(b) return span(s,n,origin,y); b=i; }
            ++i;
        } while(i<n && (depth || (s[i]!=0x70 && s[i]!=0x71 && s[i]!=0x6a && s[i]!=0x2b)));
        if(!b || b+1==i) {
            w=span(s+a,i-a,x,line);

            x+=w;
        } else {
            if(s[a]==0x70 || s[a]==0x71) {
                x+=span(s+a,1,x,line); ++a;
            }
            top=span(s+a,b-a,0,0);
            bottom=denominator(s+b+1,i-b-1,&rise);
            w=(top>bottom?top:bottom)+2;

            if(y) {
                span(s+a,b-a,x+(w-top)/2,y-4);
                bar(x,y+3,w);
                span(s+b+1,i-b-1,x+(w-bottom)/2,
                     y+4+rise);
            }
            x+=w;
        }
    }
    return x-origin;
}
/* Locate literal integration bounds without confusing the commas of
 * an inner function for the outer argument list. */
static U limits(Record *r,U *low,U *high,U *end) {
    U i=2,depth=0,*t=r->t;
    if(!isCall(r) || (t[1]!=0x6d && t[1]!=0xe3)) return 0;
    for(;i<r->in;i++) {
        U c=t[i];
        if(c==0xbb || c==0x72) return 0;
        if(c==16 || c==0xbc || word(c)) ++depth;
        if(c==17) { if(!depth) return 0; --depth; }
        if(!depth && c==0x2b) break;
    }
    if(i+6>=r->in || t[i+1]!='X' || t[i+2]!=0x2b) return 0;
    *low=i+3;
    for(i=*low;i<r->in && t[i]>='0' && t[i]<='9';i++);
    if(i==*low || i>=r->in || t[i]!=0x2b) return 0;
    *high=++i;
    if(i<r->in && t[i]==0xac) ++i;
    else for(;i<r->in && t[i]>='0' && t[i]<='9';i++);
    *end=i;
    return i>*high && i<r->in && t[i]==17;
}
/* A complete first derivative can be set as a stacked d/dv.
 * Keep the call notation when it is embedded in a longer equation. */
static U derivativeInput(Record *r) {
    U *s=r->t,n=r->in,i,depth=0;
    if(n<6 || s[0]!=0xbb || s[1]!=0x63 || s[n-3]!=0x2b ||
       !letter(s[n-2]) || s[n-1]!=17) return 0;
    for(i=2;i<n-3;i++) {
        U t=s[i];
        if(t==0xbb || t==0x2b) return 0;
        if(t==16 || t==0xbc || (t!=0x72 && word(t))) ++depth;
        if(t==17 && !depth--) return 0;
    }
    return !depth;
}
