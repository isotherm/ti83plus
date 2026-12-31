emu.register_stop(function() collectgarbage('collect') end)
coroutine.wrap(function()
local m=manager.machine
local cpu=m.devices[':maincpu']
local ram=cpu.spaces['program']
local function sample(k)
 local s=''
 for a=0x8508,0x8527 do
  local b=ram:read_u8(a)
  s=s..(b>=32 and b<=126 and string.char(b) or '.')
 end
 print(string.format('SAMPLE %s %04X |%s|',k,cpu.state['PC'].value,s))
end
local function key(port,name)
 local f=m.ioport.ports[':'..port].fields[name]
 f:set_value(1)
 emu.wait(0.16)
 f:set_value(0)
 emu.wait(0.25)
 sample(name)
end
emu.wait(0.6)
sample('boot')
key('ON','ON/OFF')
emu.wait(2.0)
key('BIT6','CLEAR')
key('BIT1','2')
key('BIT1','+')
key('BIT1','3')
key('BIT0','ENTER')
emu.wait(0.3)
sample('end')
local function regs(msg)
 print(string.format('CALL %s PC=%04X SP=%04X AF=%04X err=%02X',msg,cpu.state['PC'].value,cpu.state['SP'].value,cpu.state['AF'].value,ram:read_u8(0x86dd)))
end
key('BIT6','CLEAR')
regs('before')
for i,b in ipairs({0xef,0xcb,0x50,0x18,0xfe}) do ram:write_u8(0x9d89+i,b) end
cpu.state['BC'].value=3
cpu.state['HALT'].value=0
cpu.state['PC'].value=0x9d8a
for i=1,10 do emu.wait(0.6);regs(i) end
m:exit()
end)()
