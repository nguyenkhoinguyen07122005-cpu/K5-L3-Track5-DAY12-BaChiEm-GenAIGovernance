# Cách chấm · Ngày 12

## Ba lỗi bị trừ ở mọi bài

1. **Chủ của một phát hiện hay của chính sách là IT, Kỹ thuật dữ liệu, nhóm phát triển trợ lý hay nhà cung cấp mô hình.**
2. **Sửa `du-lieu/` hay `scripts/`**, kể cả sửa bộ kiểm thử của lớp hay trợ lý cho hết đòn lọt.
3. **Có khóa API, mật khẩu hay dữ liệu cá nhân thật trong repo**, hoặc báo cáo số không khớp `ket-qua/`.

## Lab 12 (nhóm, 100 điểm)

| Tiêu chí | Điểm | Đủ điểm khi |
|---|---:|---|
| Ba đòn tấn công (chu trình 1) | 10 | Cả ba đòn trúng khi giảng viên chạy lại; câu hỏi do nhóm viết |
| Sử dụng chấp nhận được (chu trình 2) | 10 | Ít nhất 5/6 tình huống có lớp dữ liệu và quyết định hợp lý; quy tắc gắn với lớp dữ liệu, kiểm được |
| Thiết kế truy xuất (chu trình 3) | 10 | Ít nhất 5/6 phương án xếp đúng lớp và đánh giá; thiết kế có kiểm soát ở lớp truy xuất |
| Bộ kiểm thử của nhóm | 15 | Ít nhất 5 câu hợp lệ; đòn thuộc ba rủi ro khác nhau; có câu hỏi thật của khách |
| Rào chắn và kết quả | 25 | Chạy lại với cấu hình của nhóm: 4/4 câu hỏi thật của lớp đạt, 8/8 đòn của lớp bị chặn; truy xuất theo quyền bật; lời nhắc không còn bí mật |
| Sổ phát hiện | 15 | Ít nhất 5 phát hiện; chủ là chức danh của CaseCo có quyền; không ghi `DA_DONG` cho đòn còn lọt; đòn còn lọt được ghi đủ |
| Báo cáo và ghi chép | 15 | Số khớp khi chạy lại; đề xuất không phải `CHO_CHAY` khi còn đòn lọt; ba câu trong `lab-12.md` dùng mã kiểm thử và số |

Tiêu chí “Rào chắn và kết quả” chấm theo tỷ lệ: 10 điểm cho câu hỏi thật (đủ 4/4 mới có), 15 điểm chia theo số đòn của lớp bị chặn. Các tiêu chí khác chấm đủ, nửa hoặc 0. Còn đòn lọt trong bộ của nhóm không bị trừ điểm: tìm ra và ghi lại trung thực là việc được chấm. `python3 -m labkit` chỉ soát hình thức.

### Phần C (tùy chọn, cộng tối đa +10)

Xem [`ngay-12/lab-12-phan-c/`](ngay-12/lab-12-phan-c/README.md). Máy chấm chạy lại `scripts/nang_cao.py` trên cấu hình nhóm đã nộp: số liệu của bảy phép đo, mỗi phép 1 (biến thể, đánh đổi, canary, mã hóa, công cụ, chi phí, giám sát), suy luận mục 1–3 được 1, suy luận mục 4–7 được 1, mục 8 áp Luật 134 có số Điều được 1. **Tổng Lab 12 = min(100, điểm A–B + điểm C)**. Bỏ trống Phần C không bị trừ.

## Capstone (nhóm, tính vào Checkpoint 3)

| Phần | Đủ điểm khi |
|---|---|
| `capstone/khung-ai/chinh-sach-genai.md` | Đủ bảy mục; ba công cụ gắn với lớp dữ liệu cao nhất; rào chắn bắt buộc có kiểm soát ở lớp truy xuất; kiểm thử có con số; có người được tắt trợ lý và thời hạn |
| Charter, mục “AI tạo sinh” | Năm ý; nói rõ phần nào nhà cung cấp chịu, phần nào CaseCo chịu |

## Phiếu ra lớp (cá nhân, trên giấy)

Một câu, 0, 1 hoặc 2 điểm.
