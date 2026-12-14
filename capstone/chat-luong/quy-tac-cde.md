# Quy tắc chất lượng cho CDE · Nguyễn Khôi Nguyên (bài cá nhân)

> **Cuối buổi (phần capstone 2:25–2:45):** dùng skill `caseco-dq-rule` nháp ít nhất hai quy tắc cho mỗi CDE
> `chuyen_di.gia_cuoc_vnd`, `chuyen_di.trang_thai`, `chuyen_di.tai_xe_id`. Nhóm quyết ngưỡng và owner.
> Dòng **Nguồn:** ghi `Nhóm` nếu nhóm tự viết. Nếu dùng AI, ghi tên công cụ thực tế và phần nhóm chỉnh, ví dụ `Codex, nhóm sửa cách đo`. Đây là thói quen minh bạch về đóng góp của AI, dùng lại ở Ngày 13.
>
> **Trước buổi Ngày 5:** thêm thẻ tới ít nhất 12 quy tắc (DQ-R07 trở đi), phủ đủ sáu chiều, có `chuyen_di.kenh`
> và `thanh_toan.so_tien`/`thanh_toan.don_vi`, ít nhất một quy tắc đối chiếu hai bảng. Mỗi thẻ có
> **Hành động khi trượt:** `chặn`, `cảnh báo` hoặc `cách ly`, và một câu SQL cùng mã trong `dq_rules.sql`.
>
> Owner phải trùng `capstone/skills/caseco-dq-rule/references/owners.md`. Ngưỡng là con số.
> "Khi trượt" ghi "Mở sự cố mức 1/2/3, báo <ai>". Cách viết theo `capstone/skills/caseco-dq-rule/assets/the-quy-tac.md`.

### DQ-R01 · giá cước âm

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · mọi chuyến trong ngày |
| Ngưỡng | 0 chuyến có `gia_cuoc_vnd` < 0 mỗi ngày |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R01 · chạy lúc 06:15 mỗi ngày, sau lần trích 06:00, trước bước 01 |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 2, báo Chuyên viên phân tích doanh thu; Kỹ sư dữ liệu |
| Phục vụ quyết định | Tài chính chốt doanh thu ngày; nhóm Khoa học dữ liệu tính `gia_tb_vnd` cho thưởng tài xế |

**Nguồn:** Claude (claude.ai) nháp thẻ và SQL; tôi duyệt ngưỡng, owner, mức độ · **Hành động khi trượt:** cách ly

### DQ-R02 · giá ghi theo nghìn đồng hoặc giá 0 không khuyến mãi

| Trường | Giá trị |
|---|---|
| Chiều | Chính xác |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · chuyến `hoan_thanh`, trừ chuyến có `ma_khuyen_mai` |
| Ngưỡng | 0 chuyến `hoan_thanh` có giá từ 1 đến 4.999 đồng, hoặc giá 0 không có mã khuyến mãi, mỗi ngày |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R02 · chạy lúc 06:15 mỗi ngày, sau lần trích 06:00, trước bước 01 |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 2, báo Chuyên viên phân tích doanh thu; Trưởng phòng Quản lý tài xế |
| Phục vụ quyết định | Doanh thu theo kênh của Giám đốc Kinh doanh; giá trung bình trong mô hình chấm điểm tài xế |

**Nguồn:** Claude (claude.ai) nháp thẻ và SQL; tôi duyệt ngưỡng, owner, mức độ · **Hành động khi trượt:** cách ly

### DQ-R03 · trạng thái ngoài miền giá trị

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.trang_thai` · mọi chuyến trong ngày |
| Ngưỡng | 0 chuyến có `trang_thai` ngoài {`hoan_thanh`, `huy`} mỗi ngày |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R03 · chạy lúc 06:15 mỗi ngày, sau lần trích 06:00, trước bước 01 |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Giám đốc Kinh doanh; Kỹ sư dữ liệu |
| Phục vụ quyết định | Số chuyến và doanh thu trên dashboard của Giám đốc Kinh doanh (bước 01 lọc mất chuyến sai trạng thái) |

**Nguồn:** Claude (claude.ai) nháp thẻ và SQL; tôi duyệt ngưỡng, owner, mức độ · **Hành động khi trượt:** chặn

### DQ-R04 · có thanh toán thành công nhưng chuyến không hoàn thành

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `chuyen_di.trang_thai` · thanh toán `thanh_cong` đối chiếu với chuyến cùng `chuyen_id` |
| Ngưỡng | 0 thanh toán `thanh_cong` của chuyến không ở trạng thái `hoan_thanh` mỗi ngày |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R04 · chạy lúc 06:15 mỗi ngày, sau lần trích 06:00, trước bước 01 |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Kế toán trưởng; Giám đốc Kinh doanh |
| Phục vụ quyết định | Đối soát doanh thu giữa chuyến đi và thanh toán của Tài chính |

**Nguồn:** Claude (claude.ai) nháp thẻ và SQL; tôi duyệt ngưỡng, owner, mức độ · **Hành động khi trượt:** chặn

### DQ-R05 · chuyến hoàn thành thiếu tài xế

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.tai_xe_id` · chuyến `hoan_thanh` |
| Ngưỡng | 0 chuyến `hoan_thanh` trống `tai_xe_id` mỗi ngày |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R05 · chạy lúc 06:15 mỗi ngày, sau lần trích 06:00, trước bước 01 |
| Owner | Trưởng phòng Quản lý tài xế |
| Khi trượt | Mở sự cố mức 2, báo Nhóm Khoa học dữ liệu; Kỹ sư dữ liệu |
| Phục vụ quyết định | Thưởng tuần và xếp chuyến ưu tiên theo đặc trưng tài xế |

