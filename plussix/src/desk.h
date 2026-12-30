typedef unsigned char U;
typedef signed char I;
#define CAP 128
typedef struct { U n, t[CAP]; } Line;
typedef struct {
    U mode;
    Line fn;
} Book;
typedef struct {
    Book book;
    Line edit;
    U cursor, age, length, split, answer[128];
    U command, status, pan, argument;
    U equation[110], size;
    U *snap;
    U returned;
    U *frame;
    int xoff,yoff,wide;
    U fine;
} Desk;
#ifdef __SDCC
extern __at (0x98a0) Desk activeDesk;
#else
Desk activeDesk;
#endif
#define desk (&activeDesk)
#define MODE (*(volatile U *)0x9b8f)
typedef char fits[(sizeof(Desk)<=720 && sizeof(Book)==130) ? 1 : -1];
