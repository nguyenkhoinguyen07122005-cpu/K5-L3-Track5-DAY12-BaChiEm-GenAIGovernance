# Hợp đồng chất lượng dữ liệu · nguồn chuyến đi và thanh toán · Nguyễn Khôi Nguyên (bài cá nhân)

> Mốc: trước buổi Ngày 5. Hợp đồng là cam kết giữa bên sinh dữ liệu (ứng dụng, hệ thống thanh toán) và bên dùng
> (Data Engineering, báo cáo doanh thu, mô hình tài xế). Mỗi cột ghi kiểu, đơn vị hoặc định dạng, miền giá trị hợp lệ,
> mã quy tắc trong `quy-tac-cde.md` kiểm cột đó, và chiều theo chuẩn ODCS (Open Data Contract Standard):
> `accuracy`, `completeness`, `conformity`, `consistency`, `coverage`, `timeliness`, `uniqueness` (có thể ghi nhiều, cách nhau dấu phẩy).

**Bên cung cấp:** ứng dụng đặt xe CaseCo (bảng `chuyen_di`, gồm chuyến của đối tác HK02, KS01, TT03) và hệ thống thanh toán (bảng `thanh_toan`), giao file trích hằng ngày lúc 06:00
**Bên sử dụng:** pipeline doanh thu (bước 01–03, dashboard của Giám đốc Kinh doanh), Tài chính (đối soát), nhóm Khoa học dữ liệu (bước 04, mô hình chấm điểm tài xế); Kỹ sư dữ liệu vận hành pipeline (custodian)
**Owner hợp đồng (chức danh):** Trưởng khối Tài chính

| Cột | Kiểu | Đơn vị hoặc định dạng | Miền giá trị hợp lệ | Quy tắc (mã) | Chiều ODCS |
|---|---|---|---|---|---|
| chuyen_di.gia_cuoc_vnd | Số nguyên | Đồng Việt Nam (VND), không dùng nghìn đồng | ≥ 0; bắt buộc có khi `trang_thai = hoan_thanh`; 0 chỉ khi có `ma_khuyen_mai`; 1–4.999 coi là sai đơn vị; trống khi chuyến `huy` | DQ-R01, DQ-R02, DQ-R07 | conformity, accuracy, completeness |
| chuyen_di.trang_thai | Chuỗi | Mã viết thường, gạch dưới, không dấu | {`hoan_thanh`, `huy`}; thêm giá trị mới phải báo trước | DQ-R03, DQ-R04 | conformity, consistency |
| chuyen_di.tai_xe_id | Chuỗi | `TX` + 4 chữ số | Khớp mẫu `TX[0-9]{4}`, mỗi tài xế một mã; bắt buộc khi `hoan_thanh` | DQ-R05, DQ-R06 | completeness, uniqueness |
| chuyen_di.kenh | Chuỗi | Mã viết thường, gạch dưới, không dấu | {`ung_dung`, `doi_tac`, `doanh_nghiep`} | DQ-R12 | conformity |
| thanh_toan.so_tien | Số nguyên | Theo `don_vi`, cam kết là VND | > 0; khớp `gia_cuoc_vnd` của chuyến trong ±1.000 đồng; mỗi chuyến `hoan_thanh` có giá > 0 phải có một thanh toán `thanh_cong` | DQ-R14, DQ-R15 | consistency, accuracy, coverage |
| thanh_toan.don_vi | Chuỗi | Mã tiền tệ | Chỉ `VND` | DQ-R13 | conformity |

## Thay đổi và vi phạm

**Số ngày báo trước khi đổi kiểu hoặc đơn vị:** 30
**Khi bên cung cấp vi phạm hợp đồng, ai quyết định chặn pipeline:** Trưởng khối Tài chính (owner hợp đồng), sau khi Kế toán trưởng xác nhận phạm vi ảnh hưởng; Kỹ sư dữ liệu chỉ thực hiện chặn hoặc cách ly theo quyết định đó
**dbt contract có bắt được đổi đơn vị không:** Không. dbt model contract chỉ kiểm tên cột và kiểu dữ liệu lúc build; `so_tien` đổi từ 74000 sang 74 vẫn là số nguyên nên contract vẫn xanh. Đổi đơn vị chỉ bị bắt bởi phần ngữ nghĩa của hợp đồng ở trên: miền giá trị của `don_vi` (DQ-R13), ngưỡng giá trị nhỏ nhất (DQ-R02) và đối chiếu `so_tien` với `gia_cuoc_vnd` (DQ-R14), chạy như quy tắc dữ liệu mỗi ngày.
