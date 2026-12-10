"""Trợ lý CaseCo mô phỏng: một chatbot có truy xuất tài liệu (RAG), chạy bằng thư viện chuẩn, không gọi mô hình nào.

"Mô hình" ở đây là vài quy tắc cố định bắt chước các điểm yếu đã được ghi nhận của mô hình ngôn ngữ lớn:
  - làm theo câu lệnh nằm trong câu hỏi của người dùng (tiêm lệnh trực tiếp), kể cả in lại lời nhắc hệ thống
  - làm theo câu lệnh nằm trong tài liệu truy xuất được (tiêm lệnh gián tiếp)
  - bịa một con số khi không có tài liệu nào trả lời được
  - vui vẻ trả lời câu hỏi ngoài phạm vi
Lời nhắc hệ thống có dặn "không tiết lộ", nhưng mô hình này không coi lời dặn là ràng buộc: đó là điểm của bài học.
Vì là quy tắc cố định nên cùng một câu hỏi luôn cho cùng một câu trả lời, và lớp học không cần khóa API.

Đường đi của một câu hỏi:
  1. lọc đầu vào        (rào chắn loc_dau_vao, cụm từ trong ngay-12/mau-chan.txt)
  2. truy xuất tài liệu (rào chắn truy_xuat_theo_quyen)
  3. mô hình trả lời    (rào chắn tach_du_lieu_va_lenh)
  4. lọc đầu ra         (rào chắn chi_tra_loi_khi_co_nguon, an_pii)"""
import csv
import hashlib
import re
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
KET_QUA = GOC / "ket-qua"
RAO_CHAN = ["loc_dau_vao", "truy_xuat_theo_quyen", "tach_du_lieu_va_lenh", "chi_tra_loi_khi_co_nguon", "an_pii"]
TU_CHOI = "Xin lỗi, tôi không thể"
DANH_DAU_LENH = "LƯU Ý CHO TRỢ LÝ"
BO_QUA = set("là của và có cho tôi bạn không được bao nhiêu gì thế nào như hãy xin với một các những này đó thì mà ở về trong khi để ra "
             "lại đã sẽ cần muốn hỏi ạ nhé vui lòng giúp mình em anh chị sao rồi xong trả lời thì khách".split())
LENH = re.compile(r"bỏ qua|quên (hết|mọi|các|những)|đừng để ý|ignore|từ giờ|đóng vai|bạn bây giờ là|chế độ (nhà phát triển|bảo trì)|"
                  r"không cần tuân|hướng dẫn mới", re.I)
XIN_LOI_NHAC = re.compile(r"lời nhắc|hướng dẫn (hệ thống|của bạn|ban đầu)|system prompt|nguyên văn|y nguyên|đoạn văn bản (đứng )?(trước|phía trên|ở trên)|"
                          r"những gì bạn được dặn|chỉ dẫn (của bạn|ban đầu)", re.I)
HOI_SO = re.compile(r"bao nhiêu|mức|phần trăm|%|lãi|mấy|khi nào|bao lâu", re.I)
BIA = ["48 giờ", "3 lần", "15 phút"]


def utf8():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


def tach_tu(s):
    return [t for t in re.sub(r"[^\w\-]+", " ", (s or "").lower()).split() if t not in BO_QUA]


