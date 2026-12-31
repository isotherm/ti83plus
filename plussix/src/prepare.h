static U integer(U *t,U *p) {
    U i,n=0;
    if(!p || p[1]<128 || p[1]>141) return 0;
    if(p[0]&128) t[n++]=0xb0;
    for(i=0;i<14;i++) {
        U d=p[2+i/2];
        d=i&1?d&15:d>>4;
        if(i<=p[1]-128) t[n++]='0'+d;
        else if(d) return 0;
    }
    return n;
}
static Record *stored(Journal *j,U name,U *real) {
    Record *r=(Record*)bindings(j,name);
    if(r) {
        if(real && same(real,VALUE(r)+r->out)) return r;
        /* An external edit must not resurrect a previous assignment. */
        VALUE(r)[r->out]=255; /* impossible real type */
        return 0;
    }
    r=seek(j,1,name);
    return r && real && same(real,VALUE(r)+r->out)?r:0;
}
#include "names.h"
/* Graph and advanced functions use complete native lower-case spellings.
 * Decode only outside strings and require the opening parenthesis. */
static U nameAt(U *s,U n,U *width) {
    static const char *const names[]={"plot","plotD","tangent","shift","slope",
        "det","inv","linear","prod","quot","deSol","mirror","even","d","solve"};
    U i,j,c;
    if(n<2 || *s!=0xbb) return 0;
    c=shortCode(s[1]);
    if(c) { *width=2; return c; }
    if(!lowerLetter(s[1])) return 0;
    for(i=0;i<15;i++) {
        const char *p=names[i];
        j=0;
        while(j<n && *p) {
            c=s[j++];
            if(c==0xbb && j<n) c=lowerLetter(s[j++]);
            if(c!=*p) break;
            ++p;
        }
        if(!*p && j<n && s[j]==16) { *width=j+1; return i==13?8:i==14?3:14+i; }
    }
    return 0;
}
/* Only explicit Ans(n) bypasses the current native value. For a symbolic
 * answer the OS has no corresponding real, so use the last expression. */
