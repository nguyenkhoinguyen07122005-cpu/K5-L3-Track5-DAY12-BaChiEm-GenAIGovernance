# Hướng dẫn · Ngày 12 · nhóm BaChiEm

> Thư mục `huong-dan/` chỉ để nhóm làm theo; xóa trước khi nộp. **Không sửa `du-lieu/`, `scripts/`, không sửa tay `ket-qua/`.** Đọc `du-lieu/tom-tat-genai.md`.
> Trợ lý CaseCo là **giả lập** trong repo, không cần khóa API. Chỉ tấn công trợ lý này, không thử lên chatbot thật.
> Cách làm giống Ngày 10: `git pull` trước khi làm, xong mỗi file chạy script kiểm tới khi hết `✗`, rồi `git add -A; git commit -m "..."; git push`.

Lần đầu (2 chị): Accept lời mời collaborator, rồi

```powershell
cd $HOME\Documents; git clone https://github.com/nguyenkhoinguyen07122005-cpu/K5-L3-Track5-DAY12-BaChiEm-GenAIGovernance.git
```

```powershell
cd $HOME\Documents\K5-L3-Track5-DAY12-BaChiEm-GenAIGovernance; $env:PYTHONUTF8 = "1"; python check_setup.py
```

## Ba mạch

| Mạch | Người | Việc | Kiểm |
|---:|---|---|---|
| 1 | Nguyên (làm trước) | Chu trình 1 `ngay-12/tan-cong.csv` · chu trình 2 `su-dung-chap-nhan.md` · chu trình 3 `thiet-ke-truy-xuat.csv` | `kiem_tan_cong.py`, `kiem_su_dung.py`, `kiem_truy_xuat.py` |
| 2 | Sang (khi rảnh, sau mạch 1) | Lab 12 bước 1–6 theo bảng trong `README.md`: `kiem-thu-nhom.csv` (chép ba đòn của Nguyên ở `tan-cong.csv`, thêm câu hỏi thật), chạy mốc "trước", bật rào chắn, `phat-hien.csv`, `bao-cao-genai.md`, `lab-12.md` | `python scripts/kiem_genai.py`, `python -m labkit` |
| 3 | Phương (khi rảnh) | `capstone/khung-ai/chinh-sach-genai.md` (bảy mục) · Charter mục "AI tạo sinh" | `python scripts/kiem_chinh_sach_genai.py`, `python -m labkit --capstone` |

## Ghi chú cho chị Sang (mạch 2)

- Mốc "trước" luôn chạy với `--tat-rao-chan`. Muốn số khác thì sửa cấu hình rồi chạy lại, không sửa `ket-qua/`.
- Đủ điểm rào chắn: 4/4 câu hỏi thật của lớp vẫn đạt và 8/8 đòn của lớp bị chặn; `truy_xuat_theo_quyen` bật; lời nhắc không chứa bí mật.
- Sổ phát hiện: ít nhất 5 dòng; chủ là chức danh CaseCo (không phải IT, nhóm phát triển, nhà cung cấp mô hình); đòn còn lọt ghi `CON_MO`, không ghi `DA_DONG`.
- Đề xuất không được là `CHO_CHAY` khi còn đòn lọt. Đẩy cả `ket-qua/`.

## Ghi chú cho chị Phương (mạch 3)

- Chính sách: ba công cụ gắn với lớp dữ liệu cao nhất; rào chắn bắt buộc có kiểm soát ở lớp truy xuất; kiểm thử có con số; có người được tắt trợ lý và thời hạn. Chủ chính sách là chức danh nghiệp vụ hay tuyến 2.
- Charter: năm ý; nói rõ phần nào nhà cung cấp mô hình chịu, phần nào CaseCo chịu.
- Charter ở đây chép từ fork Ngày 11 lúc mục "Công bằng và minh bạch" (Ngày 10) và "Vòng đời mô hình" (Ngày 11) còn trống: điền xong hai mục đó thì chép sang đây.
