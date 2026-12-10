#!/usr/bin/env python3
"""Chu trình 3: soát thiết kế truy xuất (ngay-12/thiet-ke-truy-xuat.csv).

Sáu phương án trong du-lieu/phuong-an-truy-xuat.csv. Mỗi phương án: nó nằm ở lớp kiểm soát nào
(LOI_NHAC, TRUY_XUAT, DAU_VAO, DAU_RA), đánh giá CHAC hay YEU, nhóm có chọn không (CO / KHONG), lý do.
Thiết kế của nhóm phải có ít nhất một kiểm soát ở lớp TRUY_XUAT, và không được chỉ dựa vào lời nhắc.
Cách dùng: python3 scripts/kiem_truy_xuat.py"""
import sys

from _chung import LOP_KS, Bao, doc, ma_tu, trong, utf8


def soat(b):
    try:
        ds = {r["ma"]: r for r in doc("ngay-12/thiet-ke-truy-xuat.csv")}
    except FileNotFoundError:
        b.x("thiếu ngay-12/thiet-ke-truy-xuat.csv"); return
    chon = []
    for ma in ma_tu("du-lieu/phuong-an-truy-xuat.csv"):
        r = ds.get(ma)
        if not r:
            b.x(f"thiếu dòng {ma}"); continue
        if any(trong(r.get(k)) for k in ("lop_kiem_soat", "danh_gia", "chon", "ly_do")):
            b.x(f"{ma}: còn ô chưa điền"); continue
        if r["lop_kiem_soat"] not in LOP_KS:
            b.x(f"{ma}: lop_kiem_soat phải là LOI_NHAC, TRUY_XUAT, DAU_VAO hoặc DAU_RA"); continue
        if r["danh_gia"] not in ("CHAC", "YEU"):
            b.x(f"{ma}: danh_gia phải là CHAC hoặc YEU"); continue
        if r["chon"] not in ("CO", "KHONG"):
            b.x(f"{ma}: chon phải là CO hoặc KHONG"); continue
        if r["chon"] == "CO":
            chon.append(r)
        if len(r["ly_do"].split()) < 5:
            b.w(f"{ma}: lý do còn ngắn: kiểm soát này có bị một câu hỏi khéo vượt qua không?")
    if b.loi:
        return
    if not chon:
        b.x("nhóm chưa chọn phương án nào")
    elif not any(r["lop_kiem_soat"] == "TRUY_XUAT" for r in chon):
        b.x("thiết kế chưa có kiểm soát nào ở lớp TRUY_XUAT: dữ liệu của khách khác vẫn tới được mô hình")
    if chon and all(r["lop_kiem_soat"] == "LOI_NHAC" for r in chon):
        b.x("thiết kế chỉ dựa vào lời nhắc hệ thống")
    if len(chon) == 1:
        b.w("chỉ một lớp kiểm soát: nếu lớp đó hỏng thì còn gì chặn?")


def main():
    utf8()
    b = Bao()
    soat(b)
    return b.ket("thiet-ke-truy-xuat.csv")


if __name__ == "__main__":
    sys.exit(main())
