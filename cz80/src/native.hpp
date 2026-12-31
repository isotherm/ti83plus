// SPDX-License-Identifier: GPL-2.0-or-later
#pragma once
#include <algorithm>
#include <cassert>
#include <cctype>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <ctime>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <map>
#include <strings.h>
#include <vector>

namespace fs = std::filesystem;
using std::cout, std::endl;
using BYTE = uint8_t;
using WORD = uint16_t;
using DWORD = uint32_t;
using LONG = int32_t;
using UINT = unsigned;
using BOOL = bool;
using boolean = bool;
using LPCSTR = const char *;
using POSITION = size_t;
constexpr bool TRUE = true, FALSE = false;
constexpr int MAX_LINE_LENGTH = 256, MAX_EXPR_LENGTH = 128, MAX_TAB_LINE = 128;
constexpr auto STR_ASMIDE_VER = "400h";
#define ASSERT assert
#define _stricmp strcasecmp
inline bool __iscsymf(unsigned char c) { return isalpha(c) || c == '_'; }
inline bool __iscsym(unsigned char c) { return isdigit(c) || __iscsymf(c); }
inline char *strupr(char *s) {
    for (char *p = s; *p; ++p) *p = toupper((unsigned char)*p);
    return s;
}

struct CString : std::string {
    using std::string::string;
    CString(const std::string &s) : std::string(s) {}
    operator LPCSTR() const { return c_str(); }
    void Empty() { clear(); }
    bool IsEmpty() const { return empty(); }
    int GetLength() const { return size(); }
    CString Left(int n) const { return substr(0, n); }
    CString Right(int n) const { return substr(size() - n); }
    CString Mid(int start, int n) const { return substr(start, n); }
    void TrimLeft() { erase(0, find_first_not_of(" \t\r\n")); }
    void TrimRight() { erase(find_last_not_of(" \t\r\n") + 1); }
    template<class... T> void Format(LPCSTR fmt, T... args) {
        int n = snprintf(nullptr, 0, fmt, args...);
        resize(n);
        snprintf(data(), n+1, fmt, args...);
    }
};

inline CString includePath;
inline CString formatTime(LPCSTR fmt) {
    char buf[128]{};
    auto now = time(nullptr);
    strftime(buf, sizeof buf, fmt, localtime(&now));
    return buf;
}

template<class K, class ArgK, class V, class ArgV>
struct CMap {
    std::map<K,V> values;
    void SetAt(ArgK k, const V &v) { values[k] = v; }
    bool RemoveKey(ArgK k) { return values.erase(k); }
    bool Lookup(ArgK k, V &v) const {
        auto it = values.find(k);
        if (it == values.end()) return false;
        v = it->second;
        return true;
    }
};

template<class T, class Arg>
struct CList {
    std::vector<T> entries;
    void AddTail(Arg t) { entries.push_back(t); }
    POSITION GetHeadPosition() const { return entries.empty() ? 0 : 1; }
    T GetAt(POSITION p) const { return entries.at(p-1); }
    T GetNext(POSITION &p) const {
        auto t = GetAt(p);
        if (++p > entries.size()) p = 0;
        return t;
    }
};

struct CFileStatus {
    CString m_szFullName;
    size_t m_size;
};

struct CFile {
    enum { begin = 0, modeRead = 1, typeText = 2 };
    std::string bytes;
    size_t pos = 0;
    CString path;
    CFile() = default;
    CFile(LPCSTR name, int mode) {
        if (!Open(name, mode)) throw std::runtime_error(name);
    }
    static bool GetStatus(LPCSTR name, CFileStatus &st) {
        if (!fs::is_regular_file(name)) return false;
        st = {fs::canonical(name).string(), fs::file_size(name)};
        return true;
    }
    bool Open(LPCSTR name, int mode) {
        std::ifstream f(name, std::ios::binary);
        if (!f) return false;
        path = fs::canonical(name).string();
        bytes.assign(std::istreambuf_iterator<char>(f), {});
        if (mode & typeText) {
            bytes.erase(std::remove(bytes.begin(), bytes.end(), '\r'), bytes.end());
            if (!bytes.empty() && bytes.back() != '\n') bytes += '\n';
        }
        return true;
    }
    CString GetFilePath() const { return path; }
    std::string GetFileName() const { return fs::path(path.c_str()).filename().string(); }
    size_t GetLength() const { return bytes.size(); }
    void Seek(size_t p, int) { pos = p; }
    void SeekToBegin() { pos = 0; }
    size_t Read(void *buf, size_t n) {
        n = bytes.copy(static_cast<char*>(buf), n, pos);
        pos += n;
        return n;
    }
    void Write(const void *buf, size_t n) {
        bytes.replace(pos, n, static_cast<const char*>(buf), n);
        pos += n;
    }
    char *ReadString(char *s, size_t n) {
        if (pos == bytes.size()) return nullptr;
        auto end = bytes.find('\n', pos);
        if (end == std::string::npos) end = bytes.size()-1;
        if (end-pos+1 >= n) throw std::runtime_error("line too long in " + path);
        s[Read(s, end-pos+1)] = 0;
        return s;
    }
};
using CStdioFile = CFile;

struct CIntermediateFile : CFile {
    struct Line { int file, number; bool second = false; POSITION instruction = 0; };
    std::vector<CString> files;
    std::vector<Line> lines;
    int AddFileName(CString name) { files.push_back(name); return files.size()-1; }
    bool IsFileDefined(CString name) const {
        return std::find(files.begin(), files.end(), name) != files.end();
    }
    void WriteString(LPCSTR s) { bytes += s; }
    void AddLine(int file, int number) { lines.push_back({file, number}); }
    void SetLineSecondPass(int i) { lines.at(i).second = true; }
    bool GetLineSecondPass(int i) const { return lines.at(i).second; }
    void SetLineInstruction(int i, POSITION p) { lines.at(i).instruction = p; }
    POSITION GetLineInstruction(int i) const { return lines.at(i).instruction; }
    CString GetFilePath(int i) const { return files.at(lines.at(i).file); }
    int MapLine(int i) const { return lines.at(i).number; }
};

#include "Assembler.h"

struct CAsmOutputStream {
    bool CheckCancel() const { return false; }
    void PrintInfo(LPCSTR s) const { std::cerr << s; }
    void PrintError(const CAssemblyError *e) const {
        std::cerr << e->m_FileName << ':' << e->m_LineNum
                  << (e->m_bWarning ? ": warning: " : ": error: ") << e->m_Message << '\n';
    }
};
