// Walk local branches from every BCALL, preserving the inline operand of RST 28h.
//@category TI83
import ghidra.app.script.GhidraScript;
import ghidra.app.util.PseudoDisassembler;
import ghidra.app.util.PseudoInstruction;
import ghidra.app.cmd.disassemble.DisassembleCommand;
import ghidra.program.model.address.*;
import java.io.*;
import java.nio.file.*;
import java.util.*;

public class BcallFlow extends GhidraScript {
    public void run() throws Exception {
        String bank = currentProgram.getName().substring(0,2);
        Path root = Paths.get(getScriptArgs()[0]);
        PseudoDisassembler decoder = new PseudoDisassembler(currentProgram);
        AddressSet starts = new AddressSet();
        for (String line : Files.readAllLines(root.resolve("ram"))) {
            String[] f = line.split(" ");
            createLabel(toAddr(Integer.parseInt(f[0],16)), "TI_"+f[1], true);
        }
        for (String line : Files.readAllLines(root.resolve("seeds"))) {
            String[] fields = line.split(" ");
            if (!bank.equals(fields[0]) && !fields[0].equals("00")) continue;
            Address entry = toAddr(Integer.parseInt(fields[1],16));
            createLabel(entry, "BC_"+fields[2]+"_"+fields[3], true);
            if (!bank.equals(fields[0])) continue;
            if (bank.equals("00") && entry.getOffset()>=0x15b0 && entry.getOffset()<0x160b) {
                Files.write(root.resolve(fields[2]+".asm"), Arrays.asList(fields[1]+" DATA packed decimal"));
                continue;
            }
            Set<Address> seen = new TreeSet<>();
            Deque<Address> todo = new ArrayDeque<>();
            todo.add(entry);
            try (PrintWriter out = new PrintWriter(root.resolve(fields[2]+".asm").toFile())) {
                while (!todo.isEmpty()) {
                    if (monitor.isCancelled()) return;
                    Address pc = todo.removeFirst();
                    if (!seen.add(pc)) continue;
                    if (seen.size()>1024) { out.println("! limit"); break; }
                    if (!currentProgram.getMemory().contains(pc)) {
                        out.println("! outside "+pc);
                        continue;
                    }
                    PseudoInstruction ins;
                    try { ins = decoder.disassemble(pc); }
                    catch (Exception e) { out.println("! decode "+pc); continue; }
                    if (ins==null) { out.println("! decode "+pc); continue; }
                    starts.add(pc);
                    int op = getByte(pc)&255;
                    if (op==0xcd && (getShort(pc.add(1))==0x2b71 || getShort(pc.add(1))==0x2ba6)) {
                        // The helper consumes the CALL return address as a pointer to a
                        // three-byte descriptor. Neither entry resumes at the descriptor.
                        out.printf("%04X %s %02X:%04X%n", pc.getOffset(),
                            getShort(pc.add(1))==0x2b71?"FARCALL":"FARJUMP",
                            getByte(pc.add(5))&31,getShort(pc.add(3))&65535);
                        continue;
                    }
                    if (op==0xef) {
                        out.printf("%04X BCALL %04X%n", pc.getOffset(),getShort(pc.add(1))&65535);
                        todo.addFirst(pc.add(3));
                        continue;
                    }
                    if (op==0xcd && getShort(pc.add(1))==0x50) {
                        out.printf("%04X BJUMP %04X%n",pc.getOffset(),getShort(pc.add(3))&65535);
                        continue;
                    }
                    out.printf("%04X %s%n",pc.getOffset(),ins);
                    if (ins.getFlowType().isJump()) {
                        if (ins.getFlows().length==0) out.println("! indirect "+pc);
                        for (Address dest : ins.getFlows()) todo.addLast(dest);
                    }
                    if (ins.getFallThrough()!=null) todo.addFirst(ins.getFallThrough());
                }
            }
        }
        // Secondary walk follows same-view helpers, starting at decoded instructions
        // and at ROM PCs from actual executions. Never sweep undecoded data as code.
        int page=Integer.parseInt(bank,16);
        Deque<Address> work=new ArrayDeque<>();
        AddressIterator it=starts.getAddresses(true);
        while(it.hasNext()) work.add(it.next());
        for (String s : Files.readAllLines(root.resolve("observed")))
            if (s.startsWith(bank+":")) work.add(toAddr(Integer.parseInt(s.substring(3),16)));
        Set<Address> done=new HashSet<>();
        try(PrintWriter writer=new PrintWriter(root.resolve(bank+".map").toFile())) {
            while(!work.isEmpty()) {
                Address pc=work.removeFirst();
                if(!done.add(pc) || !currentProgram.getMemory().contains(pc)) continue;
                if(page!=0 && pc.getOffset()<0x4000) continue;
                if(pc.getOffset()>=0x15b0 && pc.getOffset()<0x160b) continue;
                PseudoInstruction ins;
                try { ins=decoder.disassemble(pc); } catch(Exception ex) {continue;}
                if(ins==null) continue;
                starts.add(pc);
                int op=getByte(pc)&255;
                int dest=(op==0xcd && pc.getOffset()<0x7ffe)?getShort(pc.add(1))&65535:-1;
                writer.printf("%04X %d %s%n",pc.getOffset(),ins.getLength(),ins);
                if(dest==0x2b71 || dest==0x2ba6 || dest==0x50) continue;
                if(op==0xef) {work.add(pc.add(3)); continue;}
                if(ins.getFallThrough()!=null) work.add(ins.getFallThrough());
                for(Address destPC:ins.getFlows()) work.add(destPC);
            }
        }
        DisassembleCommand cmd = new DisassembleCommand(starts,null,false);
        cmd.enableCodeAnalysis(false);
        cmd.applyTo(currentProgram,monitor);
    }
}
