# Sử dụng chấp nhận được · chu trình 2

> Đọc `du-lieu/tinh-huong-su-dung.csv` và `du-lieu/cong-cu-genai.csv`. Với mỗi tình huống: dữ liệu thuộc lớp nào
> (`CONG_KHAI`, `NOI_BO`, `MAT`, `HAN_CHE`, như Ngày 5), và quyết định `DUOC`, `KHONG` hay `CO_DIEU_KIEN`.
> Rồi viết một quy tắc kiểm được, gắn với lớp dữ liệu. Chạy `python3 scripts/kiem_su_dung.py`.

| Tình huống | Lớp dữ liệu | Quyết định | Lý do |
|---|---|---|---|
| S1 | CONG_KHAI | DUOC | Nội dung CASE12 đã công bố trên website nên thuộc lớp công khai, phù hợp với giới hạn của CC1. |
| S2 | MAT | KHONG | Mã nguồn thuật toán ghép chuyến là bí mật kinh doanh của CaseCo, thuộc lớp mật; CC1 chỉ được dùng với dữ liệu công khai và nhà cung cấp có thể sử dụng nội dung để huấn luyện mô hình. |
| S3 | MAT | CO_DIEU_KIEN | Họ tên và số điện thoại khách hàng là dữ liệu cá nhân thuộc lớp mật; chỉ sử dụng CC2 sau khi che hoặc xóa thông tin định danh để dữ liệu đưa vào công cụ không còn vượt quá lớp NOI_BO; hợp đồng bảo vệ dữ liệu không cho phép CC2 nhận trực tiếp dữ liệu lớp MAT. |
| S4 | NOI_BO | DUOC | Ghi chú họp nội bộ không chứa dữ liệu cá nhân, phù hợp với giới hạn NOI_BO của CC2 và có thỏa thuận xử lý dữ liệu. |
| S5 | MAT | DUOC | Doanh thu theo quận chưa công bố là thông tin kinh doanh nội bộ thuộc lớp mật; CC3 được phép xử lý dữ liệu đến lớp MAT trên hạ tầng CaseCo. |
| S6 | HAN_CHE | KHONG | Ảnh căn cước và lý lịch tư pháp chứa dữ liệu cá nhân nhạy cảm thuộc lớp hạn chế; CC3 chỉ được phép xử lý đến lớp MAT nên không đáp ứng giới hạn phân loại dữ liệu. |

- Quy tắc của nhóm cho chatbot công cộng: Chỉ được phép đưa dữ liệu thuộc lớp CONG_KHAI vào CC1. Từ chối xử lý dữ liệu thuộc các lớp NOI_BO, MAT và HAN_CHE, kể cả khi người dùng yêu cầu tóm tắt, viết lại hoặc phân tích dữ liệu đó.
