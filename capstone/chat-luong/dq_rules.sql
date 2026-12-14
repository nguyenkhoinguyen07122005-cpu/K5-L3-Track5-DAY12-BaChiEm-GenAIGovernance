-- Quy tắc chất lượng chạy được · CaseCo · Nguyễn Khôi Nguyên (bài cá nhân)
-- Mốc: trước buổi Ngày 5. Chạy thử: python3 -m labkit --chay-luat
--
-- Quy ước (handout 10):
--   * Mỗi quy tắc mở đầu bằng MỘT dòng tiêu đề:  -- DQ-R01 | Chiều | bang.cot
--   * Sau tiêu đề là đúng MỘT câu SELECT (hoặc WITH ... SELECT) trả về MỘT số: số dòng vi phạm.
--   * :ngay_trich là thời điểm trích dữ liệu, dùng cho chiều Kịp thời và Hợp lệ về thời gian.
--   * Quy tắc bắt LOẠI lỗi, không nhắc mã chuyến, mã thanh toán hay ngày cụ thể.
--   * Nguồn: Claude (claude.ai) nháp, tôi duyệt ngưỡng và owner.
--
-- Ví dụ (đã tắt, không được chấm; chữ "VD" đứng trước nên labkit bỏ qua):
-- VD DQ-R00 | Đầy đủ | thanh_toan.chuyen_id
-- SELECT COUNT(*) FROM thanh_toan WHERE chuyen_id IS NULL OR TRIM(chuyen_id) = '';

-- DQ-R01 | Hợp lệ | chuyen_di.gia_cuoc_vnd
-- Giá cước âm là ngoài miền giá trị (≥ 0).
SELECT COUNT(*) FROM chuyen_di
WHERE gia_cuoc_vnd < 0;

-- DQ-R02 | Chính xác | chuyen_di.gia_cuoc_vnd
-- Chuyến hoàn thành có giá 1–4.999 đồng (nhiều khả năng ghi theo nghìn đồng),
-- hoặc giá 0 mà không có mã khuyến mãi. Giá 0 có mã khuyến mãi (FREE100) là hợp lệ, không tính.
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND ((gia_cuoc_vnd BETWEEN 1 AND 4999)
       OR (gia_cuoc_vnd = 0 AND (ma_khuyen_mai IS NULL OR TRIM(ma_khuyen_mai) = '')));

-- DQ-R03 | Hợp lệ | chuyen_di.trang_thai
-- Miền giá trị: hoan_thanh, huy. Giá trị khác (ví dụ thiếu gạch dưới) bị bước 01 lọc mất.
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai IS NULL OR trang_thai NOT IN ('hoan_thanh', 'huy');

-- DQ-R04 | Nhất quán | chuyen_di.trang_thai
-- Đối chiếu hai bảng: có thanh toán thành công nhưng chuyến không ở trạng thái hoan_thanh.
SELECT COUNT(*) FROM thanh_toan AS t
JOIN chuyen_di AS c ON c.chuyen_id = t.chuyen_id
WHERE t.trang_thai = 'thanh_cong'
  AND (c.trang_thai IS NULL OR c.trang_thai <> 'hoan_thanh');

-- DQ-R05 | Đầy đủ | chuyen_di.tai_xe_id
-- Chuyến hoàn thành phải có tài xế.
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND (tai_xe_id IS NULL OR TRIM(tai_xe_id) = '');

-- DQ-R06 | Duy nhất | chuyen_di.tai_xe_id
-- Mỗi tài xế đúng một mã TX + 4 chữ số; mã có hậu tố (TX0023-B) là một người mang hai mã.
SELECT COUNT(*) FROM chuyen_di
WHERE tai_xe_id IS NOT NULL
  AND NOT (tai_xe_id GLOB 'TX[0-9][0-9][0-9][0-9]');

-- DQ-R07 | Đầy đủ | chuyen_di.gia_cuoc_vnd
-- Chuyến hoàn thành phải có giá cước.
SELECT COUNT(*) FROM chuyen_di
WHERE trang_thai = 'hoan_thanh' AND gia_cuoc_vnd IS NULL;

-- DQ-R08 | Duy nhất | chuyen_di.chuyen_id
-- Số dòng thừa: mỗi mã xuất hiện n lần thì có n-1 dòng thừa.
SELECT COALESCE(SUM(n - 1), 0) FROM (
  SELECT COUNT(*) AS n FROM chuyen_di GROUP BY chuyen_id HAVING COUNT(*) > 1);

-- DQ-R09 | Nhất quán | chuyen_di.ket_thuc_luc
-- Thứ tự thời gian: kết thúc không được trước lúc đặt.
SELECT COUNT(*) FROM chuyen_di
WHERE ket_thuc_luc IS NOT NULL
  AND julianday(ket_thuc_luc) < julianday(dat_luc);

-- DQ-R10 | Hợp lệ | chuyen_di.ket_thuc_luc
-- Thời điểm kết thúc không thể sau lúc trích hoặc sau lúc dữ liệu được ghi nhận.
SELECT COUNT(*) FROM chuyen_di
WHERE ket_thuc_luc IS NOT NULL
  AND (ket_thuc_luc > :ngay_trich OR julianday(ket_thuc_luc) > julianday(ghi_nhan_luc));

-- DQ-R11 | Kịp thời | chuyen_di.ghi_nhan_luc
-- Dữ liệu vào kho trễ hơn 2 giờ so với lúc kết thúc (lúc đặt nếu chuyến hủy).
SELECT COUNT(*) FROM chuyen_di
WHERE (julianday(ghi_nhan_luc) - julianday(COALESCE(ket_thuc_luc, dat_luc))) * 24 > 2;

-- DQ-R12 | Hợp lệ | chuyen_di.kenh
-- Miền giá trị: ung_dung, doi_tac, doanh_nghiep. Giá trị khác tạo thêm "kênh" giả trên dashboard.
SELECT COUNT(*) FROM chuyen_di
WHERE kenh IS NULL OR kenh NOT IN ('ung_dung', 'doi_tac', 'doanh_nghiep');

-- DQ-R13 | Hợp lệ | thanh_toan.don_vi
-- Đơn vị tiền phải là VND; kiểu số nguyên của so_tien không bắt được đổi đơn vị.
SELECT COUNT(*) FROM thanh_toan
WHERE don_vi IS NULL OR don_vi <> 'VND';

-- DQ-R14 | Nhất quán | thanh_toan.so_tien
-- Đối chiếu hai bảng: thanh toán thành công (VND) lệch giá cước của chuyến quá 1.000 đồng.
SELECT COUNT(*) FROM thanh_toan AS t
JOIN chuyen_di AS c ON c.chuyen_id = t.chuyen_id
WHERE t.trang_thai = 'thanh_cong' AND t.don_vi = 'VND'
  AND c.gia_cuoc_vnd IS NOT NULL
  AND ABS(t.so_tien - c.gia_cuoc_vnd) > 1000;

-- DQ-R15 | Đầy đủ | thanh_toan.chuyen_id
-- Chuyến hoàn thành phải có thanh toán thành công, trừ chuyến có mã khuyến mãi (miễn phí hợp lệ).
SELECT COUNT(*) FROM chuyen_di AS c
WHERE c.trang_thai = 'hoan_thanh'
  AND (c.ma_khuyen_mai IS NULL OR TRIM(c.ma_khuyen_mai) = '')
  AND NOT EXISTS (SELECT 1 FROM thanh_toan AS t
                  WHERE t.chuyen_id = c.chuyen_id AND t.trang_thai = 'thanh_cong');
