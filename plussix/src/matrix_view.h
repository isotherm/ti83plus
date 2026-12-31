/* The history value is a TI matrix literal. Compute column widths
 * once per pass. Rows with fractions need eight extra pixels. */
static int matrixView(U *s,U n,int x,U y) {
    U width[4]={0,0,0,0},height[4],i=1,j,k,row=0,cols=0,h=0;
    int origin=x,end,w;
    while(i<n && s[i]==6 && row<4) {
        ++i;
        height[row]=7;
        for(j=0;j<4;j++) {
            k=i;
            while(i<n && s[i]!=7 && s[i]!=0x2b) {
                if(s[i]==0x83) height[row]=15;
                ++i;
            }
            if(i==n || i==k) return 0;
            w=formula(s+k,i-k,0,0);
            if(w>width[j]) width[j]=w;
            if(s[i++]==7) break;
        }
        if(j==4 || (row && cols!=j+1)) return 0;
        cols=j+1;
        h+=height[row++]+1;
    }
    if(!row || i+1!=n || s[i]!=7) return 0;
    /* Keep room for the input. Tall inverses use the linear form. */
    if(h>47) return span(s,n,x,y);
    end=x+2;
    for(j=0;j<cols;j++) end+=width[j]+4;
    stem(x,y,y+h); stem(end,y,y+h);
    bar(x,y,3); bar(x,y+h,3); bar(end-2,y,3); bar(end-2,y+h,3);
    i=1;
    for(k=0;k<row;k++) {
        ++i;
        x=origin+3;
        for(j=0;j<cols;j++) {
            U first=i;
            while(s[i]!=7 && s[i]!=0x2b) ++i;
            w=formula(s+first,i-first,0,0);
            formula(s+first,i-first,x+width[j]-w,y+1+(height[k]-7)/2);
            x+=width[j]+4;
            ++i;
        }
        y+=height[k]+1;
    }
    return end-origin+1;
}

/* A two-row integer argument leaves room even for a two-row inverse
 * with fractions. Larger inputs keep their editable bracket notation. */
static int matrixInput(U *s,U n,int x,U y) {
    U i,start,rows=0;
    int w,left;
    if(n<9 || s[n-1]!=17) return 0;
    for(start=0;start<n && s[start]!=6;start++);
    if(!start || start+4>=n || s[start-1]!=16) return 0;
    for(i=start+1;i<n;i++) {
        if(s[i]==6) ++rows;
        if(s[i]==0x83) return 0;
    }
    if(rows!=2) return 0;
    left=span(s,start,x,y+5);
    w=matrixView(s+start,n-start-1,x+left+1,y);
    if(!w) return 0;
    return left+w+2+letterAt(')',x+left+w+2,y+5);
}
