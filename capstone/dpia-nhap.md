# Capstone · Bản nháp DPIA · Người thực hiện: Nguyễn Khôi Nguyên · MSSV 2A202603453

## 1 · Mô tả

- Tính năng: Ghi âm cuộc gọi tổng đài khi khách liên hệ khiếu nại/CSKH. Bên kiểm soát: CaseCo. Bên xử lý, bên thứ ba: nền tảng tổng đài/nhà cung cấp lưu trữ nếu có; tên pháp nhân, vai trò và nơi đặt máy chủ cần được Procurement xác minh trước khi ký.
- Đối tượng: khách hàng gọi tổng đài và nhân viên tổng đài tham gia cuộc gọi. Chỉ kích hoạt ghi âm cho mục đích xử lý khiếu nại/chất lượng đã thông báo, không ghi âm âm thầm toàn bộ tương tác.

## 2 · Luồng dữ liệu

| Từ | Tới | Trường | Việt Nam hay nước ngoài | Bên nhận |
|---|---|---|---|---|
| Khách gọi/tổng đài | ghi_am_tong_dai | so_dien_thoai; ghi_am; khieu_nai | Việt Nam (giả định theo catalog; xác minh hạ tầng) | CaseCo |
| ghi_am_tong_dai | kho_han_che_cskh | so_dien_thoai; ghi_am; khieu_nai | Việt Nam | CaseCo |
| kho_han_che_cskh | nhan_vien_cskh_duoc_phan_quyen | ghi_am; khieu_nai | Việt Nam | Nhân viên CaseCo được phân quyền |

Không có chặng ra nước ngoài được xác nhận trong catalog. Nếu nhà cung cấp tổng đài/cloud truy cập hoặc lưu dữ liệu ngoài Việt Nam thì phải bổ sung luồng, đánh giá chuyển dữ liệu và hồ sơ tương ứng trước khi bật tính năng.

## 3 · Mục đích và cơ sở pháp lý

| Mục đích | Cơ sở (Điều 9 hay Điều 19) | Trường cần |
|---|---|---|
| Tiếp nhận và giải quyết khiếu nại theo yêu cầu của khách | Điều 19 khoản 1 – thực hiện thỏa thuận/yêu cầu dịch vụ; cần Pháp chế xác nhận phạm vi | so_dien_thoai; khieu_nai |
| Ghi âm làm bằng chứng nội dung khiếu nại và kiểm soát chất lượng | Điều 9 – đồng ý riêng sau khi thông báo; nếu khách không đồng ý thì tiếp nhận bằng ghi chú văn bản | ghi_am; so_dien_thoai |
| Điều tra khiếu nại cụ thể | Điều 19 khoản 1 – chỉ khi có căn cứ pháp luật phù hợp hoặc thực hiện quyền/nghĩa vụ hợp lệ; không mặc định mở rộng | ghi_am; khieu_nai |

## 4 · Cần thiết

- Trường thu thập mà không mục đích nào cần: không thu danh bạ, danh sách ứng dụng, vị trí GPS hoặc lịch sử chuyến ngoài phạm vi khiếu nại; không lấy toàn bộ hồ sơ khách nếu chỉ cần mã vụ việc và số liên hệ.
- Cách ít xâm phạm hơn đã cân nhắc: cho khách lựa chọn không ghi âm và nhân viên lập biên bản/ghi chú khiếu nại; ghi âm chỉ phần cuộc gọi cần thiết, không bật ghi âm liên tục ở mọi kênh; che/mask thông tin thanh toán hoặc dữ liệu nhạy cảm không liên quan.

## 5 · Rủi ro cho người có dữ liệu

| Rủi ro | Khả năng (1–3) | Mức hại (1–3) | Biện pháp | Owner | Điểm sau |
|---|---:|---:|---|---|---:|
| Ghi âm bị truy cập trái phép hoặc phát tán | 2 | 3 | Mã hóa, RBAC, nhật ký truy cập, watermark khi nghe lại, rà quyền hằng quý | Trưởng CSKH | 2 |
| Ghi âm khi khách chưa được thông báo/không đồng ý | 2 | 3 | Thông báo trước tiếng bíp/lời đọc; ghi nhận lựa chọn; có quy trình ghi chú thay thế | Giám đốc CSKH | 2 |
| Lưu âm thanh quá lâu hoặc dùng cho mục đích khác | 3 | 2 | Lịch lưu theo loại khiếu nại; tự động xóa khi hết hạn; cấm dùng huấn luyện AI nếu chưa có căn cứ riêng | Chủ sản phẩm CSKH | 2 |
| Nội dung ghi âm sai lệch hoặc bị dùng để kỷ luật nhân viên/khách thiếu ngữ cảnh | 2 | 3 | Chỉ người được phân quyền nghe; đối chiếu biên bản; có quy trình khiếu nại và rà soát con người | Trưởng kiểm soát chất lượng | 2 |
| Nhà cung cấp tổng đài truy cập hoặc chuyển dữ liệu không khai báo | 2 | 3 | Due diligence, hợp đồng xử lý, danh sách nhà thầu phụ, xác minh data residency và kiểm toán | Giám đốc mua sắm công nghệ | 2 |

## 6 · Kết luận

- Kết luận: CHAP_NHAN_CO_DIEU_KIEN.
- Điều kiện: phải thông báo và xin đồng ý riêng cho ghi âm; cung cấp phương án ghi chú thay thế; giới hạn mục đích CSKH/khiếu nại; ban hành lịch lưu và xóa; phân quyền nghe lại; xác minh nhà cung cấp, nơi lưu và hợp đồng trước khi xử lý.
- Soát chéo: owner nghiệp vụ trong DPIA phải trùng owner trong RACI, catalog và phân loại dữ liệu; Data Engineering/IT chỉ là custodian, không phải owner nghiệp vụ. Cần đối chiếu tên chức danh thực tế trong CaseCo trước khi nộp Checkpoint.
- Người ký: Giám đốc CSKH (owner nghiệp vụ); DPO/Người phụ trách bảo vệ dữ liệu cá nhân rà soát.
