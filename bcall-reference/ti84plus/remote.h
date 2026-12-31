// Start a remote-key packet only after the app is waiting for input.
static int remote_key(TilemCalc*c,unsigned id,unsigned code){
 unsigned char data[]={id,0x87,code&255,code>>8};
 unsigned sent=0,n=0;
 c->linkport.linkemu=TILEM_LINK_EMULATOR_GRAY;
 tilem_linkport_graylink_reset(c);
 step++;
 printf("K %02X87%02X%02X %u\n",id,code&255,code>>8,step);
 for(int i=0;i<2000000 && n<8;i++){
  int v=tilem_linkport_graylink_get_byte(c);
  if(v>=0){printf("B %02X\n",v);n++;}
  if(sent<4 && tilem_linkport_graylink_ready(c) &&
    !tilem_linkport_graylink_send_byte(c,data[sent]))sent++;
  tilem_z80_run(c,8,NULL);
  if(n==8 && !c->linkport.graylinkoutbits)break;
 }
 printf("F %u %u %04X %02X\n",sent,n,R(pc),M(0x8a0f));
 run(c,400000);
 return n;
}
static int geo,started;
static void geo_peer(TilemCalc*c,unsigned page,unsigned pc){
 static unsigned sent=0,n=0;
 static byte data[]={0x73,0x87,0x05,0x00};
 if(!started && page==top && pc==0x5213){
  c->linkport.linkemu=TILEM_LINK_EMULATOR_GRAY;
  tilem_linkport_graylink_reset(c);
  data[2]=geo;
  printf("K 7387%02X00 %u\n",geo,step);
  started=1;
 }
 if(!started || n>=8)return;
 int v=tilem_linkport_graylink_get_byte(c);
 if(v>=0){printf("B %02X\n",v);n++;}
 if(sent<4 && tilem_linkport_graylink_ready(c) &&
    !tilem_linkport_graylink_send_byte(c,data[sent]))sent++;
}
