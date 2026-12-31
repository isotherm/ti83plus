// SPDX-License-Identifier: GPL-2.0-or-later
#include "native.hpp"
#include <iomanip>

struct BinaryAssembler : CAssembler {
    BinaryAssembler() : CAssembler(chkIndirect | chkNoCase) {}
    CFile output;
    void writeSymbols(const fs::path &path) const {
        std::ofstream file;
        file.exceptions(std::ios::failbit | std::ios::badbit);
        file.open(path);
        file << std::hex << std::setfill('0');
        for (const auto &[name, def] : m_pLabelDisp->values)
            file << name << " = $" << std::setw(4) << def.address << '\n';
        file.close();
    }
    void Build(CString name) override {
        Preprocess(name);
        if (m_Status <= asmWarnings) AssembleFirst();
        if (m_Status <= asmWarnings) AssembleMain(output);
    }
};

int main(int argc, char **argv) try {
    fs::path symbols;
    if (argc == 7 && std::string(argv[1]) == "-s") {
        symbols = fs::absolute(argv[2]);
        argv += 2;
        argc -= 2;
    }
    if (argc != 5) {
        std::cerr << "usage: cz80 [-s symbols] table include-dir source output\n";
        return 2;
    }
    static_assert(__BYTE_ORDER__ == __ORDER_LITTLE_ENDIAN__, "cz80 writes little-endian words");
    BinaryAssembler assembler;
    if (!assembler.LoadTabFile(argv[1])) return 1;
    includePath = fs::canonical(argv[2]).string();
    auto source = fs::canonical(argv[3]);
    auto output = fs::absolute(argv[4]);
    if (!symbols.empty() && fs::weakly_canonical(symbols) == fs::weakly_canonical(output))
        throw std::runtime_error("symbol and binary output paths must differ");
    fs::current_path(source.parent_path());
    assembler.Build(source.filename().string());
    assembler.Finish();
    if (assembler.GetStatus() > CAssembler::asmWarnings) return 1;
    std::ofstream file;
    file.exceptions(std::ios::failbit | std::ios::badbit);
    file.open(output, std::ios::binary);
    file << assembler.output.bytes;
    file.close();
    if (!symbols.empty()) assembler.writeSymbols(symbols);
    return 0;
} catch (const std::exception &e) {
    std::cerr << "cz80: " << e.what() << '\n';
    return 1;
}
