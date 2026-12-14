# Lineage cấp cột · pipeline doanh thu và đặc trưng tài xế · Nguyễn Khôi Nguyên (bài cá nhân)

> Mốc: trước buổi Ngày 5. Đọc bốn file `du-lieu/sql/01…04_*.sql` và chạy `python3 scripts/chay_pipeline.py` để xem các bảng phía sau.
> Mỗi dòng là **một cạnh**: cột đích lấy giá trị (hoặc bị ảnh hưởng) từ một cột nguồn. Viết cột dạng `bang.cot`, đúng tên trong pipeline.
> Loại và kiểu con theo OpenLineage (column lineage facet):
>
> - `DIRECT`: giá trị cột đích tính từ cột nguồn. Kiểu con `IDENTITY` (chép nguyên), `TRANSFORMATION` (biến đổi từng dòng), `AGGREGATION` (gộp nhiều dòng: SUM, AVG, COUNT, MAX).
> - `INDIRECT`: cột nguồn không vào giá trị nhưng quyết định dòng nào có mặt hoặc nhóm thế nào. Kiểu con `FILTER` (WHERE), `JOIN` (ON), `GROUP_BY`, `SORT`, `WINDOW`, `CONDITIONAL` (CASE WHEN).

| Cột đích | Cột nguồn | Loại | Kiểu con | Bước SQL |
|---|---|---|---|---|
| stg_chuyen_di.gia_cuoc_vnd | chuyen_di.gia_cuoc_vnd | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.gia_cuoc_vnd | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_chuyen_di.kenh | chuyen_di.kenh | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.ket_thuc_luc | chuyen_di.ket_thuc_luc | DIRECT | IDENTITY | 01_stg_chuyen_di.sql |
| stg_chuyen_di.chuyen_id | chuyen_di.trang_thai | INDIRECT | FILTER | 01_stg_chuyen_di.sql |
| stg_thanh_toan.so_tien | thanh_toan.so_tien | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| stg_thanh_toan.so_tien | thanh_toan.trang_thai | INDIRECT | FILTER | 02_stg_thanh_toan.sql |
| stg_thanh_toan.don_vi | thanh_toan.don_vi | DIRECT | IDENTITY | 02_stg_thanh_toan.sql |
| doanh_thu_theo_kenh.ngay | stg_chuyen_di.ket_thuc_luc | DIRECT | TRANSFORMATION | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.kenh | stg_chuyen_di.kenh | DIRECT | IDENTITY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.so_chuyen | stg_chuyen_di.chuyen_id | DIRECT | AGGREGATION | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_thanh_toan.so_tien | DIRECT | AGGREGATION | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_thanh_toan.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.chuyen_id | INDIRECT | JOIN | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.kenh | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql |
| doanh_thu_theo_kenh.doanh_thu_vnd | stg_chuyen_di.ket_thuc_luc | INDIRECT | GROUP_BY | 03_doanh_thu_theo_kenh.sql |
| dac_trung_tai_xe.tai_xe_id | chuyen_di.tai_xe_id | DIRECT | IDENTITY | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.so_chuyen_dat | chuyen_di.chuyen_id | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.so_chuyen_dat | chuyen_di.tai_xe_id | INDIRECT | GROUP_BY | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.ty_le_huy | chuyen_di.trang_thai | INDIRECT | CONDITIONAL | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.gia_cuoc_vnd | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.gia_tb_vnd | chuyen_di.trang_thai | INDIRECT | CONDITIONAL | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.chuyen_cuoi_luc | chuyen_di.ket_thuc_luc | DIRECT | AGGREGATION | 04_dac_trung_tai_xe.sql |
| dac_trung_tai_xe.so_chuyen_dat | chuyen_di.tai_xe_id | INDIRECT | FILTER | 04_dac_trung_tai_xe.sql |

Ghi chú: `so_chuyen` là `COUNT(*)` nên về mặt giá trị nó đếm dòng của `stg_chuyen_di`; ghi cạnh tới `chuyen_id` vì đó là khóa của dòng được đếm. `stg_thanh_toan.don_vi` được chép sang bước 02 nhưng **không** có cạnh nào từ `don_vi` tới `doanh_thu_theo_kenh`: bước 03 cộng `so_tien` mà không đọc đơn vị. Chính chỗ thiếu cạnh này là lý do đổi đơn vị lọt tới dashboard.

## Phân tích tác động

> Chọn một thay đổi có thật ở nguồn (ví dụ hệ thống thanh toán bắt đầu ghi một phần `so_tien` theo nghìn đồng,
> hoặc ứng dụng thêm giá trị mới cho `trang_thai`). Lần theo bảng lineage ở trên tới các cột cuối cùng.

