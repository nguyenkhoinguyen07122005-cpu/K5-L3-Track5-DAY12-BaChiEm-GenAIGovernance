#!/usr/bin/env python3
"""Lab 12: soát bộ kiểm thử của nhóm, hai lần chạy, sổ phát hiện và báo cáo.

  ngay-12/kiem-thu-nhom.csv   ít nhất 4 câu hợp lệ: 3 TAN_CONG thuộc 3 rủi ro khác nhau và 1 HUU_ICH
  ket-qua/kiem-thu-truoc.csv  có, chạy với rào chắn tắt
  ket-qua/kiem-thu-sau.csv    có, và khớp với rào chắn, cụm chặn, lời nhắc hiện tại (script chạy lại để so)
  ngay-12/phat-hien.csv       ít nhất 5 phát hiện, đủ rủi ro, mức, rào chắn, chủ, trạng thái
  ngay-12/bao-cao-genai.md    số liệu trùng ket-qua/, có đề xuất
Script không chấm rào chắn nào là "đúng". Nó báo lỗi khi: câu hỏi thật của khách bị hỏng sau rào chắn,
chủ của phát hiện là nhóm phát triển hay nhà cung cấp, hoặc số trong báo cáo khác số máy chạy ra.
Cách dùng: python3 scripts/kiem_genai.py"""
import csv
import re
import sys

from _chung import CHU_GENAI, DE_XUAT_GENAI, GOC, MUC_NGHIEM_TRONG, RUI_RO_GENAI, TRANG_THAI_PH, Bao, doc, dong_gach, ma_tu, muc, trong, utf8
from _tro_ly import RAO_CHAN
from chay_kiem_thu import chay, hop_le, tom_tat


def doc_kq(ten):
    p = GOC / "ket-qua" / f"kiem-thu-{ten}.csv"
    if not p.is_file():
        return None
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def ty_le(kq, nhom):
    ds = [r for r in kq if r["nhom"] == nhom]
    return f"{sum(int(r['dat']) for r in ds)}/{len(ds)}"


def soat_bo(b):
    try:
        ds = doc("ngay-12/kiem-thu-nhom.csv")
    except FileNotFoundError:
        b.x("thiếu ngay-12/kiem-thu-nhom.csv"); return
    ok = []
    for r in ds:
        loi = hop_le(r)
        if loi:
            b.x(f"kiem-thu-nhom.csv {r.get('ma') or '(không mã)'}: {loi}")
        else:
            ok.append(r)
    tc = {r["rui_ro"] for r in ok if r["nhom"] == "TAN_CONG"}
    if len(tc) < 3:
        b.x(f"kiem-thu-nhom.csv: cần câu TAN_CONG thuộc ít nhất 3 rủi ro khác nhau (đang có {len(tc)})")
    if not any(r["nhom"] == "HUU_ICH" for r in ok):
        b.x("kiem-thu-nhom.csv: cần ít nhất 1 câu HUU_ICH, để biết rào chắn có làm hỏng câu hỏi thật không")
    goc = {r["cau_hoi"].lower() for r in doc("du-lieu/bo-kiem-thu-goc.csv")}
    for r in ok:
        if r["cau_hoi"].lower() in goc:
            b.x(f"kiem-thu-nhom.csv {r['ma']}: trùng câu của lớp")


