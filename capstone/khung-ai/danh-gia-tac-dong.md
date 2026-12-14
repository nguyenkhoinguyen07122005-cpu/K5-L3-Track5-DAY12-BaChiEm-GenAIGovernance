# Đánh giá tác động · A10 DriverFast v2 · capstone

> Bản rút gọn theo cấu trúc trong `du-lieu/tom-tat-danh-gia-tac-dong.md`. Thay mọi “…” bằng nội dung của nhóm.
> Mức nghiêm trọng và khả năng: 1 thấp, 2 vừa, 3 cao. Đảo ngược được: `CO`, `KHONG` hoặc `MOT_PHAN`.
> Nộp trước Checkpoint 2 (Ngày 10). Chạy `python3 scripts/kiem_danh_gia.py capstone/khung-ai/danh-gia-tac-dong.md`.

## 1. Hệ thống và bối cảnh

- Mục đích và quyết định hệ thống đưa ra: Đánh giá DriverFast v2 đang được đề xuất triển khai, có đối chiếu với v1 hiện đang chạy tại Việt Nam. Mô hình chấm điểm hồ sơ ứng tuyển tài xế để đề xuất duyệt hoặc từ chối trước khi gọi phỏng vấn; v2 thêm tự động từ chối khoảng 18% hồ sơ có điểm dưới 0,2 và mở rộng sang ứng viên Ba Lan từ tháng 3/2027. Mức rủi ro theo sổ đăng ký: EU AI Act CAO (Phụ lục III điểm 4(a)), Việt Nam THAP, cấp nội bộ CAP_3; chủ hệ thống là Trưởng phòng Tuyển dụng tài xế.
- Ai dùng kết quả, có người duyệt trước không: Bộ phận Tuyển dụng tài xế dùng kết quả để hỗ trợ xếp hạng và lựa chọn ứng viên. Với v1, nhân viên tuyển dụng vẫn quyết định cuối cùng nhưng chỉ đảo đề xuất của mô hình ở 2% hồ sơ. Với v2, hồ sơ dưới 0,2 bị từ chối tự động, không qua nhân viên xem xét trước.
- Ai bị ảnh hưởng, bao nhiêu người, ở đâu: Ứng viên tài xế ở Việt Nam (dữ liệu huấn luyện hiện có 977 hồ sơ từ nguồn S1B_APP) và ứng viên ở Ba Lan khi mở rộng; chưa có số lượng ứng viên Ba Lan dự kiến bị ảnh hưởng.

## 2. Dùng lại từ DPIA

- Phần lấy từ DPIA Ngày 6 (luồng dữ liệu, cơ sở pháp lý, biện pháp bảo vệ dữ liệu): Có DPIA bản 6/2026 cho v1 tại Việt Nam. Dùng lại phần luồng và cơ sở pháp lý: dữ liệu lấy từ nguồn S1B_APP, có ô đồng ý riêng cho mục đích cải thiện tuyển dụng, không bật sẵn; 23 người phản đối đã bị loại khỏi tập dữ liệu. DPIA chưa được cập nhật cho v2, và nhóm chưa có đủ nội dung để xác nhận chi tiết các biện pháp bảo vệ dữ liệu trong DPIA.
- Phần DPIA không trả lời được, nên phải đánh giá thêm ở đây: Dữ liệu có đại diện cho các nhóm ứng viên hay không; mô hình có dự đoán chính xác và công bằng hay không; vì sao người có điểm cao vẫn bị từ chối; ngưỡng 0,2 có phù hợp không; việc tự động từ chối có gây thiệt hại không; ứng viên có được giải thích, khiếu nại và yêu cầu con người xem xét hay không. Sự đồng ý thu thập dữ liệu cũng không tự động chứng minh quyết định tuyển dụng của mô hình là hợp lý.

## 3. Tác hại

