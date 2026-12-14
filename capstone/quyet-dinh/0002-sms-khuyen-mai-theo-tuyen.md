# 0002 · Dùng dữ liệu chuyến đi cho SMS khuyến mãi

- Hồ sơ: MKT-07 · Phần A
- Ngày họp: 2026-12-01
- Tầng: Hội đồng dữ liệu
- Kết quả: Trả lại hồ sơ
- Quyết định: Trả lại Phần A của hồ sơ MKT-07 để bổ sung bằng chứng về phạm vi đồng ý, đánh giá tác động và biện pháp kiểm soát; chưa triển khai chiến dịch theo đề xuất này trước khi hồ sơ được xem xét lại.
- A (người ký, một chức danh): Chủ tịch hội đồng dữ liệu
- C: Trưởng khối Vận hành; Trưởng Marketing; Steward dữ liệu chuyến đi; DPO (nhân sự bảo vệ dữ liệu cá nhân); Trưởng Data Engineering
- I: Tổng giám đốc
- Căn cứ pháp lý: Điều 9 khoản 2, khoản 3 và điểm a khoản 4 Luật 91/2025/QH15: cần kiểm chứng thông tin khách đã biết, bằng chứng đồng ý và từng mục đích xử lý. Điều 28 khoản 4 và khoản 8: việc dùng dữ liệu để quảng cáo theo hành vi hoặc cá nhân hóa phải đáp ứng các yêu cầu tương ứng, gồm khả năng từ chối và thời hạn lưu trữ. Điều 21 khoản 1 và khoản 5: đối chiếu nghĩa vụ lập, lưu trữ và cập nhật hồ sơ đánh giá tác động. Toàn văn trên Công báo Chính phủ.
- Ngày xem lại: 14/12/2026

## Vì sao ở tầng này

Đối chiếu bốn tín hiệu leo thang tại thời điểm họp:

- Chạm hơn một owner: chưa có bằng chứng về dữ liệu thuộc owner nội bộ khác; Marketing là bên đề nghị sử dụng dữ liệu chuyến đi.
- Dữ liệu rời công ty: không nằm trong phạm vi Phần A đã mô tả. Nếu phương án triển khai phát sinh chuyển dữ liệu ra ngoài, phải xem xét lại phạm vi và thẩm quyền.
- Rủi ro pháp lý: chưa xác minh đầy đủ phạm vi đồng ý cho việc phân tích lịch sử chuyến đi để chọn khách nhận SMS và tình trạng hồ sơ đánh giá tác động. Đây là tín hiệu leo thang của hồ sơ hiện tại.
- Ngân sách hoặc đổi ưu tiên: hồ sơ chưa nêu yêu cầu ngân sách mới hoặc thay đổi ưu tiên.

Vì vấn đề pháp lý còn chưa được xác minh, hồ sơ hiện tại được đưa lên Hội đồng dữ liệu; Chủ tịch hội đồng ký quyết định trả lại hồ sơ. Sau khi có bằng chứng giải quyết vấn đề này, việc sử dụng nội bộ cần được đối chiếu lại với phạm vi thẩm quyền của Owner. Quyết định hiện tại chưa cho phép triển khai SMS.

## Điều kiện

Các mục dưới đây là điều kiện để mở lại hồ sơ. Hoàn thành các mục này chưa tự động cho phép triển khai; phải có quyết định xem xét lại.

1. DPO và Marketing, trước 10/12/2026, cung cấp nội dung thông báo và bằng chứng đồng ý có thể kiểm chứng; xác nhận 100% khách trong danh sách đề xuất có bằng chứng đồng ý bao gồm việc sử dụng dữ liệu chuyến đi để chọn đối tượng và gửi SMS, đồng thời loại các khách đã rút lại sự đồng ý khỏi danh sách.
2. Steward, trước 11/12/2026, lập báo cáo kiểm tra danh sách: 100% số điện thoại được đưa vào danh sách gửi đạt định dạng E.164; số không chuẩn hóa được phải gắn cờ và loại khỏi danh sách gửi, giữ nguyên dữ liệu nguồn.
3. Trưởng Data Engineering, trước 12/12/2026, cung cấp kết quả kiểm thử phân quyền, ghi log và cơ chế từ chối nhận tin; 100% tài khoản bị thu hồi quyền phải bị chặn, khách đã từ chối phải được loại trước lượt gửi tiếp theo; danh sách phục vụ gửi SMS không chứa địa chỉ đón/trả cụ thể.
4. DPO, trước 12/12/2026, xác nhận tình trạng hồ sơ đánh giá tác động và yêu cầu lập hoặc cập nhật áp dụng cho phương án này; ghi rõ những vấn đề pháp lý còn chưa xác định.
5. Trưởng Marketing phối hợp Vận hành, trước 12/12/2026, bổ sung quy mô tập khách đủ điều kiện, cách tính lại mục tiêu tăng trưởng, tần suất gửi đề xuất và quy trình xử lý khiếu nại; mỗi yêu cầu ngừng nhận tin phải có bản ghi xử lý.

## Bối cảnh

Marketing đề xuất gửi SMS theo tuyến lặp lại để tăng 10% chuyến lặp lại trong quý I/2027. Theo các ý kiến đã cung cấp, 7% số điện thoại sai định dạng, khoảng 55% khách bật cờ nhận khuyến mãi và tháng trước có 40 khiếu nại về SMS không mong muốn. Các thông tin này cần được đối chiếu với tập khách mục tiêu và bằng chứng kiểm soát trước khi triển khai.

**Bằng chứng:** Hồ sơ MKT-07; ghi chép phiên họp trong ngay-02/lab-hoi-dong.md
