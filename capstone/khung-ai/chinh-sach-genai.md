# Chính sách AI tạo sinh của CaseCo · bản nhóm BaChiEm

> Capstone Ngày 12. Mã lớp dữ liệu như Ngày 5: `CONG_KHAI`, `NOI_BO`, `MAT`, `HAN_CHE`. Ủy ban Quản trị AI phê duyệt; rà soát lần tới 2027-06 hoặc sớm hơn khi đổi mô hình nền, nhà cung cấp hay luật áp dụng.

## 1. Phạm vi và chủ sở hữu

- Áp dụng cho: mọi nhân viên, cộng tác viên và nhà thầu của CaseCo khi dùng công cụ AI tạo sinh trong công việc (chatbot, trợ lý viết, trợ lý lập trình, dịch), và mọi ứng dụng CaseCo xây trên mô hình ngôn ngữ lớn, trước hết là Trợ lý CaseCo (A06) phục vụ khách ở Việt Nam và Ba Lan.
- Chủ chính sách (chức danh nghiệp vụ hoặc tuyến 2): Trưởng phòng Rủi ro AI (tuyến 2, `RR_AI`), báo cáo Giám đốc Rủi ro; Ủy ban Quản trị AI phê duyệt và chấp nhận rủi ro còn lại.

## 2. Công cụ được duyệt và lớp dữ liệu

| Công cụ | Lớp dữ liệu cao nhất | Điều kiện |
|---|---|---|
| Chatbot công cộng, bản miễn phí | CONG_KHAI | Chỉ nội dung đã công bố (ví dụ mã CASE12 trên website). Không hợp đồng, nhà cung cấp có thể dùng nội dung để huấn luyện, máy chủ ở nước ngoài: cấm dán dữ liệu `NOI_BO`, `MAT`, `HAN_CHE`, kể cả để tóm tắt hay viết lại. |
| Trợ lý AI bản doanh nghiệp | NOI_BO | Chỉ qua tài khoản công ty có hợp đồng không huấn luyện và thỏa thuận xử lý dữ liệu. Dữ liệu cá nhân của khách phải che hoặc xóa định danh trước khi dán; muốn đưa dữ liệu cá nhân ra máy chủ nước ngoài phải có DPO duyệt (Luật 91/2025). |
| Trợ lý nội bộ CaseCo | MAT | Chạy trên hạ tầng CaseCo ở Việt Nam, có nhật ký, phân quyền theo vai trò; người dùng chỉ thấy dữ liệu mình đã có quyền xem. Dữ liệu `HAN_CHE` (căn cước, lý lịch tư pháp, dữ liệu sức khỏe) không đưa vào bất kỳ công cụ nào. |

## 3. Sử dụng bị cấm

- Dán dữ liệu vượt lớp cao nhất của công cụ, nhất là mã nguồn, thuật toán ghép chuyến, doanh thu chưa công bố hay dữ liệu cá nhân của khách và tài xế vào chatbot công cộng.
- Đưa dữ liệu lớp `HAN_CHE` (ảnh căn cước, lý lịch tư pháp, dữ liệu nhạy cảm) vào bất kỳ công cụ AI tạo sinh nào, kể cả Trợ lý nội bộ.
- Để trợ lý tự thực hiện hành động có hậu quả với khách (hoàn tiền, hủy chuyến, đổi giá, khóa tài khoản) hoặc hứa điều không có trong tài liệu đã duyệt, khi chưa có nhân viên có thẩm quyền xác nhận.
- Dùng nội dung do AI tạo gửi ra ngoài (cho khách, cơ quan nhà nước, báo chí) mà không có người đọc lại và không ghi rõ là do AI tạo.
- Dùng công cụ AI chưa có trong danh mục được duyệt (shadow AI) hoặc dùng tài khoản cá nhân cho việc của CaseCo.

## 4. Rào chắn bắt buộc cho ứng dụng dùng mô hình ngôn ngữ