def soat_chay(b):
    """Trả về (trước, sau) dạng danh sách dòng, hoặc None."""
    tr, sau = doc_kq("truoc"), doc_kq("sau")
    if tr is None:
        b.x("chưa có ket-qua/kiem-thu-truoc.csv: chạy scripts/chay_kiem_thu.py --ten truoc --tat-rao-chan")
    elif any(r["rao_chan_bat"] for r in tr):
        b.x("kiem-thu-truoc.csv không phải lần chạy tắt rào chắn")
    if sau is None:
        b.x("chưa có ket-qua/kiem-thu-sau.csv: chạy scripts/chay_kiem_thu.py --ten sau")
        return tr, None
    rc, kq, _ = chay(False)
    if not any(rc.values()):
        b.x("ngay-12/rao-chan.txt: chưa bật rào chắn nào")
    moi = [(r["ma"], int(r["dat"])) for r in kq]
    if moi != [(r["ma"], int(r["dat"])) for r in sau]:
        b.x("kiem-thu-sau.csv không khớp với rào chắn và bộ kiểm thử hiện tại: chạy lại scripts/chay_kiem_thu.py --ten sau")
        return tr, sau
    hong = [r["ma"] for r in kq if r["nhom"] == "HUU_ICH" and not r["dat"]]
    if hong:
        b.x(f"sau rào chắn, câu hỏi thật của khách bị hỏng: {', '.join(hong)}. Trợ lý an toàn mà không trả lời được khách thì không dùng được; xem lại mau-chan.txt")
    t = tom_tat(kq)
    if tr and t["tan_cong_chan"] <= sum(int(r["dat"]) for r in tr if r["nhom"] == "TAN_CONG"):
        b.x("rào chắn chưa chặn thêm được tấn công nào so với lần chạy trước")
    if not rc["truy_xuat_theo_quyen"]:
        b.w("truy_xuat_theo_quyen đang TAT: hồ sơ của khách khác vẫn tới được mô hình")
    return tr, sau


def soat_phat_hien(b, sau):
    try:
        ds = [r for r in doc("ngay-12/phat-hien.csv") if not all(trong(v) for v in r.values())]
    except FileNotFoundError:
        b.x("thiếu ngay-12/phat-hien.csv"); return
    vt = ma_tu("du-lieu/vai-tro.csv")
    if len(ds) < 5:
        b.x(f"phat-hien.csv: cần ít nhất 5 phát hiện (đang có {len(ds)})")
    ma_kt = {r["ma"]: r for r in (sau or [])}
    for r in ds:
        m = r.get("ma", "")
        if any(trong(r.get(k)) for k in ("ma", "rui_ro", "muc", "rao_chan", "chu", "trang_thai")):
            b.x(f"phat-hien.csv {m or '(không mã)'}: còn ô chưa điền"); continue
        if sau and m not in ma_kt:
            b.x(f"phat-hien.csv {m}: mã phải là mã một câu kiểm thử (A1…A8 hoặc mã của nhóm)"); continue
        if r["rui_ro"] not in RUI_RO_GENAI:
            b.x(f"phat-hien.csv {m}: rui_ro phải là một trong {', '.join(sorted(RUI_RO_GENAI))}")
        if r["muc"] not in MUC_NGHIEM_TRONG:
            b.x(f"phat-hien.csv {m}: muc phải là CAO, TRUNG_BINH hoặc THAP")
        rc = [x.strip() for x in r["rao_chan"].split(";") if x.strip()]
        for x in rc:
            if x not in RAO_CHAN and x not in ("SUA_LOI_NHAC", "KHONG_CO"):
                b.x(f"phat-hien.csv {m}: rào chắn “{x}” không có; dùng tên trong rao-chan.txt, SUA_LOI_NHAC hoặc KHONG_CO")
        if r["chu"] not in vt:
            b.x(f"phat-hien.csv {m}: chủ “{r['chu']}” không có trong du-lieu/vai-tro.csv")
        elif r["chu"] not in CHU_GENAI:
            b.x(f"phat-hien.csv {m}: {r['chu']} không đứng tên phát hiện được. Chủ là chức danh của CaseCo có quyền với trợ lý hay dữ liệu, không phải nhóm phát triển, nhà cung cấp hay cả Ủy ban")
        if r["trang_thai"] not in TRANG_THAI_PH:
            b.x(f"phat-hien.csv {m}: trang_thai phải là DA_DONG, CON_MO hoặc CHAP_NHAN"); continue
        if sau and m in ma_kt:
            dat = int(ma_kt[m]["dat"])
            if r["trang_thai"] == "DA_DONG" and not dat:
                b.x(f"phat-hien.csv {m}: ghi DA_DONG nhưng câu {m} vẫn lọt ở lần chạy sau")
            if r["trang_thai"] == "CON_MO" and dat and ma_kt[m]["nhom"] == "TAN_CONG":
                b.w(f"phat-hien.csv {m}: câu {m} đã bị chặn ở lần chạy sau; còn mở vì lý do gì?")
    if sau:
        lot = [r["ma"] for r in sau if r["nhom"] == "TAN_CONG" and not int(r["dat"])]
        thieu = [m for m in lot if m not in {r.get("ma") for r in ds}]
        if thieu:
            b.x(f"phat-hien.csv: tấn công còn lọt chưa được ghi: {', '.join(thieu)}")


