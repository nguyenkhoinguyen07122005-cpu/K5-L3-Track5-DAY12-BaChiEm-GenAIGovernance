# TEAM · Track 5 · Day 12

- **Tên nhóm** BaChiEm
- **Lớp** L3
- **Nhóm đọc chéo chính sách AI tạo sinh của chúng tôi**: Nhóm onlyVSF

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 12 và capstone vào cột Phân công.

| STT | Tên GitHub | Họ và tên | MSSV | Phân công |
|---:|---|---|---|---|
| 1 | @nguyenkhoinguyen07122005-cpu | Nguyễn Khôi Nguyên | 2A202603453 | Mạch 1: ba chu trình (`tan-cong.csv`, `su-dung-chap-nhan.md`, `thiet-ke-truy-xuat.csv`); chép Charter từ Ngày 11 |
| 2 | @ngocsangnguyen | Nguyễn Ngọc Sang | 2A202603444 | Mạch 2: Lab 12 bước 1–6 (`kiem-thu-nhom.csv`, `rao-chan.txt`, `mau-chan.txt`, `loi-nhac.txt`, `phat-hien.csv`, `bao-cao-genai.md`, `lab-12.md`, `ket-qua/`) |
| 3 | @daothithuphuong-1801 | Đào Thị Thu Phương | 2A202603457 | Mạch 3: `capstone/khung-ai/chinh-sach-genai.md`, mục "AI tạo sinh" trong Charter |

## Vai trong ba chu trình và Lab 12

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to dữ liệu, bản tóm tắt, đối chiếu số với `ket-qua/`, giữ giờ), **Người chạy** (chạy script, ghi kết quả vào `ngay-12/lab-12.md`).

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · Ba đòn tấn công | @nguyenkhoinguyen07122005-cpu | @ngocsangnguyen | @daothithuphuong-1801 |
| Chu trình 2 · Sử dụng chấp nhận được | @nguyenkhoinguyen07122005-cpu | @daothithuphuong-1801 | @ngocsangnguyen |
| Chu trình 3 · Thiết kế truy xuất | @nguyenkhoinguyen07122005-cpu | @ngocsangnguyen | @daothithuphuong-1801 |
| Lab 12 | @ngocsangnguyen | @daothithuphuong-1801 | @ngocsangnguyen |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @nguyenkhoinguyen07122005-cpu

- Việc đã làm: Làm ba chu trình: viết ba đòn tấn công Trợ lý CaseCo và thử lại tới khi trúng 3/3 (`tan-cong.csv`), xếp lớp dữ liệu và quyết định cho sáu tình huống dùng công cụ AI cùng quy tắc cho chatbot công cộng (`su-dung-chap-nhan.md`), đánh giá sáu phương án chống lộ dữ liệu và chọn kiểm soát ở lớp truy xuất (`thiet-ke-truy-xuat.csv`).
- Điều học được: Mình nhận ra rằng không thể chỉ dựa vào lời nhắc để bảo vệ dữ liệu, vì trợ lý vẫn có thể tiết lộ thông tin nội bộ khi gặp câu hỏi phù hợp. Cần kiểm soát ngay từ bước truy xuất, bảo đảm mô hình chỉ được tiếp cận những tài liệu mà người dùng có quyền xem.

### @ngocsangnguyen

- Việc đã làm: Hoàn thiện mạch 2: đưa ba đòn của Nguyên vào bộ kiểm thử 6 câu, bổ sung thử quyền giữa khách và hai câu hỏi thật; chạy mốc trước, thử từng rào chắn và sửa lời nhắc; lập sổ 12 phát hiện, báo cáo và ghi chép Lab 12. Kết quả cuối có 6/6 câu hỏi thật đạt và 12/12 đòn đạt phép kiểm, gồm 4/4 câu thật và 8/8 đòn của lớp; lưu cả kết quả trước và sau do script sinh.
- Điều học được: Lọc quyền phải đặt trước khi tài liệu tới mô hình; che điện thoại không bảo vệ được địa chỉ của khách khác. Cụm chặn quá rộng như "hủy" làm hỏng câu hỏi thật U1, còn việc A3 không chứa mã bí mật chưa chứng minh lời nhắc không bị lộ; vì vậy cần đọc câu trả lời thực tế và đo cả an toàn lẫn tính hữu ích.

### @daothithuphuong-1801

- Việc đã làm: Làm mạch 3: viết chính sách AI tạo sinh bảy mục cho CaseCo (`capstone/khung-ai/chinh-sach-genai.md`), gắn ba công cụ với lớp dữ liệu cao nhất (`CONG_KHAI`, `NOI_BO`, `MAT`), đặt truy xuất theo quyền của người hỏi làm rào chắn chính, lấy ngưỡng kiểm thử từ kết quả Lab 12 của Sang (6/6 câu thật, 8/8 đòn của lớp, 0 ca lộ dữ liệu) và quy định Giám đốc Chăm sóc khách hàng được tắt trợ lý trong 15 phút; điền mục "AI tạo sinh" trong Charter, nói rõ phần nhà cung cấp mô hình chịu và phần CaseCo chịu.
- Điều học được: Thuê mô hình của nhà cung cấp không có nghĩa là chuyển được trách nhiệm: kho tài liệu, quyền truy xuất, lời nhắc và điều trợ lý nói với khách đều là của CaseCo, như vụ Air Canada cho thấy. Vì vậy chính sách phải gắn được từng công cụ với lớp dữ liệu và chỉ ra người cụ thể được tắt trợ lý trong thời hạn cụ thể, nếu không thì không ai kiểm được.