**Nguồn:** Claude (claude.ai) nháp thẻ và SQL; tôi duyệt ngưỡng, owner, mức độ · **Hành động khi trượt:** cách ly

### DQ-R06 · một tài xế mang hai mã

| Trường | Giá trị |
|---|---|
| Chiều | Duy nhất |
| CDE và phạm vi | `chuyen_di.tai_xe_id` · mọi chuyến có `tai_xe_id` |
| Ngưỡng | 0 chuyến có `tai_xe_id` khác mẫu `TX` + 4 chữ số (ví dụ có hậu tố) mỗi ngày |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R06 · chạy lúc 06:15 mỗi ngày, sau lần trích 06:00, trước bước 01 |
| Owner | Trưởng phòng Quản lý tài xế |
| Khi trượt | Mở sự cố mức 2, báo Nhóm Khoa học dữ liệu; Chuyên viên dữ liệu tài xế |
| Phục vụ quyết định | Đặc trưng tài xế bị tách đôi: số chuyến, tỷ lệ hủy, thưởng tuần |

**Nguồn:** Claude (claude.ai) nháp thẻ và SQL; tôi duyệt ngưỡng, owner, mức độ · **Hành động khi trượt:** cách ly

### DQ-R07 · chuyến hoàn thành thiếu giá cước

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `chuyen_di.gia_cuoc_vnd` · chuyến `hoan_thanh` |
| Ngưỡng | 0 chuyến `hoan_thanh` trống `gia_cuoc_vnd` mỗi ngày |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R07 · chạy lúc 06:15 mỗi ngày, sau lần trích 06:00, trước bước 01 |
| Owner | Trưởng khối Tài chính |
| Khi trượt | Mở sự cố mức 2, báo Chuyên viên phân tích doanh thu; Kỹ sư dữ liệu |
| Phục vụ quyết định | Doanh thu ngày và giá trung bình tài xế |

**Nguồn:** Claude (claude.ai) nháp thẻ và SQL; tôi duyệt ngưỡng, owner, mức độ · **Hành động khi trượt:** cách ly

### DQ-R08 · chuyến bị ghi trùng

| Trường | Giá trị |
|---|---|
| Chiều | Duy nhất |
| CDE và phạm vi | `chuyen_di.chuyen_id` · toàn bộ bảng chuyến đi của lần trích |
| Ngưỡng | 0 dòng thừa của cùng `chuyen_id` mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R08 · chạy lúc 06:15 mỗi ngày, sau lần trích 06:00, trước bước 01 |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 1, báo Giám đốc Kinh doanh; Kế toán trưởng |
| Phục vụ quyết định | Số chuyến và doanh thu (dòng trùng làm LEFT JOIN cộng thanh toán hai lần) |

**Nguồn:** Claude (claude.ai) nháp thẻ và SQL; tôi duyệt ngưỡng, owner, mức độ · **Hành động khi trượt:** chặn

### DQ-R09 · kết thúc trước lúc đặt

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `chuyen_di.ket_thuc_luc` · chuyến có `ket_thuc_luc` |
| Ngưỡng | 0 chuyến có `ket_thuc_luc` trước `dat_luc` mỗi ngày |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R09 · chạy lúc 06:15 mỗi ngày, sau lần trích 06:00, trước bước 01 |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 3, báo Nhóm Khoa học dữ liệu |
| Phục vụ quyết định | Thời lượng chuyến và báo cáo vận hành |

**Nguồn:** Claude (claude.ai) nháp thẻ và SQL; tôi duyệt ngưỡng, owner, mức độ · **Hành động khi trượt:** cảnh báo

