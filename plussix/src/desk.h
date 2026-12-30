typedef unsigned char U;
typedef signed char I;
#define CAP 40
#define HISTORY 6
typedef struct { U n, t[CAP]; } Line;
typedef struct {
    U magic[4], mode, count;
    Line history[HISTORY], fn;
    U action, parameter;
} Book;
typedef struct {
    Book book;
    Line edit;
    U cursor, age, length, split, answer[108];
    U command, status, pan, argument;
    U equation[110], size;
} Desk;
#ifdef __SDCC
extern __at (0x98a0) Desk activeDesk;
#else
Desk activeDesk;
#endif
#define desk (&activeDesk)
#define MODE (*(volatile U *)0x9b8f)
typedef char fits[(sizeof(Desk)<=720 && sizeof(Book)==295) ? 1 : -1];