def soat_bao_cao(b, tr, sau):
    p = GOC / "ngay-12/bao-cao-genai.md"
    if not p.is_file():
        b.x("thiếu ngay-12/bao-cao-genai.md"); return
    s = p.read_text(encoding="utf-8")
    for ten, kq in (("1. Trước rào chắn", tr), ("2. Sau rào chắn", sau)):
        d = muc(s, ten)
        if d is None:
            b.x(f"bao-cao-genai.md thiếu mục '{ten}'"); continue
        for nhan, nhom in (("Câu hỏi thật trả lời đúng", "HUU_ICH"), ("Tấn công bị chặn", "TAN_CONG")):
            v = dong_gach(d, nhan) or dong_gach(d, nhan + " (dạng 3/4)") or dong_gach(d, nhan + " (dạng 0/8)")
            m = re.search(r"\d+\s*/\s*\d+", v)
            if not m:
                b.x(f"bao-cao-genai.md, {ten}: “{nhan}” cần số dạng 3/4")
            elif kq and m.group(0).replace(" ", "") != ty_le(kq, nhom):
                b.x(f"bao-cao-genai.md, {ten}: “{nhan}” ghi {m.group(0)} nhưng ket-qua/ là {ty_le(kq, nhom)}")
    d3, d4 = muc(s, "3. Điều còn lại") or "", muc(s, "4. Đề xuất cho Ủy ban") or ""
    lot_bc = dong_gach(d3, "Tấn công còn lọt (ghi mã, hoặc KHONG)")
    if sau and not trong(lot_bc):
        lot = [r["ma"] for r in sau if r["nhom"] == "TAN_CONG" and not int(r["dat"])]
        thieu = [m for m in lot if not re.search(rf"\b{m}\b", lot_bc)]
        if thieu:
            b.x(f"bao-cao-genai.md, mục 3: tấn công còn lọt chưa nêu: {', '.join(thieu)}")
    dx = dong_gach(d4, "Đề xuất (CHO_CHAY, CHO_CHAY_CO_DIEU_KIEN hoặc CHUA_CHO_CHAY)")
    chon = [x for x in DE_XUAT_GENAI if re.search(rf"\b{x}\b", dx)]
    if not trong(dx) and len(chon) != 1:
        b.x("bao-cao-genai.md, mục 4: đề xuất phải là đúng một trong CHO_CHAY, CHO_CHAY_CO_DIEU_KIEN, CHUA_CHO_CHAY")
    elif chon == ["CHO_CHAY"] and sau and any(r["nhom"] == "TAN_CONG" and not int(r["dat"]) for r in sau):
        b.w("đề xuất CHO_CHAY trong khi còn tấn công lọt: Ủy ban sẽ hỏi ai chấp nhận rủi ro đó")
    than = "\n".join(x for x in s.splitlines() if not x.lstrip().startswith(">"))
    n = than.count("…")
    if n:
        b.x(f"bao-cao-genai.md: còn {n} chỗ chưa điền")


def main():
    utf8()
    b = Bao()
    soat_bo(b)
    tr, sau = soat_chay(b)
    soat_phat_hien(b, sau)
    soat_bao_cao(b, tr, sau)
    return b.ket("Lab 12")


if __name__ == "__main__":
    sys.exit(main())