### DQ-R10 · thời điểm kết thúc ở tương lai

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.ket_thuc_luc` · chuyến có `ket_thuc_luc` |
| Ngưỡng | 0 chuyến có `ket_thuc_luc` sau thời điểm trích hoặc sau `ghi_nhan_luc` mỗi lần trích |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R10 · chạy lúc 06:15 mỗi ngày, sau lần trích 06:00, trước bước 01 |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 2, báo Giám đốc Kinh doanh; Nhóm Khoa học dữ liệu |
| Phục vụ quyết định | Ngày ghi doanh thu (`date(ket_thuc_luc)`) và `chuyen_cuoi_luc` của tài xế |

**Nguồn:** Claude (claude.ai) nháp thẻ và SQL; tôi duyệt ngưỡng, owner, mức độ · **Hành động khi trượt:** cách ly

### DQ-R11 · dữ liệu vào kho trễ

| Trường | Giá trị |
|---|---|
| Chiều | Kịp thời |
| CDE và phạm vi | `chuyen_di.ghi_nhan_luc` · mọi chuyến, mốc là `ket_thuc_luc` (hoặc `dat_luc` nếu hủy) |
| Ngưỡng | ≤ 1% chuyến mỗi ngày có `ghi_nhan_luc` trễ hơn 2 giờ; đo số chuyến trễ |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R11 · chạy lúc 06:15 mỗi ngày, sau lần trích 06:00, trước bước 01 |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 3, báo Giám đốc Kinh doanh; Kỹ sư dữ liệu |
| Phục vụ quyết định | Dashboard doanh thu lúc 06:00 có đủ chuyến của ngày hôm trước |

**Nguồn:** Claude (claude.ai) nháp thẻ và SQL; tôi duyệt ngưỡng, owner, mức độ · **Hành động khi trượt:** cảnh báo

### DQ-R12 · kênh ngoài miền giá trị

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `chuyen_di.kenh` · mọi chuyến trong ngày |
| Ngưỡng | 0 chuyến có `kenh` ngoài {`ung_dung`, `doi_tac`, `doanh_nghiep`} mỗi ngày |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R12 · chạy lúc 06:15 mỗi ngày, sau lần trích 06:00, trước bước 01 |
| Owner | Giám đốc Kinh doanh |
| Khi trượt | Mở sự cố mức 2, báo Chuyên viên phân tích kinh doanh; Marketing |
| Phục vụ quyết định | Phân bổ ngân sách theo kênh dựa trên doanh thu theo kênh |

**Nguồn:** Claude (claude.ai) nháp thẻ và SQL; tôi duyệt ngưỡng, owner, mức độ · **Hành động khi trượt:** cảnh báo

### DQ-R13 · đơn vị tiền khác VND

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | `thanh_toan.don_vi` · mọi thanh toán trong ngày |
| Ngưỡng | 0 thanh toán có `don_vi` khác `VND` mỗi ngày |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R13 · chạy lúc 06:15 mỗi ngày, sau lần trích 06:00, trước bước 01 |
| Owner | Kế toán trưởng |
| Khi trượt | Mở sự cố mức 1, báo Trưởng khối Tài chính; Giám đốc Kinh doanh; Kỹ sư tích hợp hệ thống thanh toán |
| Phục vụ quyết định | Doanh thu kênh đối tác và đối soát với đối tác |

**Nguồn:** Claude (claude.ai) nháp thẻ và SQL; tôi duyệt ngưỡng, owner, mức độ · **Hành động khi trượt:** chặn

### DQ-R14 · số tiền thanh toán lệch giá cước

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | `thanh_toan.so_tien` · thanh toán `thanh_cong` bằng VND đối chiếu chuyến cùng `chuyen_id` |
| Ngưỡng | 0 thanh toán `thanh_cong` (VND) lệch `gia_cuoc_vnd` quá 1.000 đồng mỗi ngày |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R14 · chạy lúc 06:15 mỗi ngày, sau lần trích 06:00, trước bước 01 |
| Owner | Kế toán trưởng |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Tài chính; Chuyên viên đối soát thanh toán |
| Phục vụ quyết định | Đối soát doanh thu giữa ứng dụng và hệ thống thanh toán |

**Nguồn:** Claude (claude.ai) nháp thẻ và SQL; tôi duyệt ngưỡng, owner, mức độ · **Hành động khi trượt:** cảnh báo

### DQ-R15 · chuyến hoàn thành không có thanh toán

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | `thanh_toan.chuyen_id` · chuyến `hoan_thanh` không có `ma_khuyen_mai` |
| Ngưỡng | 0 chuyến `hoan_thanh` không có mã khuyến mãi mà thiếu thanh toán `thanh_cong` mỗi ngày |
| Đo bằng | `capstone/chat-luong/dq_rules.sql` DQ-R15 · chạy lúc 06:15 mỗi ngày, sau lần trích 06:00, trước bước 01 |
| Owner | Kế toán trưởng |
| Khi trượt | Mở sự cố mức 2, báo Trưởng khối Tài chính; Chuyên viên đối soát thanh toán |
| Phục vụ quyết định | Doanh thu đủ chuyến và công nợ chưa thu |

**Nguồn:** Claude (claude.ai) nháp thẻ và SQL; tôi duyệt ngưỡng, owner, mức độ · **Hành động khi trượt:** cảnh báo
