"""2.53MP Home controls. Run after test.py from the live Makefile."""
from test import check, dim, lcd, session

# MODE, Up six times, choose Classic or MathPrint, leave MODE, clear Home.
classic='37 4 4 4 4 4 4 3 9 1 36 37 f '
mathprint='37 4 4 4 4 4 4 9 1 36 37 f '
# 7, X+1, round trip without a Classic submission, Ans+1, X
toggle='24 9 0 28 a 22 9 0 '+classic+mathprint+'36 11 a 22 9 0 28 9 0'

def modes(log):
    assert [(r[1],r[3]) for r in log if r[0]=='home' and r[2]=='03']==[
        ('19','mp'),('40','classic'),('52','mp')]
    assert [(r[1],r[3]) for r in log if r[0]=='home' and r[2]=='02']==[
        ('22','mp'),('27','mp'),('58','mp'),('61','mp')]

def control(label, expected):
    log=session('without-'+label,toggle,label)
    modes(log)
    writers=[r for r in log if r[0]=='result' and r[2]=='6f36']
    assert [(r[1],r[3][:2]) for r in writers]==expected
    return writers

if __name__=='__main__':
    stale=control('resume',[('22','00'),('27','02'),('58','02'),('61','02')])
    assert stale[2][4]=='0003' and stale[2][7].startswith('587032')
    lcd('without-resume',59,'af9de9b8608d69d4')
    control('clearDone',[('22','00'),('27','02'),('27','15'),
                         ('58','00'),('61','02'),('61','15')])
    lcd('without-clearDone',62,'4ac7a51894e854c0')
    print('Negative controls reproduced stale X+2 and two extra Done writes')
    live=check('toggle',toggle,'00:37 02:587031 00:38 02:58')
    modes(live)
    lcd('toggle',59,'42ad03f630d983e2')
    lcd('toggle',62,'e4ccbe69d6cf8944')

    # The same hook stays installed. Classic submits directly to TI, and
    # TI lookup now finds X after Classic evaluated it. Test CAS with √8.
    mixed=check('mixed','28 a 22 9 0 '+classic+'28 a 22 9 0 '+mathprint+
                '36 11 a 22 9 0 28 a 12 9 0 36 2d 1c 15 9 0',
                '02:587031 00:31 00:32 00:33 02:32bc3211')
    assert [r[3] for r in mixed if r[0]=='home' and r[2]=='02']==['mp','classic','mp','mp','mp']
    assert [r[5] for r in mixed if r[0]=='algebra']==['00','01','01','01']

    # X+1, 2→X, Ans+1, X+3→X, X². Read back X independently of Ans.
    writes=check('stores','28 a 22 9 0 1a 2a 28 9 0 36 11 a 22 9 0 28 a 12 2a 28 9 0 28 2d 9 0',
                 '02:587031 00:32 00:33 00:35 00:3235')
    lines=[r for r in writes if r[0]=='algebra']
    assert lines[1][3].startswith('0300320458') and lines[2][4].startswith('00')
    # A symbolic Ans cannot safely fall through to TI's unrelated real.
    check('unsafe-store','28 a 22 9 0 36 11 2a 28 9 0 22 f 36 11 a 22 9 0',
          '02:587031 02:587032',[30])
    lcd('unsafe-store',31,'c1a550bbfe1f4b75')
    pressure=dim('14 14 14','22')+dim('14 14 14','1a')+dim('12 21 21','12')
    check('pressure-store',pressure+'1a 2a 28 9 0 36 11 a 22 9 0',
          '00:393939 00:393939 00:333030 00:32 00:33')
