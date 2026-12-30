static U letter(U c) { return c>='A' && c<='Z'; }
static U *readReal(U name) {
    U *p;
    OP[0]=0; OP[1]=name; OP[2]=OP[3]=0;
    if(name==0x72) {
        __asm
            push ix
            rst 0x28
            .dw 0x4b52
            pop ix
        __endasm;
    }
    p=lookup();
    if(!p || (p[0]&31)) return 0;
    return p;
}
static U same(U *a,U *b) {
    U i;
    for(i=0;i<9;i++) if(a[i]!=b[i]) return 0;
    return 1;
}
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
    U age;
    Record *r=(Record*)FIRST(j);
    for(age=0;age<j->count;age++) {
        if((U*)r+3>END(j) || (U*)r+WIDTHOF(r)>END(j)) break;
        if(r->kind==name)
            return real && same(real,VALUE(r)+r->out)?r:0;
        r=(Record*)((U*)r+WIDTHOF(r));
    }
    return 0;
}
/* Only explicit Ans(n) bypasses the current native value. For a symbolic
 * answer the OS has no corresponding real, so use the last expression. */
U prepareLine(void) {
    Journal *j=journal();
    U *p,*t,*real,n,i,k,pos=0,cmd,formal=0,indexed=0,need=0;
    Record *r;
    if(!j) return 0;
    cmd=j->pending; j->pending=0;
    j->original=j->prepared=j->destination=j->handled=0;
    scratch(j,0);
    p=submission();
    if(!p || p[1] || !*p || *p>MAXLINE) return cmd?1:0;
    n=j->original=*p; p+=2;
    for(i=0;i<n;i++) {
        if(!supported(p[i])) return cmd?1:0;
        if(p[i]==0x72 || (!cmd && (letter(p[i]) || p[i]==4))) need=1;
    }
    /* Let TI evaluate a literal square root and own its real Ans.
     * Only replace the resulting text on successful real evaluation. */
    if(!cmd && MODE!=2 && p[0]==0xbc && n>=2 && n<=6) {
        U last=n-(p[n-1]==17);
        for(i=1;i<last && p[i]>='0' && p[i]<='9';i++);
        if(i==last && last>1 && last<=5) { j->handled=29; return 0; }
    }
    if(!need) { j->handled=cmd; return cmd; }
    if(!scratch(j,130)) {
        for(i=0;i<n;i++) if(p[i]==0x72) return 1;
        return cmd?1:0;
    }
    p=submission()+2; t=END(j)+2;
    if(!cmd && n>2 && p[n-2]==4 && letter(p[n-1])) {
        j->destination=p[n-1]; n-=2;
    }
    for(i=0;i<n;i++) {
        U c=p[i];
        if(pos>=MAXLINE) goto fail;
        if(c!=0x72 && (cmd || !letter(c))) { t[pos++]=c; continue; }
        r=0; real=0;
        if(c==0x72) {
            U age=1;
            if(i+1<n && p[i+1]==16) {
                indexed=1; i+=2;
                if(i>=n || p[i]<'1' || p[i]>'9') goto fail;
                age=p[i]-'0'; ++i;
                if(i<n && p[i]>='0' && p[i]<='9') age=age*10+p[i++]-'0';
                if(i>=n || p[i]!=17) goto fail;
                r=record(j,age);
                if(!r || !r->out) goto fail;
            } else {
                r=record(j,1);
                if(!r || r->kind!=FORMAL) {
                    real=readReal(c);
                    if(!r || !real || r->kind==APPROX || !same(real,j->fingerprint)) r=0;
                }
            }
            if(r && r->kind==FORMAL) {
                if(!cmd && !pos && !j->destination && i+1==n) {
                    for(k=0;k<r->out;k++) t[k]=VALUE(r)[k];
                    END(j)[0]=j->prepared=r->out;
                    END(j)[1]=0;
                    j->handled=28;
                    return 1;
                }
                formal=1;
            }
        } else {
            real=readReal(c);
            if(!real && c=='X' && !j->destination) { formal=1; t[pos++]=c; continue; }
            r=stored(j,c,real);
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
    if((formal || indexed) && j->destination) goto fail;
    END(j)[0]=j->prepared=pos; END(j)[1]=0;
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
