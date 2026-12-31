"""Recreate private entry snapshots in the ignored cache, without ROM images."""
import json,os,subprocess
from pathlib import Path
from image import cache
root=Path('ti84plus')
emu=Path('.cache/tilem-2.0/emu')
subprocess.run(['cc','-O3','-I',emu,root/'caller.c',emu/'libtilemcore.a','-lm','-Wl,--wrap=time','-o',cache/'caller'],check=True)
prefix='29 0 29 f 37 4 4 4 4 4 4 9 1 36 37 f '
# Scan codes start at 1. A zero leaves the calculator idle for 1.5 seconds.
runs={
 'manual':'20 3 4 9 9 0 1 3 9 3 4 9 22 1a 9 0 f',
 'catalog':'27 1 9 0 9 0 36 21 0 a 0 9 0 f 36 21 a 0 9 2 1a 9 0',
 'sequence':'37 1 1 1 3 3 3 9 36 37 35 1 22 9 1 1 1 1 1 1',
 'table':'36 31 1 4 3 2 1 9 f 36 37 35 28 9 36 31 3 1 1 4 2 9',
 'forms':'20 9 22 9 1a 9 3 4 4 4 30 0a 36 22 0a 22 30 0a 9 2 1 1 12 9',
 'plot':'20 9 22 9 1a 9 3 2 1 4 9 36 37 36 35 9 9 1 9 1 9 1 9 4 4 9',
 'group':'36 0a 1c 9',
 'window':'34 22 0d 21 9 1a f 22 0a 9 1a f 36 37 35 28 0a 31 0 1a 2 38 9',
 'scale':'33 4 9 0',
 'history':'22 0a 1a 9 12 0c 1a 9 22 0d 12 9 4 4 4 1 2 3 9',
 'tip':'36 29 29 22 36 29 29 1a',
 'program':'1f 3 3 9 2f 9 22 0a 12 9 36 37 1f 9 9',
 'finance':'27 9 9 22 1a 9 21 9 22 1a 21 9 21 9 30 9 9 36 37',
}
# ZoomStd, ZDecimal, Zoom In/Out, Line(2,3,6,3), ZoomFit, TVM, nDeriv,
# and a list -> matrix -> list conversion.
tokens=['86','8e','89','8a','9c322b332b362b3311','bb65',
 '313204632b3f31323004632d3fbb20','313204632b3f31323004632d3fbb24',
 '25582b582b3211','08312b3209045d003fbb3a5d002b5c00113fbb395c002b5d0111']
