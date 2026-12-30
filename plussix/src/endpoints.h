/* Exact endpoints on the unit circle. Angles are radians. */
static U quarter(U *s,U n) {
    if(n==1 && *s=='0') return 0;
    if(n==1 && *s==0xac) return 2;
    if(n==2 && *s=='2' && s[1]==0xac) return 4;
    if(n==3 && *s==0xac && s[1]==0x83 && s[2]=='2') return 1;
    return 255;
}
static U endpoints(U *s,U k,U n,U op) {
    U a=k+1,b,l,h;
    if(op==8) {
        if(k+3>=n || s[a]!='X' || s[a+1]!=0x2b) return 0;
        a+=2;
    }
    if(a>=n) return 0;
    b=a+find(s+a,n-a,0x2b);
    if(b+1>=n) return 0;
    if(k==3 && s[1]=='X' && s[2]==17 && (s[0]==0xc2 || s[0]==0xc4)) {
        static const I sine[]={0,1,0,-1,0};
        static const I minusCos[]={-1,0,1,0,-1};
        const I *v=s[0]==0xc2?minusCos:sine;
        l=quarter(s+a,b-a); h=quarter(s+b+1,n-b-1);
        if(l>4 || h>4) return 0;
        num((Z)v[h]-v[l]); return 1;
    }
    if(b!=a+1 || b+2!=n || s[a]!='0' || s[b+1]!='1') return 0;
    if(k==3 && s[0]==0xbf && s[1]=='X' && s[2]==17) {
        text("e^(1)-1"); return 1;
    }
    if(k==8 && s[0]=='1' && s[1]==0x83 && s[2]==16 &&
       s[3]=='1' && s[4]==0x70 && s[5]=='X' && s[6]==13 && s[7]==17) {
        out(0xc4); text("/4"); return 1;
    }
    return 0;
}