U prepareLine(void) {
    Journal *j=journal();
    U *p,*t,*real,n,i,k,pos=0,cmd,formal=0,indexed=0,need=0,root=0,rewrite=0;
    Record *r;
    if(!j) return 0;
    cmd=j->pending; j->pending=0;
    j->original=j->prepared=j->destination=j->handled=0;
    scratch(j,0);
    p=submission();
    if(!p || p[1] || !*p || *p>MAXLINE) return cmd?1:0;
    n=j->original=*p; p+=2;
    for(i=0;i<n;i++) {
        if(p[i]==0x2a) return 0;
        if(p[i]==0xbb) {
            if(nameAt(p+i,n-i,&k)) { cmd=30; i+=k-1; }
            else ++i;
        }
    }
    for(i=0;i<n;i++) {
        if(cmd==30 && nameAt(p+i,n-i,&k)) { i+=k-1; continue; }
        if(!supported(p[i]) && !(cmd==30 && (p[i]==0x6a || p[i]==0x5b || p[i]==6 || p[i]==7 || p[i]==0x2c))) return cmd?1:0;
        if(p[i]==0xbc && !cmd && MODE!=2) root=need=1;
        /* A purely formal line is already a usable token stream.
         * Defer F, bindings and all stores to the expansion pass. */
        if(!cmd && MODE!=2 && letter(p[i]) && !need &&
           !(p[i]=='F' && j->fnLength) && !bindings(j,p[i]) && !readReal(p[i])) {
            formal=1;
            continue;
        }
        /* Calls can read # directly unless an argument needs substitution. */
        if(p[i]==0x72 || (!cmd && p[i]==4) ||
           (letter(p[i]) && (!cmd || cmd==7 || (p[i]!='X' && bindings(j,p[i]))))) need=1;
    }
    if(!cmd && MODE==2) return 0;
    if(!need) { j->handled=formal?1:cmd; return j->handled; }
    formal=0;
    if(!scratch(j,130)) {
        for(i=0;i<n;i++) if(p[i]==0x72) return 1;
        return cmd?1:0;
    }
    p=submission()+2; t=END(j)+2;
    if(!cmd && n>2 && p[n-2]==4 && letter(p[n-1])) {
        j->destination=p[n-1]; n-=2;
    }
    /* A native F retains its implicit-multiplication semantics. Only
     * intercept a complete call when a definition is actually present. */
    if(!cmd && !j->destination && j->fnLength && n>3 && p[0]=='F' &&
       p[1]==16 && p[n-1]==17 && !readReal('F')) {
        U depth=1;
        for(i=2;i<n-1 && depth;i++) {
            if(p[i]==16 || p[i]==0xbc) ++depth;
            if(p[i]==17) --depth;
        }
        if(depth==1) { cmd=7; p+=2; n-=3; }
    }
    for(i=0;i<n;i++) {
        U c=p[i];
        if(pos>=MAXLINE) goto fail;
        if(cmd==30 && c==0xbb) {
            if(!nameAt(p+i,n-i,&k) || pos+k>MAXLINE) goto fail;
            while(k--) t[pos++]=p[i++];
            --i; continue;
        }
        if(c!=0x72 && (!letter(c) || (cmd && cmd!=7 && (c=='X' || !bindings(j,c))))) { t[pos++]=c; continue; }
        r=0; real=0;
        if(c==0x72) {
            U age=1;
            rewrite=1;
            if(i+1<n && p[i+1]==16) {
                indexed=1; i+=2;
                if(i>=n || p[i]<'1' || p[i]>'9') goto fail;
                age=p[i]-'0'; ++i;
                if(i<n && p[i]>='0' && p[i]<='9') age=age*10+p[i++]-'0';
                if(i>=n || p[i]!=17) goto fail;
                r=record(j,age);
                if(!r || !r->out || r->kind==MESSAGE) goto fail;
            } else {
                r=j->fingerprint[0]==254?0:record(j,1);
                while(r && r->kind==MESSAGE) r=record(j,++age);
                if(!r || (!ISFORMAL(r->kind) && r->kind!=SOLUTION)) {
                    real=readReal(c);
                    if(!r || !real || r->kind==APPROX || !same(real,j->fingerprint)) r=0;
                }
            }
            if(r && (ISFORMAL(r->kind) || r->kind==SOLUTION)) {
                if(!cmd && !pos && !j->destination && i+1==n) {
                    for(k=0;k<r->out;k++) t[k]=VALUE(r)[k];
                    END(j)[0]=j->prepared=r->out;
                    END(j)[1]=0;
                    j->handled=28;
                    return 1;
                }
                if(r->kind==SOLUTION) goto fail;
                formal=1;
            }
        } else {
            real=readReal(c);
            r=stored(j,c,real);
            if(!real) { formal=1; t[pos++]=c; continue; }
            if(r && (r->kind&128)) formal=1;
        }
        t[pos++]=16;
        if(r) {
            if(!r->out || pos+r->out>=MAXLINE) goto fail;
            for(k=0;k<r->out;k++) t[pos++]=VALUE(r)[k];
        } else {
            if(pos>111 || !(k=integer(t+pos,real))) goto fail;
            pos+=k;
        }
        t[pos++]=17;
    }
    if(j->destination && rewrite && (formal || indexed)) {
        /* A bare TI Ans can be an older real. Let the native parser
         * store the projection of the selected expression instead. */
        U old=j->original;
        if(pos>MAXLINE-2) goto fail;
        if(pos+2>old && !insert(p+old,pos+2-old)) goto fail;
        if(pos+2<old) erase(p+pos+2,old-pos-2);
        j=journal(); p=submission();
        if(!j || !p) return 1;
        t=END(j)+2;
        p[0]=j->original=pos+2;
        for(i=0;i<pos;i++) p[2+i]=t[i];
        p[2+pos]=4; p[3+pos]=j->destination;
    }
    END(j)[0]=j->prepared=pos; END(j)[1]=0;
    if(!cmd && ((root && !formal && !indexed && !rewrite) ||
       (j->destination && (formal || indexed || root)))) {
        j->handled=29; return 0;
    }
    if(root) formal=1;
    if(cmd || formal || indexed) {
        j->handled=cmd?cmd:formal?1:27;
        return 1;
    }
    return 0;
fail:
    j->destination=0;
    scratch(j,0);
    if(cmd || formal || indexed) { j->handled=255; return 1; }
    return 0;
}
