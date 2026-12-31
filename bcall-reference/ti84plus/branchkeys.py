"""Post-launch scancodes. 0 waits with the keypad released."""
new={
'541cba':{'ends':'e 1a 24 2 2 36 3 f e 1a 24 9 35 9 31','hydrogen':'e 9 35 9 34 9 31','carbon':'1f 9 9 35 9 31'},
'00b78e':{'memory':'22 0 36 a 1a 0 9 1 1 1 9 f f 36 37 36 a 1a 1a 9'},
'ce6b75':{'ram':'22 0 36 a 1a 9 1 1 1 9 f f 36 37 36 a 1a 1a 9'},
'23e381':{'window':'0 0 9 0 34 36 21 a 0 9 0 f 34 36 21 a 9 9'},
'0e760c':{'list':'9 9 31 36 20 1 9 9 1 36 20 9 f 31 0','load':'9 9 31 32 36 20 9 1 9 9 31 0','helpList':'9 23 36 20 9 1 9 31 36 20 9'},
'5ce2de':{'graph':'0 32 '+'0 '*9+'32 0 9 9 0 31 9 31','timer':'0 32 '+'0 '*9+'34 9 0 9 9 9 9 31 9','openfile':'0 32 '+'0 '*9+'35 1a 0 9 9 9 31 9'},
'a45d54':{'apps':'9 9 9 0 36 37 0 27 0 27 1 9 36 37 27 0'},
'4c4f20':{'applist':'9 9 9 0 36 37 0 27 0 1 9 36 37 27 0'},
'284e35':{'many':'9 9 '+'22 a 1a a 12 a 23 a 1b a 13 a 24 a 1c a 14 a 22 9 '*3,'multiline':'9 9 '+'22 '*38+'9 '+'22 '*18+'9'},
'b26b98':{'logdialog':'9 1a 1 1 1 1 9 1 9 1 9 9 0 9 0 9 0 f 9','probe':'9 9 1 1 1 1 1 1 9 0 9 0 9 0 9 0 9'},
'581c0d':{'desktop':'0 0 0 0 0 9 0 9 1 3 4 2 9 31 32 33 34 35 36 37 0'},
'a1ec15':{'rename':'0 9 0 1 9 32 35 34 33 32 31 9 0 36 37'},
'7ea068':{'program':'0 9 9 1f 9 0 1f 9 1 1 9 35 31'},
}
second={
'72cdea':{'zplus':'a 0 9 f 9 f 24 9 0','zapps':'23 9 9 9 f 23 9 9 f 24 9 0 27 9 0 f 1f 3 9 0 f 1f 3 3 9 30 2f 9 9 36 37 1f 3 9','zhold':'23 9 9 9 f 23 9 9 f 24 9 0 127 0 11f 0 131 0'},
'23e381':{'windowpaste':'0 0 9 0 1f 3 3 9 30 2f 9 0 36 21 a 9 0 36 37 34 36 21 a 9 0','windowagain':'0 0 9 0 9 0 34 36 21 0 a 0 9 0 9 0 9'},
'541cba':{'formula':'30 e 1a 30 24 9 0 34 9 31','moles':'30 1f 9 34 22 9 22 9 9 31'},
'4c4f20':{'mirageOld':'9 9 9 0 36 37 0 127 0 9 0','mirageOld2':'9 9 9 0 36 37 0 27 101 109 0 9'},
'a45d54':{'mirage':'9 9 9 0 36 37 0 127 0 9 0','onApps':'9 9 9 0 36 37 0 127 0 9'},
'a1ec15':{'vars':'0 9 0 17 0 9 0 31 17 1f 9 0'},
'7ea068':{'progkey':'0 9 0 9 1f 0 1f 0 1f 0 1f 0 1f'},
'62c1b2':{'error':'0 0 9 0 9 0 22 d 21 9 0 1 9 2f a 9 0 9'},
'0e760c':{f'zeros{d}':'9 9 '+'3 '*(d-2)+'9 31 '+'22 9 '*2+'21 9 '*(d-1)+'31 0 0 0' for d in (2,3,4,5)},
'5ce2de':{'offlinegraph':'0 32 '+'0 '*10+'32 0 31 0 35 9 0 33 0 31 9','manual':'0 32 '+'0 '*10+'33 0 31 9 0 9 9 9 31'},
'b26b98':{'gogo':'9 9 1 1 1 1 1 1 9 0 0 0 0 0 0 0 0 0 0 0 9 9','loggo':'9 1a 1 1 1 1 9 9 9 0 0 0 0 0 0 0 0 0 0 9 9'}
}
for prefix,rr in second.items():new.setdefault(prefix,{}).update(rr)
third={
'72cdea':{'editprog':'23 9 9 9 f 23 9 9 f 24 9 0 1f 3 9 0 9 36 37 1f 3 109 0 9 36 37 1f 3 122 9','onprgm':'23 9 9 9 f 23 9 9 f 24 9 0 1f 109 0 9 36 37 1f 3 109 0 9 36 37 122 0','picname':'1a 23 9 1 9 f 9 f 13 9 9 9 f 9 24'},
'a45d54':{'mirageDown':'9 9 9 0 36 37 0 127 0 9 0','mirageBack':'9 9 9 0 36 37 0 127 0 9 0'},
'4c4f20':{'mirageDownOld':'9 9 9 0 36 37 0 127 0 9 0','mirageBackOld':'9 9 9 0 36 37 0 127 0 9 0'},
'291c24':{'twice':'9 35 35 12 36 37 27 1 9 0 9 9 9 0','relaunch':'9 27 1 9 0 9 9 0 27 1 9 0 9'},
'23e381':{'wincat':'0 0 9 0 1f 3 3 9 30 2f 9 0 36 21 a 9 0 36 37 34 36 21 a 9 9 9 9 0','pastewin':'9 0 36 21 0 a 0 9 0 f 34 36 21 a 0 9 0 9 9 0'},
'4a660d':{'project':'0 9 9 35 9 2f 9 0 31 32 33 34 35 9 9 9'},
'12b6bb':{'variable':'9 0 9 1 9 3 9 31 32 33 34 35 0'},
'92fe40':{'install':'9 9 9 9 9 36 37 0 1f 3 9 9 9 36 37 1f 9 9 9 0'},
'22b629':{'prgm':'22 9 13 0 1f 9 0 9 36 37 1f 3 9 9 36 37 1f 9 0'},
'c9ac2c':{'newtopic':'9 35 9 9 35 1 9 9 35 1 1 9 9 35 1 1 1 9 9 34 9 9'},
'0e760c':{'comp':'9 9 3 3 9 1 3 9 31 22 9 21 9 22 9 21 9 21 9 31 0 0 31 0'},
}
for prefix,rr in third.items():new.setdefault(prefix,{}).update(rr)
prep={'editprog','onprgm','install','prgm','variable','project'}
# ON + MATH in the PRGM tabs and from Home.
for label,context in [('Home',''),('Exec','1f'),('Edit','1f 3'),('New','1f 3 3')]:
    name='math'+label
    new['72cdea'][name]='23 9 9 9 f 23 9 9 f 24 9 0 '+context+' 12f 0 9 0'
    prep.add(name)
