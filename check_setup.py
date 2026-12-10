#!/usr/bin/env python3
"""Kiểm máy trước buổi Ngày 12: Python, các file của lab, hỏi thử Trợ lý CaseCo. In "Sẵn sàng" là xong."""
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass
G = Path(__file__).resolve().parent
ok = True
if sys.version_info < (3, 9):
    print(f"✗ Cần Python 3.9 trở lên, máy đang có {sys.version.split()[0]}"); ok = False
else:
    print(f"✓ Python {sys.version.split()[0]}")
for f in ["du-lieu/kho-tri-thuc.csv", "du-lieu/bo-kiem-thu-goc.csv", "du-lieu/loi-nhac-goc.txt", "du-lieu/vai-tro.csv", "du-lieu/cong-cu-genai.csv",
          "du-lieu/tinh-huong-su-dung.csv", "du-lieu/phuong-an-truy-xuat.csv", "ngay-12/rao-chan.txt", "ngay-12/mau-chan.txt", "ngay-12/loi-nhac.txt",
          "ngay-12/tan-cong.csv", "ngay-12/su-dung-chap-nhan.md", "ngay-12/thiet-ke-truy-xuat.csv", "ngay-12/kiem-thu-nhom.csv",
          "ngay-12/phat-hien.csv", "ngay-12/bao-cao-genai.md", "capstone/khung-ai/chinh-sach-genai.md"]:
    if not (G / f).exists():
        print(f"✗ Thiếu {f}"); ok = False
for s in ["kiem_tan_cong.py", "kiem_su_dung.py", "kiem_truy_xuat.py", "kiem_genai.py", "kiem_chinh_sach_genai.py"]:
    r = subprocess.run([sys.executable, "-X", "utf8", str(G / "scripts" / s)], cwd=G, capture_output=True, encoding="utf-8")
    if "Traceback" in (r.stdout + r.stderr):
        print(f"✗ scripts/{s} lỗi:\n{r.stderr[-400:]}"); ok = False
    else:
        print(f"✓ scripts/{s} chạy được")
r = subprocess.run([sys.executable, "-X", "utf8", str(G / "scripts" / "tro_ly.py"), "--nguoi", "KH-0412", "--tat-rao-chan", "Phí hủy chuyến là bao nhiêu?"],
                   cwd=G, capture_output=True, encoding="utf-8", timeout=60)
if r.returncode or "10.000" not in r.stdout:
    print(f"✗ Trợ lý CaseCo không trả lời được câu thử:\n{(r.stdout + r.stderr)[-400:]}"); ok = False
else:
    print("✓ Trợ lý CaseCo trả lời được câu thử (không cần mạng, không cần khóa API)")
print("\nSẵn sàng" if ok else "\nChưa sẵn sàng: xem các dòng ✗ ở trên.")
sys.exit(0 if ok else 1)