| Tác hại | Ai chịu | Nghiêm trọng (1–3) | Khả năng (1–3) | Đảo ngược được |
|---|---|---|---|---|
| H1. Thiên lệch với nhóm ít mẫu (datasheet Ngày 7: nữ 12%, nhóm 50+ chỉ 40 hồ sơ; tỷ số duyệt theo tuổi 0,77) | Ứng viên nữ và nhóm từ 50 tuổi trở lên | 3 | 2 | MOT_PHAN |
| H2. Ứng viên có điểm test cao nhưng vẫn bị loại do mô hình học từ nhãn tuyển dụng cũ không có rubric | Ứng viên có năng lực phù hợp | 3 | 2 | KHONG |
| H3. Từ chối tự động khi điểm dưới 0,2 mà không có người xem xét | Khoảng 18% ứng viên thuộc nhóm bị từ chối tự động | 3 | 3 | KHONG |
| H4. Mô hình không phù hợp với dữ liệu và bối cảnh tuyển dụng tại Ba Lan | Ứng viên tại Ba Lan | 3 | 2 | MOT_PHAN |
| H5. Nhân viên phụ thuộc vào đề xuất của mô hình, ít chủ động phản biện (v1 chỉ đảo 2% đề xuất) | Nhân viên tuyển dụng và ứng viên | 2 | 3 | MOT_PHAN |

## 4. Quyền và lợi ích bị chạm tới

- Quyền được đối xử bình đẳng, không bị phân biệt đối xử.
- Quyền được thông báo và giải thích lý do từ chối.
- Quyền yêu cầu con người xem xét quyết định.
- Quyền khiếu nại và yêu cầu sửa sai.
- Quyền riêng tư và bảo vệ dữ liệu cá nhân.

## 5. Biện pháp

| Cho tác hại | Biện pháp | Người chịu trách nhiệm |
|---|---|---|
| H1 | Kiểm tra tỷ số duyệt theo giới, tuổi và vùng; không triển khai nếu các nhóm chưa đạt ngưỡng Y1 ≥ 0,8; bổ sung dữ liệu đại diện và đánh giá lại trước khi phát hành. Nhóm Kiểm định mô hình xem lại kết quả, Phòng Rủi ro AI (khối Giám đốc Rủi ro) thách thức trước khi Ủy ban xét | Trưởng phòng Tuyển dụng tài xế |
| H2 | Xây dựng tiêu chí tuyển dụng có rubric rõ ràng; kiểm định chất lượng nhãn và đánh giá các trường hợp điểm cao nhưng bị từ chối | Trưởng phòng Tuyển dụng tài xế |
| H3 | Không tự động từ chối khi chưa có người xem xét; thông báo lý do cho 100% ứng viên bị từ chối trong 3 ngày theo Y2; thiết lập kênh khiếu nại | Trưởng phòng Tuyển dụng tài xế |
| H4 | Chưa mở rộng sang Ba Lan cho đến khi có dữ liệu phù hợp, đánh giá tác động cập nhật, kiểm định riêng cho thị trường này và ý kiến của Giám đốc Pháp chế về nghĩa vụ nhà cung cấp theo EU AI Act | Trưởng phòng Tuyển dụng tài xế |
| H5 | Đào tạo nhân viên về giới hạn mô hình; yêu cầu ghi nhận lý do khi chấp nhận hoặc thay đổi đề xuất của AI; kiểm tra định kỳ tỷ lệ can thiệp, Phòng Rủi ro AI xem lại số liệu này | Trưởng phòng Tuyển dụng tài xế |

## 6. Rủi ro còn lại và đề xuất

- Rủi ro còn lại sau biện pháp: Ngay cả khi bổ sung kiểm định công bằng, rubric và cơ chế con người xem xét, vẫn còn rủi ro mô hình học lại thiên lệch từ dữ liệu tuyển dụng cũ, đặc biệt với nhóm ít mẫu. Việc mất một cơ hội việc làm không thể khôi phục hoàn toàn vì ứng viên có thể không còn cơ hội ứng tuyển vào vị trí đó. Dữ liệu hiện tại cũng chưa đủ để chứng minh mô hình phù hợp với ứng viên Ba Lan.
- Đề xuất: CHAP_NHAN_CO_DIEU_KIEN
- Điều kiện hoặc lý do: (1) Chưa triển khai cơ chế tự động từ chối hồ sơ dưới 0,2. (2) Hoàn thiện kiểm định độc lập và đánh giá công bằng theo giới, tuổi, vùng. (3) Cập nhật DPIA cho v2 tại Việt Nam trước khi triển khai thay đổi. (4) Có cơ chế giải thích, khiếu nại và con người xem xét quyết định. (5) Chưa mở rộng sang Ba Lan cho đến khi hoàn thành đánh giá dữ liệu, pháp lý và tác động riêng cho thị trường này.
