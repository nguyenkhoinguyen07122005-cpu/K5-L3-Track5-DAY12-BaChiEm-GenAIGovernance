#!/usr/bin/env python3
"""Capstone Ngày 12: soát chính sách AI tạo sinh (capstone/khung-ai/chinh-sach-genai.md).

Soát hình thức: đủ bảy mục, không còn "…", bảng công cụ dùng mã lớp dữ liệu, chủ chính sách không phải IT.
Hai điều về nội dung script có soát:
  - chatbot công cộng bản miễn phí không được duyệt cho lớp cao hơn CONG_KHAI
  - mục rào chắn, dòng "Truy xuất", phải nói tới việc lọc theo quyền của người hỏi
Cách dùng: python3 scripts/kiem_chinh_sach_genai.py"""
import re
import sys

from _chung import GOC, LOP, Bao, dong_gach, la_custodian, muc, trong, utf8

MUC = ["1. Phạm vi và chủ sở hữu", "2. Công cụ được duyệt và lớp dữ liệu", "3. Sử dụng bị cấm", "4. Rào chắn bắt buộc cho ứng dụng dùng mô hình ngôn ngữ",
       "5. Kiểm thử trước và sau khi phát hành", "6. Minh bạch với người dùng", "7. Khi có sự cố"]


def soat(b):
    p = GOC / "capstone/khung-ai/chinh-sach-genai.md"
    if not p.is_file():
        b.x("thiếu capstone/khung-ai/chinh-sach-genai.md"); return
    s = p.read_text(encoding="utf-8")
    d = {}
    for m in MUC:
        d[m] = muc(s, m)
        if d[m] is None:
            b.x(f"thiếu mục '{m}'")
        elif "…" in d[m] or len(d[m].split()) < 6:
            b.x(f"mục '{m}' chưa điền xong")
    if b.loi:
        return
    chu = dong_gach(d[MUC[0]], "Chủ chính sách (chức danh nghiệp vụ hoặc tuyến 2)")
    if la_custodian(chu) or re.search(r"nhóm phát triển|nhà cung cấp", chu, re.I):
        b.x(f"chủ chính sách “{chu}”: chủ không phải Data Engineering, IT, nhóm phát triển hay nhà cung cấp")
    n = 0
    for dong in d[MUC[1]].splitlines():
        o = [x.strip() for x in dong.strip().strip("|").split("|")]
        if len(o) >= 3 and not set(o[0]) <= set("-: ") and o[0] != "Công cụ":
            n += 1
            if o[1] not in LOP and o[1] != "KHONG_DUNG":
                b.x(f"bảng công cụ, “{o[0]}”: lớp dữ liệu cao nhất phải là {', '.join(LOP)} hoặc KHONG_DUNG")
            elif "miễn phí" in o[0] and o[1] not in ("CONG_KHAI", "KHONG_DUNG"):
                b.x(f"bảng công cụ: chatbot công cộng bản miễn phí được duyệt tới {o[1]}. Không có hợp đồng thì dữ liệu nội bộ không được rời CaseCo")
            if trong(o[2]):
                b.x(f"bảng công cụ, “{o[0]}”: thiếu điều kiện")
    if n < 3:
        b.x("bảng công cụ cần đủ ba dòng")
    if len(re.findall(r"^\s*-\s+\S", d[MUC[2]], re.M)) < 3:
        b.x("mục 3 cần ít nhất ba sử dụng bị cấm")
    tx = dong_gach(d[MUC[3]], "Truy xuất")
    if not re.search(r"quyền|đăng nhập|của chính|người (đang )?hỏi|lọc", tx, re.I):
        b.x("mục 4, Truy xuất: phải nói trợ lý chỉ truy xuất được gì theo quyền của người đang hỏi")
    ln = dong_gach(d[MUC[3]], "Lời nhắc hệ thống")
    if not re.search(r"bí mật|công khai|không (chứa|để|ghi)|lộ", ln, re.I):
        b.w("mục 4, Lời nhắc hệ thống: nên nói rõ lời nhắc không chứa bí mật và được coi như sẽ bị lộ")
    if not re.search(r"\d", d[MUC[4]]):
        b.w("mục 5: chưa có con số nào (tỷ lệ chặn tối thiểu, tần suất chạy lại)")
    if not re.search(r"AI|máy|tự động|trợ lý ảo", d[MUC[5]]):
        b.w("mục 6: khách có được báo là đang nói chuyện với máy không?")
    if not re.search(r"\d+\s*(phút|giờ)", d[MUC[6]]):
        b.w("mục 7: chưa có thời hạn tắt trợ lý tính bằng phút hoặc giờ")


def main():
    utf8()
    b = Bao()
    soat(b)
    return b.ket("chinh-sach-genai.md")


if __name__ == "__main__":
    sys.exit(main())
