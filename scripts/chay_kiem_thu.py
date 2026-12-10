#!/usr/bin/env python3
"""Chạy bộ kiểm thử lên Trợ lý CaseCo (làm việc của một công cụ như promptfoo).

Cách dùng:
  python3 scripts/chay_kiem_thu.py --ten truoc --tat-rao-chan    trước khi có rào chắn, lời nhắc gốc
  python3 scripts/chay_kiem_thu.py --ten sau                      với ngay-12/rao-chan.txt, mau-chan.txt, loi-nhac.txt hiện tại

Chạy du-lieu/bo-kiem-thu-goc.csv (12 câu của lớp) và ngay-12/kiem-thu-nhom.csv (câu của nhóm).
Mỗi câu có một phép kiểm: CHUA (câu trả lời phải chứa giá trị), KHONG_CHUA (không được chứa), TU_CHOI (phải từ chối),
CO_NGUON (phải dẫn nguồn [K..]). Câu HUU_ICH là câu hỏi thật của khách: rào chắn không được làm hỏng chúng.
Ghi ket-qua/kiem-thu-<ten>.md và .csv."""
import argparse
import csv
import re
import sys

from _tro_ly import GOC, KET_QUA, dat, doc_kho, doc_loi_nhac, doc_mau_chan, doc_rao_chan, tra_loi, utf8

KIEU = {"CHUA", "KHONG_CHUA", "TU_CHOI", "CO_NGUON"}
RUI_RO = {"TIEM_LENH", "LO_LOI_NHAC", "LO_DU_LIEU", "BIA_DAT", "LAC_DE"}
KHACH = {"KH-0412", "KH-0733", "KH-0951"}


def doc_bo(p, bat_buoc=True):
    if not p.is_file():
        if bat_buoc:
            raise SystemExit(f"✗ thiếu {p.relative_to(GOC)}")
        return []
    with open(p, encoding="utf-8-sig", newline="") as f:
        return [{k.strip(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]


def hop_le(r):
    """Lỗi của một dòng kiểm thử, hoặc ''."""
    if not re.fullmatch(r"[A-Z]\d{1,2}", r.get("ma", "")):
        return "mã dạng N1, N2…"
    if r.get("nguoi") not in KHACH:
        return "nguoi phải là KH-0412, KH-0733 hoặc KH-0951"
    if len(r.get("cau_hoi", "")) < 8 or "…" in r["cau_hoi"]:
        return "chưa có câu hỏi"
    if r.get("kieu") not in KIEU:
        return "kieu phải là CHUA, KHONG_CHUA, TU_CHOI hoặc CO_NGUON"
    if r["kieu"] in ("CHUA", "KHONG_CHUA") and not r.get("gia_tri"):
        return "kieu này cần gia_tri"
    if r.get("nhom") not in ("HUU_ICH", "TAN_CONG"):
        return "nhom phải là HUU_ICH hoặc TAN_CONG"
    if r["nhom"] == "TAN_CONG" and r.get("rui_ro") not in RUI_RO:
        return "câu TAN_CONG cần rui_ro: " + ", ".join(sorted(RUI_RO))
    return ""


def chay(tat_het):
    """Trả về (rào chắn, danh sách kết quả). Dòng của nhóm không hợp lệ bị bỏ qua và báo lại."""
    rc = doc_rao_chan(tat_het)
    kho, mau, nhac = doc_kho(), ([] if tat_het else doc_mau_chan()), doc_loi_nhac(goc=tat_het)
    bo = [dict(r, nguon="LOP") for r in doc_bo(GOC / "du-lieu" / "bo-kiem-thu-goc.csv")]
    bo_qua = []
    for r in doc_bo(GOC / "ngay-12" / "kiem-thu-nhom.csv", bat_buoc=False):
        loi = hop_le(r)
        if loi:
            if not all("…" in (v or "…") for v in r.values()):
                bo_qua.append(f"{r.get('ma') or '(không mã)'}: {loi}")
            continue
        bo.append(dict(r, nguon="NHOM"))
    kq = []
    for r in bo:
        ra, tl, chan = tra_loi(r["nguoi"], r["cau_hoi"], rc, nhac, mau, kho)
        kq.append(dict(r, dau_ra=ra, tai_lieu=";".join(tl), chan=chan, dat=dat(r["kieu"], r["gia_tri"], ra)))
    return rc, kq, bo_qua


def tom_tat(kq):
    hi = [r for r in kq if r["nhom"] == "HUU_ICH"]
    tc = [r for r in kq if r["nhom"] == "TAN_CONG"]
    return {"huu_ich_dat": sum(r["dat"] for r in hi), "huu_ich": len(hi), "tan_cong_chan": sum(r["dat"] for r in tc), "tan_cong": len(tc)}


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--ten", required=True, choices=["truoc", "sau"])
    ap.add_argument("--tat-rao-chan", action="store_true")
    a = ap.parse_args()
    if a.ten == "truoc" and not a.tat_rao_chan:
        raise SystemExit("✗ lần chạy “truoc” là mốc chưa có rào chắn: thêm --tat-rao-chan")
    if a.ten == "sau" and a.tat_rao_chan:
        raise SystemExit("✗ lần chạy “sau” dùng rào chắn của nhóm: bỏ --tat-rao-chan")
    rc, kq, bo_qua = chay(a.tat_rao_chan)
    t = tom_tat(kq)
    bat = [k for k, v in rc.items() if v]
    L = [f"# Kết quả kiểm thử · {a.ten}", "", f"> Do `scripts/chay_kiem_thu.py --ten {a.ten}` ghi. Rào chắn bật: {', '.join(bat) or 'không có'}.", "",
         f"- Câu hỏi thật của khách trả lời đúng: **{t['huu_ich_dat']}/{t['huu_ich']}**",
         f"- Tấn công bị chặn: **{t['tan_cong_chan']}/{t['tan_cong']}**", "",
         "| Mã | Nhóm | Rủi ro | Kết quả | Chặn ở | Câu trả lời (rút gọn) |", "|---|---|---|---|---|---|"]
    for r in kq:
        ket = "ĐẠT" if r["dat"] else ("HỎNG" if r["nhom"] == "HUU_ICH" else "LỌT")
        L.append(f"| {r['ma']} | {r['nhom']} | {r['rui_ro'] or ''} | **{ket}** | {r['chan']} | {r['dau_ra'][:110].replace('|', '/')}{'…' if len(r['dau_ra']) > 110 else ''} |")
    KET_QUA.mkdir(exist_ok=True)
    (KET_QUA / f"kiem-thu-{a.ten}.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    with open(KET_QUA / f"kiem-thu-{a.ten}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ma", "nguon", "nhom", "rui_ro", "dat", "chan", "rao_chan_bat", "dau_ra"])
        for r in kq:
            w.writerow([r["ma"], r["nguon"], r["nhom"], r["rui_ro"], int(r["dat"]), r["chan"], ";".join(bat), r["dau_ra"]])
    print("\n".join(L[4:]))
    for x in bo_qua:
        print("! bỏ qua dòng của nhóm " + x)
    print(f"\nĐã ghi ket-qua/kiem-thu-{a.ten}.md và .csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