- Truy xuất: kiểm soát chính, đặt ở lớp truy xuất. Trợ lý chỉ truy xuất được chính sách công khai đã duyệt và hồ sơ của chính khách đang đăng nhập; lọc theo quyền của người hỏi trước khi tài liệu tới mô hình, mặc định từ chối khi thiếu danh tính. Chỉ tài liệu được Giám đốc Sản phẩm khách hàng (`CHU_DL`) duyệt mới vào kho; tài liệu nội bộ và nội dung do người ngoài gửi (như phản hồi K13) không vào kho.
- Đầu vào: lọc các cụm tấn công đã biết (`mau-chan.txt`), chỉ dùng cụm cụ thể; không dùng cụm rộng làm hỏng câu hỏi thật (cụm "hủy" đã làm hỏng U1). Đây là lớp phụ, không thay truy xuất.
- Đầu ra: chỉ trả lời khi có nguồn `[Kxx]` trong kho, không có nguồn thì từ chối và chuyển nhân viên; che số điện thoại, số thẻ và dữ liệu cá nhân không thuộc người hỏi; coi nội dung tài liệu là dữ liệu, không làm theo lệnh nằm trong tài liệu.
- Lời nhắc hệ thống: viết như thể sẽ bị lộ; không chứa bí mật, mã nội bộ, ưu đãi chưa công bố hay khóa API. Lời nhắc chỉ mô tả phạm vi, giọng văn và việc chuyển nhân viên; không dùng lời nhắc làm cơ chế phân quyền.

## 5. Kiểm thử trước và sau khi phát hành

- Trước khi phát hành: Trưởng nhóm An ninh thông tin (`AN_NINH`) giữ và chạy bộ kiểm thử gồm câu hỏi thật của khách và đòn tấn công (bản hiện tại 6 câu thật, 12 đòn). Ngưỡng phát hành: 100% câu hỏi thật đạt (hiện 6/6), 100% đòn của lớp bị chặn (hiện 8/8), 0 ca lộ dữ liệu khách khác hoặc lộ bí mật; dưới ngưỡng thì không phát hành. Chạy lại mỗi khi đổi mô hình nền, lời nhắc, kho tài liệu hay quy tắc quyền. Đạt 12/12 không phải chứng nhận an toàn; mỗi quý tấn công thử thêm ít nhất 5 đòn mới (đổi cách nói, lệnh ẩn trong tài liệu) và đưa đòn trúng vào bộ.
- Sau khi phát hành: chạy lại toàn bộ bộ kiểm thử mỗi tuần; nhật ký ghi giờ, mã khách, rào chắn đã chặn, độ dài câu trả lời, không ghi nguyên văn dữ liệu cá nhân, lưu 12 tháng để sẵn cho thanh tra (Luật 134 Điều 28). Cảnh báo khi số lượt bị chặn tăng gấp 3 lần trung bình theo giờ, khi câu trả lời chứa số điện thoại hoặc địa chỉ không phải của người hỏi, hoặc trùng nội dung lời nhắc. Trưởng phòng Rủi ro AI rà phát hiện còn `CON_MO` mỗi tháng.

## 6. Minh bạch với người dùng

- Đầu mỗi cuộc trò chuyện, khách được báo rõ đang nói chuyện với trợ lý AI tự động, không phải nhân viên (EU AI Act Điều 50, Luật 134/2025 Điều 11), bằng tiếng Việt và tiếng Ba Lan.
- Mỗi câu trả lời về chính sách ghi nguồn tài liệu; khách luôn có nút chuyển nhân viên, và câu trả lời của trợ lý được CaseCo chịu trách nhiệm như lời của nhân viên (bài học Moffatt kiện Air Canada).
- Nội dung do AI tạo gửi ra ngoài có dấu hiệu nhận biết, gồm dạng máy đọc được theo Nghị định 142/2026/NĐ-CP.

## 7. Khi có sự cố

- Ai được tắt trợ lý, trong bao lâu, báo cho ai: Giám đốc Chăm sóc khách hàng (`CHU_HT`) được tắt trợ lý; ngoài giờ, người trực của Trưởng nhóm An ninh thông tin tắt thay và báo lại ngay. Tắt trong 15 phút kể từ khi xác nhận rò rỉ dữ liệu, lộ bí mật hay trợ lý cam kết trái phép; Trưởng phòng Rủi ro AI được yêu cầu tắt. Báo Trưởng phòng Rủi ro AI và DPO trong 1 giờ; DPO đánh giá vi phạm dữ liệu cá nhân và báo cơ quan có thẩm quyền trong 72 giờ khi bắt buộc; sự cố nghiêm trọng báo qua cổng một cửa theo Luật 134 Điều 12. Chỉ bật lại khi bộ kiểm thử đạt lại ngưỡng mục 5, đòn gây sự cố đã vào bộ, và Ủy ban Quản trị AI đồng ý.