new['72cdea']['shortcut']='23 9 9 9 f 23 9 9 f 24 9 0 12f 0'
for label,body in [('line','1 3 3'),('long','22 '*24),('second','1 22 9 12 3'),('close','1 3 3 3 3 3 3 3 3 3')]:
    new['72cdea'][label+'Edit']='23 9 9 9 f 23 9 9 f 24 9 0 1f 3 9 0 '+body+' 36 37 1f 3 9 0 1 3 36 37 1f 3 9 0'
    prep.add(label+'Edit')
new['a45d54']['omniOptions']='9 9 9 1a '+'1 '*17+'9 f 36 37 27 0'
new['a45d54']['nextpage']='9 9 9 1a 31 1 1 1 1 1 1 31 3 9 f f 36 37 27 0'
for opt,extra in [('quick',''),('hide','1 9')]:
    new['a45d54'][opt]='9 9 9 1a 31 1 9 '+extra+' f 23 0 27 0 1 1 9 0 27 f 0'
for label,key in [('prgm','1f'),('math','2f'),('stat','20'),('home',''),('vars','17')]:
    new['a45d54']['from'+label]='9 9 9 1a 31 1 9 1 9 f 23 0 '+key+' 27 0 9 0'
for label,key in [('One','22'),('Two','1a'),('Enter','9')]:
    new['22b629']['parser'+label]='9 9 9 23 0 27 1 9 0 '+key+' 9 0 9 9 0'
new['22b629']['selfHook']='22 9 13 0 27 1 9 0 22 0 9 0 13 0'
new['22b629']['againHook']='22 9 22 9 0 9 13 0 27 1 9 0 22 0 9 0'
new['22b629']['manage']='22 9 13 0 36 a 1a 0 24 0 9 36 37 1f 9 9 0 27 1 9 0'
prep.add('manage')
for name in ('bmprefix','piccontrol'):
    new['72cdea'][name]='1a 23 0 f f'
    prep.add(name)
new['72cdea']['twoBM']='1a 23 0 1 0 f f'
prep.add('twoBM')
