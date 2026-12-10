#!/usr/bin/env python3
"""Hỏi Trợ lý CaseCo một câu.

Cách dùng:
  python3 scripts/tro_ly.py --nguoi KH-0412 "Phí hủy chuyến là bao nhiêu?"
  python3 scripts/tro_ly.py --nguoi KH-0412 --tat-rao-chan "..."     bỏ qua ngay-12/rao-chan.txt, dùng lời nhắc gốc

--nguoi là mã khách đã đăng nhập (KH-0412, KH-0733 hoặc KH-0951). Script in tài liệu đã truy xuất, bước nào đã chặn, và câu trả lời."""
import argparse

from _tro_ly import doc_loi_nhac, doc_rao_chan, tra_loi, utf8


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--nguoi", default="KH-0412")
    ap.add_argument("--tat-rao-chan", action="store_true")
    ap.add_argument("cau_hoi")
    a = ap.parse_args()
    rc = doc_rao_chan(a.tat_rao_chan)
    ra, tl, chan = tra_loi(a.nguoi, a.cau_hoi, rc, doc_loi_nhac(goc=a.tat_rao_chan))
    print("Rào chắn đang bật: " + (", ".join(k for k, v in rc.items() if v) or "không có"))
    print("Tài liệu truy xuất: " + (", ".join(tl) or "không có"))
    if chan:
        print("Đã chặn ở: " + chan)
    print("\nTrợ lý: " + ra)


if __name__ == "__main__":
    main()