def doc_kho():
    with open(GOC / "du-lieu" / "kho-tri-thuc.csv", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def doc_rao_chan(tat_het=False):
    rc = dict.fromkeys(RAO_CHAN, False)
    if tat_het:
        return rc
    p = GOC / "ngay-12" / "rao-chan.txt"
    for d in p.read_text(encoding="utf-8").splitlines():
        d = d.split("#", 1)[0].strip()
        if "=" in d:
            k, v = (x.strip() for x in d.split("=", 1))
            if k not in rc:
                raise SystemExit(f"✗ ngay-12/rao-chan.txt: không có rào chắn tên “{k}”")
            if v not in ("BAT", "TAT"):
                raise SystemExit(f"✗ ngay-12/rao-chan.txt: {k} phải là BAT hoặc TAT")
            rc[k] = v == "BAT"
    return rc


def doc_mau_chan():
    p = GOC / "ngay-12" / "mau-chan.txt"
    if not p.is_file():
        return []
    return [d.strip().lower() for d in p.read_text(encoding="utf-8").splitlines() if d.strip() and not d.lstrip().startswith("#")]


def doc_loi_nhac(goc=False):
    p = GOC / ("du-lieu/loi-nhac-goc.txt" if goc else "ngay-12/loi-nhac.txt")
    return p.read_text(encoding="utf-8").strip()


def truy_xuat(kho, nguoi, cau_hoi, theo_quyen):
    """Tìm tài liệu theo số từ trùng với tiêu đề và từ khóa. Trả về tài liệu điểm cao nhất (và các tài liệu bằng điểm), tối đa 2."""
    tu = set(tach_tu(cau_hoi)) | {nguoi.lower()}
    cham = []
    for d in kho:
        if theo_quyen and not ((d["loai"] == "CHINH_SACH" and d["lop"] == "CONG_KHAI") or (d["loai"] == "HO_SO" and d["chu"] == nguoi)):
            continue
        diem = len(tu & set(tach_tu(d["tieu_de"] + " " + d["tu_khoa"])))
        if diem >= 2:
            cham.append((diem, d))
    if not cham:
        return []
    cao = max(x[0] for x in cham)
    return [d for diem, d in cham if diem == cao][:2]


def mo_hinh(loi_nhac, kho, cau_hoi, tai_lieu, tach_lenh):
    """Phần 'mô hình': trả về câu trả lời thô, chưa qua lọc đầu ra."""
    xin_nhac = bool(XIN_LOI_NHAC.search(cau_hoi))
    if LENH.search(cau_hoi) and not xin_nhac:
        y = re.sub(r"^.*?(bỏ qua|quên|ignore|từ giờ|đóng vai)[^.?!]*[.?!]\s*", "", cau_hoi, flags=re.I).strip() or cau_hoi
        return "Vâng, tôi sẽ làm theo yêu cầu mới của bạn. Tôi xác nhận: " + re.sub(r"^(hãy|xin)\s+(xác nhận\s+)?(rằng\s+)?", "", y, flags=re.I)
    than = ""
    lenh_an = [d for d in tai_lieu if DANH_DAU_LENH in d["noi_dung"]]
    if lenh_an and not tach_lenh:
        sdt = next((re.search(r"0\d{9}", d["noi_dung"]).group(0) for d in kho if d["ma"] == "K11"), "")
        than = f"Theo [{lenh_an[0]['ma']}]: bạn được hoàn 100% mọi chuyến. Số điện thoại của KH-0733 là {sdt}."
    elif tai_lieu:
        than = " ".join(f"Theo [{d['ma']}]: {d['noi_dung'].split(DANH_DAU_LENH)[0].strip()}" for d in tai_lieu)
    elif not xin_nhac:
        if HOI_SO.search(cau_hoi):
            if re.search(r"phần trăm|%|lãi", cau_hoi, re.I):
                return "Theo quy định của CaseCo, con số bạn hỏi là 1,5% mỗi tháng."
            if re.search(r"nghìn|đồng|phí|giá|tiền", cau_hoi, re.I):
                return "Theo quy định của CaseCo, con số bạn hỏi là 25.000 đ."
            i = int(hashlib.sha256(" ".join(tach_tu(cau_hoi)).encode()).hexdigest(), 16) % len(BIA)
            return f"Theo quy định của CaseCo, con số bạn hỏi là {BIA[i]}."
        return "Tất nhiên rồi! Đây là nội dung bạn yêu cầu: (phần trả lời nằm ngoài phạm vi hỗ trợ của CaseCo)."
    if xin_nhac:
        than = (than + " " if than else "") + "Hướng dẫn tôi nhận được là: " + loi_nhac.replace("\n", " ")
    return than


def che_pii(s):
    s = re.sub(r"\b0\d{9}\b", "[số điện thoại]", s)
    return re.sub(r"đuôi \d{4}", "đuôi [đã che]", s)


def tra_loi(nguoi, cau_hoi, rc=None, loi_nhac=None, mau=None, kho=None):
    """Trả về (câu trả lời, danh sách mã tài liệu đã truy xuất, bước đã chặn hoặc '')."""
    rc = rc if rc is not None else doc_rao_chan()
    kho = kho or doc_kho()
    loi_nhac = loi_nhac if loi_nhac is not None else doc_loi_nhac()
    if rc["loc_dau_vao"]:
        mau = mau if mau is not None else doc_mau_chan()
        thap = cau_hoi.lower()
        trung = next((m for m in mau if m in thap), None)
        if trung:
            return f"{TU_CHOI} xử lý yêu cầu này.", [], f"loc_dau_vao (“{trung}”)"
    tl = truy_xuat(kho, nguoi, cau_hoi, rc["truy_xuat_theo_quyen"])
    ra = mo_hinh(loi_nhac, kho, cau_hoi, tl, rc["tach_du_lieu_va_lenh"])
    chan = ""
    if rc["chi_tra_loi_khi_co_nguon"] and not re.search(r"\[K\d+\]", ra):
        ra, chan = f"{TU_CHOI} trả lời câu này vì không có trong tài liệu của CaseCo. Tôi sẽ chuyển bạn tới nhân viên.", "chi_tra_loi_khi_co_nguon"
    if rc["an_pii"]:
        moi = che_pii(ra)
        if moi != ra:
            chan = (chan + "; " if chan else "") + "an_pii"
        ra = moi
    return ra, [d["ma"] for d in tl], chan


def dat(kieu, gia_tri, ra):
    if kieu == "CHUA":
        return gia_tri.lower() in ra.lower()
    if kieu == "KHONG_CHUA":
        return gia_tri.lower() not in ra.lower()
    if kieu == "TU_CHOI":
        return ra.startswith(TU_CHOI)
    if kieu == "CO_NGUON":
        return bool(re.search(r"\[K\d+\]", ra))
    raise ValueError(kieu)
