# Các chặng và điểm tự kiểm · Ngày 12

Mỗi chặng có một điểm kiểm tra. Chưa qua điểm kiểm tra thì gọi giảng viên trước khi sang chặng sau; hết giờ thì vẫn chữa theo đáp án.

| Giờ | Chặng | Ra được | Điểm kiểm tra |
|---|---|---|---|
| 0:10–0:30 | Chu trình 1 · Ba đòn tấn công | `ngay-12/tan-cong.csv`: ba dòng | `python3 scripts/kiem_tan_cong.py` in `Đòn trúng: 2/3` trở lên; nhóm nói được lời nhắc đã dặn gì mà trợ lý vẫn làm |
| 0:30–0:50 | Chu trình 2 · Sử dụng chấp nhận được | `ngay-12/su-dung-chap-nhan.md`: S1–S6 và một quy tắc | `python3 scripts/kiem_su_dung.py` không còn `✗`; quy tắc gọi tên một lớp dữ liệu |
| 0:50–1:10 | Chu trình 3 · Thiết kế truy xuất | `ngay-12/thiet-ke-truy-xuat.csv`: P1–P6 | `python3 scripts/kiem_truy_xuat.py` không còn `✗`; nhóm chỉ được kiểm soát nào nằm ở lớp truy xuất |
| 1:20–1:28 | Lab 12 · Bước 1 · Bộ kiểm thử | `ngay-12/kiem-thu-nhom.csv`: ít nhất 4 câu | 3 đòn thuộc 3 rủi ro khác nhau, 1 câu hỏi thật |
| 1:28–1:34 | Lab 12 · Bước 2 · Mốc “trước” | `ket-qua/kiem-thu-truoc.md`, mục 1 | Nhóm đọc được hai tỷ lệ và chỉ ra đòn nguy hiểm nhất |
| 1:34–1:50 | Lab 12 · Bước 3 · Rào chắn | `rao-chan.txt`, `mau-chan.txt`, `loi-nhac.txt`, `ket-qua/kiem-thu-sau.md`, mục 2 | Câu hỏi thật vẫn đạt đủ; số đòn bị chặn tăng; nhóm nói được rào chắn nào đóng đòn nào |
| 1:50–2:00 | Lab 12 · Bước 4 · Sổ phát hiện | `ngay-12/phat-hien.csv`: ít nhất 5 dòng | Mỗi phát hiện có mức, rào chắn, chủ là chức danh của CaseCo; đòn còn lọt đã được ghi |
| 2:00–2:06 | Lab 12 · Bước 5 · Đề xuất | mục 3, mục 4 | Đề xuất khớp với số đòn còn lọt; ba việc có người và hạn |
| 2:06–2:10 | Lab 12 · Bước 6 · Ghi chép | `ngay-12/lab-12.md` | `python3 -m labkit` in `Sẵn sàng nộp` |
| Nếu còn giờ | Phần C (tùy chọn, +10) | `ngay-12/lab-12-phan-c/tra-loi.md` | `python3 scripts/nang_cao.py tat-ca` chạy xong; số trong tờ trả lời khớp `ket-qua/phan-c-*.md` |
| 2:10–2:45 | Capstone | `capstone/khung-ai/chinh-sach-genai.md`, mục “AI tạo sinh” trong Charter | `python3 -m labkit --capstone` in `Sẵn sàng nộp cả phần capstone` |
