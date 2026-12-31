"""Short functional descriptions. Source names are only used to select tested families."""
from pathlib import Path
import re
from bisect import bisect_right

def entries(path='tools/purpose.txt'):
    result={}
    for line in Path(path).read_text().splitlines():
        if not line or line.startswith('#'):continue
        k,phrase=line.split(' ',1)
        assert k not in result and phrase.strip(),k
        result[k]=phrase
    return result

descriptions=entries()
research=entries('tools/research-purpose.txt')
contexts=entries('tools/context.txt')
starts=list(contexts)
assert starts==sorted(starts) and starts[0]=='4000'
slot_pattern=re.compile(r'Cpy(O\dTo|To\d)(FPS|ES)(T|\d+)',re.I)
ordinals='top second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth'.split()

def explain(k,label):
    if k in descriptions:return descriptions[k]
    label=label.lstrip('_')
    m=re.fullmatch(r'OP(\d)(To|Ex)OP(\d)',label,re.I)
    if m:
        a,action,b=m.groups()
        return (f'Exchange the full 11-byte contents of OP{a} and OP{b}.' if action.lower()=='ex' else
                f'Copy all 11 bytes of OP{a} into OP{b}, leaving OP{a} intact.')
    m=re.fullmatch(r'OP(\d)Set(\d+)',label)
    if m:return f'Put the number {m[2]} in OP{m[1]} in TI floating-point format.'
    m=re.fullmatch(r'ZeroOP(\d)',label)
    if m:return f'Clear all 11 bytes of OP{m[1]}, including the two bytes beyond a stored real.'
    m=re.fullmatch(r'Mov(\d+)B2?',label,re.I)
    if m:return f'Copy {m[1]} consecutive bytes from the address in HL to the address in DE.'
    m=re.fullmatch(r'(Push|Pop)(RealO|OP)(\d)',label)
    if m:
        if m[1]=='Push':return f'Push the real value in OP{m[3]} onto the Floating Point Stack. Its nine bytes become the new top entry.'
        return f'Take the top real value off the Floating Point Stack and put it in OP{m[3]}.'
    m=slot_pattern.fullmatch(label)
    if m:
        direction,stack,depth=m.groups()
        op='OP'+re.search(r'\d',direction)[0]
        index=int(depth.upper().replace('T','0'))
        name='Floating Point Stack' if stack.upper()=='FPS' else 'expression stack'
        slot=f'the top entry on the {name}' if not index else f'the {ordinals[index]} entry from the top of the {name}'
        if direction.upper().startswith('O'):
            return f'Replace {slot} with the nine bytes in {op}. The stack pointer stays in place.'
        return f'Copy {slot} into {op} without popping it.'
    if 0x4495<=int(k,16)<=0x44d4:
        reason={
            '4495':'a numeric overflow', '4498':'division by zero', '449B':'a singular matrix',
            '449E':'an argument outside the function’s domain', '44A1':'an invalid increment',
            '44A4':'a nonreal result in Real mode', '44A7':'a syntax error',
            '44AA':'an incorrect data type', '44AD':'an argument error',
            '44B0':'incompatible dimensions', '44B3':'an invalid dimension',
            '44B6':'an undefined variable', '44B9':'insufficient memory',
            '44BC':'an invalid operation', '44BF':'a user break',
            '44C2':'a statistics error', '44C5':'a missing sign change in the search interval',
            '44C8':'an exceeded iteration limit', '44CB':'an unsuitable initial guess',
            '44CE':'a tolerance too small for the calculation', '44D1':'a statistical plot error',
            '44D4':'a link transmission error'}[k]
        return f'Report {reason} and transfer control to the saved error handler. Execution does not resume at the next instruction.'
    m=re.fullmatch(r'(Enable|Set|Clr|Clear|Disable)(.+)Hook',label,re.I)
    if m:
        which=re.sub('([a-z])([A-Z])',r'\1 \2',m[2])
        which={'4F7B':'GetCSC','4F7E':'GetCSC','4FCF':'Y= editor','4FAB':'home screen',
               '4FAE':'home screen','4F93':'localization','506B':'context redisplay','5044':'CATALOG 1','4F8D':'CATALOG 2',
               '502C':'application change','4FB1':'WINDOW','4FF3':'TRACE','4F66':'raw key','4F6F':'raw key'}.get(k,which)
        if m[1].lower() in ('enable','set'):
            return f'Register the {which} hook. A supplies the Flash page and HL points to the $83 marker before the callback.'
        return f'Disable the {which} hook so the OS stops calling it when the event occurs.'
    return None

def programming_context(k,label):
    m=slot_pattern.fullmatch(label)
    if m:
        direction,stack,depth=m.groups()
        index=int(depth.upper().replace('T','0'))
        pointer='$9824' if stack.upper()=='FPS' else '$9302'
        slot=(stack+depth).upper()
        use=('Update an existing operand without pushing another value.' if direction.upper().startswith('O')
             else 'Read a saved operand while keeping the stack intact.')
        return f'{slot} begins {9*(index+1)} bytes below the pointer stored at {pointer}. {use}'
    return contexts[starts[bisect_right(starts,k)-1]]

def prose(k,label,findings):
    summary=research[k] if k in findings else explain(k,label)
    assert summary,k
    parts=['**Purpose** '+summary,'**Programming context** '+programming_context(k,label)]
    if k in findings:
        parts.append('**ROM evidence** '+findings[k]['summary'])
    return '\n\n'.join(parts)
