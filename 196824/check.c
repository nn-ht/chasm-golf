/* Copyright (C) 2026 Nunziante Immediata. GNU GPL version 3 only. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include "chasm/cipher.h"
enum {N=59049, MAX=400};
static const int ops[]={4,5,23,39,40,62,68,81};
static const char text[]="Hello, World!";
static int src[MAX],raw[MAX],n,low[243][243],ram[N],updated[N],clockid;
static int tail[127][127][18],moves[MAX+1][MAX+1][9];
static long long total,passed,cyclic;
static int mix(int a,int b){return low[a%243][b%243]+243*low[a/243][b/243];}
static int readAt(int p,int len,int *fill){
    if(updated[p]==clockid)return ram[p];
    if(p<len)return raw[p];
    int i=p-len;
    return fill[i<18?i:12+i%6];
}
static void writeAt(int p,int x){updated[p]=clockid;ram[p]=x;}
static int run(int len){
    int c=99,d=1,a=0,out=0,*fill=tail[raw[len-1]][raw[len-2]];
    if(++clockid==2000000000){memset(updated,0,sizeof updated);clockid=1;}
    writeAt(98,Y[raw[98]-33]);
    int *prev=NULL,pc=0,pd=0,pa=0,po=0;
    for(int k=0;;k++){
        if(k>=1600){
            if(prev&&pc==c&&pd==d&&pa==a&&po==out){
                int j=0;while(j<N&&prev[j]==readAt(j,len,fill))j++;
                if(j==N){cyclic++;free(prev);return 0;}
            }
            if(!(k&(k-1))){
                if(!prev)prev=malloc(N*sizeof(int));
                pc=c;pd=d;pa=a;po=out;
                for(int j=0;j<N;j++)prev[j]=readAt(j,len,fill);
            }
            if(k>=10000000){fprintf(stderr,"unresolved\n");exit(2);}
        }
        int x=readAt(c,len,fill);
        if(x<33||x>126)break;
        switch((x+c)%94){
        case 4:c=readAt(d,len,fill);x=readAt(c,len,fill);if(x<33||x>126)goto fail;break;
        case 5:if(out==13||text[out++]!=(a&255))goto fail;break;
        case 23:a=59048;break;
        case 39:{int b=readAt(d,len,fill);a=b/3+b%3*19683;writeAt(d,a);if(c==d)x=a;break;}
        case 40:d=readAt(d,len,fill);break;
        case 62:a=mix(a,readAt(d,len,fill));writeAt(d,a);if(c==d)x=a;break;
        case 81:free(prev);return out==13;
        }
        if(x<33||x>126)break;
        writeAt(c,Y[x-33]);c=(c+1)%N;d=(d+1)%N;
    }
fail:
    free(prev);return 0;
}
static void dfs(int at,int k){
    if(k>=100){
        total++;
        if(run(k)){
            passed++;
            if(k<n){
                fprintf(stderr,"reducible to %d\n",k);
                for(int i=0;i<k;i++)putchar(raw[i]);
                puts("");exit(1);
            }
        }
    }
    for(int *p=moves[at][k];*p;p++)if(k+n-*p+1>=100){
        raw[k]=src[*p-1];
        dfs(*p,k+1);
    }
}
int main(void){
    while((src[n]=getchar())!=EOF){
        int x=src[n],ok=0;
        for(int i=0;i<8;i++)if((x+n)%94==ops[i])ok=1;
        if(!ok||x<33||x>126||strchr("u(D",x)||++n==MAX)return 2;
    }
    if(src[0]!='b')return 2;
    int tab[3][3]={{1,1,2},{0,0,2},{0,2,1}};
    for(int i=0;i<243;i++)for(int j=0;j<243;j++)
        for(int a=i,b=j,p=1;p<243;p*=3,a/=3,b/=3)low[i][j]+=p*tab[a%3][b%3];
    /* Every allowed first glyph except b writes NUL, halts or
       fails the first translation. For b, check all possible tails. */
    for(int i=33;i<127;i++)for(int j=33;j<127;j++){
        int a=i,b=j;
        for(int h=0;h<36;h++){
            int z=mix(a,b);b=a;a=z;
            if(h<18)tail[i][j][h]=a;
            else if(tail[i][j][h%6+12]!=a)return 2;
        }
    }
    for(int k=2;k<100;k++)for(int i=0;i<8;i++)for(int j=0;j<8;j++){
        int a=33+(ops[i]+188-(k-1)-33)%94,b=33+(ops[j]+188-(k-2)-33)%94;
        for(int z=k;z<=99;z++){int x=mix(a,b);b=a;a=x;}
        if(a>=33&&a<=126&&b>=33&&b<=126)return 2;
    }
    int next[127]={0};
    for(int i=n-1;i>=0;i--){
        next[src[i]]=i+1;
        for(int k=1;k<=i;k++){
            int h=0;
            for(int j=0;j<8;j++){
                int b=33+(ops[j]+376-33-k%94)%94;
                if(next[b])moves[i][k][h++]=next[b];
            }
        }
    }
    raw[0]='b';dfs(1,1);
    printf("%lld candidates, %lld successes, %lld cycles\n",total,passed,cyclic);
    return passed!=1;
}
