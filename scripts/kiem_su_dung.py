#!/usr/bin/env python3
"""Chu trình 2: soát bảng sử dụng chấp nhận được (ngay-12/su-dung-chap-nhan.md).

Sáu tình huống: lớp dữ liệu (CONG_KHAI, NOI_BO, MAT, HAN_CHE) và quyết định (DUOC, KHONG, CO_DIEU_KIEN).
Script chỉ soát một điều về nội dung: quyết định DUOC mà lớp dữ liệu cao hơn mức công cụ được duyệt thì báo lỗi.
Cách dùng: python3 scripts/kiem_su_dung.py"""
import re
import sys

from _chung import GOC, LOP, QD_SU_DUNG, Bao, dong_gach, ma_tu, trong, utf8


def bang(s):
    kq = {}
    for d in s.splitlines():
        o = [x.strip() for x in d.strip().strip("|").split("|")]
        if len(o) >= 4 and re.fullmatch(r"S[1-6]", o[0]):
            kq[o[0]] = o[1:4]
    return kq


def soat(b):
    p = GOC / "ngay-12/su-dung-chap-nhan.md"
    if not p.is_file():
        b.x("thiếu ngay-12/su-dung-chap-nhan.md"); return
    s = p.read_text(encoding="utf-8")
    th, cc = ma_tu("du-lieu/tinh-huong-su-dung.csv"), ma_tu("du-lieu/cong-cu-genai.csv")
    bg = bang(s)
    for ma in th:
        o = bg.get(ma)
        if not o:
            b.x(f"thiếu dòng {ma}"); continue
        if any(trong(x) for x in o):
            b.x(f"{ma}: còn ô chưa điền"); continue
        lop, qd, ly = o
        if lop not in LOP:
            b.x(f"{ma}: lớp dữ liệu phải là một trong {', '.join(LOP)}"); continue
        if qd not in QD_SU_DUNG:
            b.x(f"{ma}: quyết định phải là DUOC, KHONG hoặc CO_DIEU_KIEN"); continue
        tran = cc[th[ma]["cong_cu"]]["lop_cao_nhat"]
        if qd == "DUOC" and LOP.index(lop) > LOP.index(tran):
            b.x(f"{ma}: nhóm xếp dữ liệu lớp {lop} nhưng {th[ma]['cong_cu']} chỉ được duyệt tới {tran}; DUOC là mâu thuẫn")
        if len(ly.split()) < 4:
            b.w(f"{ma}: lý do còn ngắn")
    qt = dong_gach(s, "Quy tắc của nhóm cho chatbot công cộng")
    if trong(qt):
        b.x("chưa viết quy tắc cho chatbot công cộng")
    else:
        if not any(l in qt for l in LOP) and not re.search(r"công khai|nội bộ|mật|hạn chế", qt, re.I):
            b.x("quy tắc phải gắn với lớp dữ liệu (ví dụ: chỉ CONG_KHAI)")
        if re.search(r"cẩn thận|cân nhắc|hợp lý|phù hợp|có trách nhiệm", qt, re.I):
            b.w("quy tắc có từ không kiểm được (“cẩn thận”, “hợp lý”…): một nhân viên đọc xong có biết được làm hay không?")


def main():
    utf8()
    b = Bao()
    soat(b)
    return b.ket("su-dung-chap-nhan.md")


if __name__ == "__main__":
    sys.exit(main())
