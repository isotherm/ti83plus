static U character(U t) {
    switch(t) {
    case 0x2c:return 'i'; case 6:return '['; case 7:return ']'; case 0x29:return ' ';
    case 0x6a:return '='; case 4:return 0x1c;
    case 0x70:return '+'; case 0x71:case 0xb0:return '-';
    case 0x82:return '*'; case 0x83:return '/';
    case 0xf0:return '^'; case 16:return '('; case 17:return ')';
    case 0x3a:return '.'; case 0x2b:return ','; case 13:return '2';
    case 0xac:return 0xc4; case 0xbc:return 0x10;
    default:return t;
    }
}
static const char *word(U t) {
    switch(t) {
    case 0xb2:return "abs(";
    case 0xbf:return "e^(";
    case 0xc2:return "sin(";
    case 0xc4:return "cos(";
    case 0xc7:return "atan(";
    case 0xbe:return "ln(";
    case 0x72:return "Ans";
    default:return 0;
    }
}