runs={k:(prefix+v).split() for k,v in runs.items()}
runs['classicmenu']=(prefix.replace('4 9','4 3 9')+'22 0a 12 9 12 9 4 4 27 f').split()
runs['graphcontrol']=(prefix+'1f 3 3 9 2f 9 1f 3 9 9 36 37 1f 9 9 0 0 1 4 3 2 9 0').split()
runs['graphinput']=runs['graphcontrol']
runs['catalogY']=runs['catalog'][:30]+'35 0 36 21 0 a 0 9 0 2 28 9 0'.split()
runs['catalogClassic']=runs['classicmenu'][:17]+runs['catalog'][16:35]+'1a 15 9 0'.split()
statement='35 28 9 36 37 1f 3 3 9 2f 9 1f 3 9 9 36 37 1f 9 9 0 0 32 '
runs['digits']=(prefix+statement+'3 22 1a 2 3 9 0 1 3 9 0').split()
runs['zoom']=(prefix+statement+'0 1 3 3 33 9 0 1 3 4 2 9 1 3 9 0 1 9 0').split()
runs.update(basic=['programs',*tokens],context=['contexts'])
results={}
for label,args in runs.items():
    env=os.environ.copy()
    for name in ('TI_GRAPH_INPUT','TI_SKEW','TI_CATALOG','TI_MANUAL','TI_LISTS','TI_TIP'):
        env.pop(name,None)
    env['TI_CAPTURE']=str(cache/('entry-'+label))
    if label in ('graphcontrol','graphinput'):env['TI_GRAPH_INPUT']='1' if label=='graphcontrol' else '2'
    if label.startswith('catalog'):
        from appscan import install
        install()
        env['TI_CATALOG']='1'
    if label=='manual':env['TI_MANUAL']='1'
    if label=='tip':env['TI_TIP']='1'
    if label=='forms':env['TI_LISTS']='1'
    image=cache/('ctlg.bin' if label.startswith('catalog') else 'model4.bin')
    with image.open('rb') as rom:
        proc=subprocess.run([cache/'caller',*args],stdin=rom,env=env,capture_output=True,text=True)
    (cache/(label+'.detail.log')).write_text(proc.stderr)
    proc.check_returncode()
    log=proc.stderr.splitlines()
    if label=='basic':
        ends=[s.split() for s in log if s.startswith('program ')]
        assert len(ends)==len(tokens) and all(v[3]=='9D8D' and v[5]=='FF00' for v in ends)
        assert [e[-1] for e in ends[6:]]==['808110000000000000','808212000000000000','008010000000000000','015D01000000000000']
        graph=[s.split() for s in log if s.startswith('graph ')]
        assert [row[2][:10] for row in graph[:4]]==['C081100000','C080470000','C080250000','C081400000']
        assert graph[4][3:]==['FF','FF'] and graph[0][3:]==['00','00']
    if label=='forms':
        def seq(start):return b'\3\0'+b''.join(bytes([0,128,n*16])+bytes(6) for n in range(start,start+3))
        assert bytes.fromhex(log[-1]).startswith(seq(1)+seq(2))
    if label=='table':
        assert all(any(x.startswith('key '+str(i)+' ') and 'X='+v in x for x in log) for i,v in [(18,'0'),(19,'1'),(20,'0')])
    if label=='program':assert any('PROGRAM:A' in l and ':1+3' in l for l in log)
    if label=='window':assert any('Xmin=1/0' in l and l.startswith('key 22 1A 48') for l in log)
    if label=='finance':assert any('PV=120' in l and '120' in l.split('FV=')[-1] for l in log if 'FV=' in l)
    if label=='group':assert any('GROUP' in l and 'Name=' in l for l in log)
    rows=[s.split() for s in proc.stdout.splitlines()]
    assert all(len(r)==20 for r in rows)
    visits=[s.split() for s in log if s.startswith('visit ')]
    assert len(visits)==len(rows),(label,len(visits),len(rows))
    effects=[s.split() for s in log if s.startswith('effect ')]
    for row,event in zip(rows,effects,strict=True):
        assert row[0]=='ok' and row[1:3]==event[1:3]
        row.extend(event[3:])
    if label in ('graphcontrol','graphinput'):
        gates=[l.split() for l in log if l.startswith('Graph input ')]
        assert [r[2] for r in gates][:5]==['34','35','36','37','38']
        assert all(r[4]=='FFE5' for r in gates)
        assert [r[5] for r in gates][:5]==(['00']*5 if label=='graphcontrol' else ['00']*2+['04']*3)
        assert len(rows)==(0 if label=='graphcontrol' else 4)
    if label in ('digits','zoom','manual'):
        assert any(l.startswith('exact ') for l in log)
        if label=='manual':
            assert any(l.startswith('key 30 ') and 'm:12' in l for l in log)
            # LCD rows 0-6, left five bytes. The fitted equation now starts Y=12X.
            assert 'slope 01FF000000A1B3A01A3BAF3DA022A041BB4E3BB14FB7A0288A4111A0B8B301FF000000' in log
            assert [l for l in log if l.startswith(('smart 29 ','smart 31 '))]==[
                'smart 29 4ECF 00 00','smart 29 4ED3 04 00','smart 31 66A4 04 1E','smart 31 66A8 00 1E']
        else:
            env.pop('TI_CAPTURE')
            env['TI_SKEW']='1'
            with image.open('rb') as rom:
                bad=subprocess.run([cache/'caller',*args],stdin=rom,env=env,capture_output=True,text=True)
            (cache/(label+'.skew.log')).write_text(bad.stderr)
            bad.check_returncode()
            assert [r.split()[1] for r in bad.stdout.splitlines() if r.startswith('diff ')]==['5215']
    if label=='catalog':
        # The right-aligned result of abs(2) is a single digit 2 on LCD rows 9-15.
        assert 'result '+'00'*9+'3844040810207C'+'00'*48 in log
    if label=='catalogY':
        # Y1 contains X between the two vertical bars of the MathPrint template.
        assert 'Y1 3E22223E22222221423E20822221423E22223E2222000000' in log
    if label=='catalogClassic':
        assert any(l.startswith('key 39 09 40 abs(2)') and l.rstrip().endswith('2.') for l in log)
        assert [r[1] for r in rows if r[1] in ('53F8','53FE')]==['53F8']
    if label in ('catalog','catalogY'):
        assert ('display 40 2CEC 0100' if label=='catalog' else 'display 49 310C 0100') in log
        assert 'abs token before $5395' in log
        assert [(r[1],r[3]) for r in rows if r[1] in ('53F8','53FE')]==[('53F8','295BAD'),('53FE','295C03')]
    results[label]=rows
    print(label,len(rows),[r[1] for r in rows if r[0]!='ok'],flush=True)
(cache/'callers.json').write_text(json.dumps(results,indent=1))