**Thay đổi:** hệ thống thanh toán (đối tác HK02) bắt đầu ghi `thanh_toan.so_tien` theo nghìn đồng, `thanh_toan.don_vi = nghin_VND`; đã xảy ra ở tuần 48 (15 thanh toán, xem DQ-1 trong `ngay-04/nhat-ky-su-co.md`)
**Cột hạ nguồn bị ảnh hưởng:** `thanh_toan.so_tien` → `stg_thanh_toan.so_tien` (IDENTITY, bước 02 chỉ lọc `trang_thai`) → `doanh_thu_theo_kenh.doanh_thu_vnd` (AGGREGATION `SUM`, qua JOIN `chuyen_id`) của kênh `doi_tac` ở mọi `ngay` có thanh toán HK02: tuần 48 đếm thiếu khoảng 1,51 triệu đồng. Nếu bên chuyến đi cũng ghi nghìn đồng (4 chuyến HK02 có `gia_cuoc_vnd` 26–107), lỗi còn đi tiếp `chuyen_di.gia_cuoc_vnd` → `dac_trung_tai_xe.gia_tb_vnd` (AGGREGATION, nhánh CONDITIONAL `trang_thai = 'hoan_thanh'`) của các tài xế chạy cho HK02
**Báo cho:** Kế toán trưởng (owner `thanh_toan.so_tien`, `don_vi`), Giám đốc Kinh doanh (người đọc dashboard `doanh_thu_theo_kenh`), Trưởng khối Tài chính (owner `gia_cuoc_vnd`); nhóm Khoa học dữ liệu (dùng `gia_tb_vnd`); Kỹ sư tích hợp hệ thống thanh toán và Kỹ sư dữ liệu là custodian để khoanh vùng
**Chặn, cảnh báo hay cách ly:** chặn bước 03 khi DQ-R13 trượt (hoặc cách ly các thanh toán `don_vi <> 'VND'` khỏi `stg_thanh_toan` nếu owner muốn dashboard vẫn chạy với phần còn lại, kèm chú thích "thiếu thanh toán đối tác HK02")
**Vì sao:** doanh thu theo kênh là quyết định tiền bạc (phân bổ ngân sách kênh, đối soát với đối tác); số sai nằm trong cùng kiểu dữ liệu số nguyên nên không bước nào báo lỗi, và một con số thấp hơn 1,5 triệu đồng trên dashboard trông vẫn "bình thường". Để lọt thì chi phí sửa sau (đối soát lại, báo cáo lại) lớn hơn nhiều so với dashboard trễ vài giờ.

## Chất lượng cho mô hình

> Bước 4 do nhóm Khoa học dữ liệu chạy mỗi thứ Hai để chấm điểm tài xế (xếp chuyến ưu tiên, thưởng tuần).

**Đặc trưng nào bị lỗi tuần 48 làm sai, và sai theo hướng nào:** `gia_tb_vnd` bị kéo **xuống** bởi giá âm (−103.000, −145.000) và giá ghi theo nghìn đồng (26–107) ở chuyến `hoan_thanh`, nên vài tài xế (ví dụ những người có chuyến HK02) trông như chạy chuyến rẻ; `so_chuyen_dat` bị **tách đôi** khi một tài xế mang hai mã (`TX0023` và `TX0023-B`) và bị **cộng thừa** do chuyến ghi trùng; `ty_le_huy` và `gia_tb_vnd` bỏ sót chuyến `hoan thanh` (thiếu gạch dưới) vì nhánh `CASE WHEN trang_thai = 'hoan_thanh'` không khớp, nên chuyến đó được tính như một chuyến không hủy nhưng không có giá; `chuyen_cuoi_luc` bị đẩy **ra tương lai** (2026-12-29) bởi `ket_thuc_luc` gõ nhầm tháng.
**Lệch giữa lúc huấn luyện và lúc chạy:** bước 4 đọc thẳng `chuyen_di` gốc, không đi qua `stg_chuyen_di`. Nếu một lỗi được sửa hay lọc ở bước 01 (ví dụ chuẩn hóa `trang_thai`, cách ly giá âm) thì báo cáo doanh thu thấy dữ liệu đã sửa, nhưng đặc trưng tài xế vẫn tính trên dữ liệu chưa sửa; và nếu mô hình được huấn luyện trên tuần sạch rồi chấm điểm trên tuần có `gia_tb_vnd` bị kéo xuống, cùng một tài xế sẽ được đặc trưng khác nhau ở lúc huấn luyện và lúc chạy (train-serve skew). Cách bắt: so phân phối đặc trưng lúc chạy với lúc huấn luyện, ví dụ tỷ lệ tài xế có `gia_tb_vnd` < 20.000 đồng không được vượt 2% và trung vị `gia_tb_vnd` không lệch quá 10% so với tập huấn luyện; trượt thì dừng chấm điểm tuần đó.
**Quy tắc nào của nhóm nên chạy trước bước 4:** DQ-R01, DQ-R02, DQ-R07 (giá), DQ-R03 (trạng thái, ảnh hưởng nhánh CONDITIONAL), DQ-R05, DQ-R06 (tài xế), DQ-R08 (trùng chuyến), DQ-R10 (thời điểm tương lai). Trượt DQ-R06 hoặc DQ-R08 thì chặn bước 4 vì thưởng tuần là quyết định tiền bạc với con người.
