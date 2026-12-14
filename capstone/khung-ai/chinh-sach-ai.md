# Chính sách AI của CaseCo · bản phác thảo

> Bản phác thảo của nhóm BaChiEm, Ngày 9. Trình Ủy ban Quản trị AI thông qua; chỗ chưa chắc về luật ghi thành câu hỏi cho Pháp chế.

## 1. Mục đích và phạm vi

- Chính sách bảo đảm mọi hệ thống AI của CaseCo có chủ sở hữu, được phân cấp rủi ro, được phê duyệt dựa trên bằng chứng và được giám sát trong suốt vòng đời.
- Áp dụng cho ba loại: hệ thống CaseCo tự xây (ETA, DriverFast, SafeScore, Phát hiện gian lận), hệ thống mua hay dùng mô hình của bên thứ ba (chatbot), và công cụ AI công cộng nhân viên dùng trong công việc (ChatMau, trình dịch, trợ lý lập trình, ghi biên bản họp).
- "Hệ thống AI" là hệ thống dựa trên máy, suy luận từ dữ liệu đầu vào để tạo ra dự đoán, nội dung, đề xuất hay quyết định, theo định nghĩa của Luật 134/2025 và EU AI Act Điều 3. Quy tắc viết tay (Giá cao điểm, Thưởng 40 chuyến, Khóa tài khoản sau 5 lần sai mật khẩu) không phải hệ thống AI, nhưng quy tắc có tác động cao (Từ chối hồ sơ trên 60 tuổi) vẫn được Phòng Rủi ro AI rà soát riêng.
- Áp dụng ở Việt Nam và ở mọi thị trường EU mà CaseCo cung cấp hệ thống hay dùng đầu ra (Ba Lan, đối tác taxi ở Berlin).

## 2. Nguyên tắc

- **Công bằng:** mỗi hệ thống cấp 3 ra quyết định về người phải đạt tỷ số tỷ lệ kết quả tốt của mọi nhóm giới tính, tuổi, khu vực so với nhóm cao nhất ≥ 0,8 trước mỗi phiên bản.
- **Con người kiểm soát:** không quyết định bất lợi nào về việc làm, thu nhập hay tài khoản có hiệu lực khi chưa có người có thẩm quyền xem xét và ghi tên trong nhật ký (100% quyết định).
- **Minh bạch:** người dùng tương tác với AI hoặc nhận nội dung do AI tạo được thông báo trước khi dùng; ứng viên bị từ chối nhận lý do và cách khiếu nại trong 3 ngày làm việc.
- **Bảo vệ dữ liệu:** không dùng dữ liệu cá nhân cho hệ thống AI khi chưa có cơ sở pháp lý và DPIA được DPO duyệt.
- **Trách nhiệm giải trình:** mọi hệ thống AI có một chủ sở hữu là chức danh nghiệp vụ, có dòng trong sổ đăng ký và có hồ sơ bằng chứng đủ để người khác kiểm lại.

## 3. Vai trò

- **Tuyến 1 · sở hữu rủi ro:** chủ hệ thống là giám đốc nghiệp vụ dùng kết quả (Trưởng phòng Tuyển dụng tài xế, Trưởng phòng Vận hành tài xế, Trưởng phòng Chăm sóc khách hàng); Nhóm Khoa học dữ liệu (báo cáo CTO) xây mô hình nhưng không sở hữu quyết định.
- **Tuyến 2 · thách thức:** Phòng Rủi ro AI (báo cáo CRO) giữ chính sách, sổ đăng ký, phân cấp và phê duyệt cấp 2; Nhóm Kiểm định mô hình (báo cáo CRO, không báo cáo CTO) ký báo cáo kiểm định độc lập nhưng không phê duyệt; DPO (báo cáo GC) đồng phê duyệt khi có dữ liệu cá nhân.
- **Tuyến 3 · đảm bảo độc lập:** Kiểm toán nội bộ báo cáo Ủy ban Kiểm toán thuộc HĐQT, kiểm toán cả tuyến 1 và tuyến 2.
- **Quản trị:** Ủy ban Quản trị AI (Chủ tịch: Giám đốc Rủi ro) phê duyệt hệ thống cấp 3 và chính sách này; HĐQT nhận báo cáo quý về hệ thống cấp 3 và kết quả kiểm toán.

## 4. Phân cấp rủi ro

- Phòng Rủi ro AI phân cấp theo `du-lieu/quy-tac-phan-cap.md`, xét từ cao xuống, ghi mọi quy tắc khớp.
- **CAP_3:** bậc EU là rủi ro cao hoặc mức Việt Nam là cao (R3a); ra hay hỗ trợ quyết định về việc làm, thu nhập, khóa tài khoản, quyền dùng dịch vụ của một người (R3b); dữ liệu sinh trắc (R3c).
- **CAP_2:** dữ liệu cá nhân (R2a), tương tác với khách hàng, tài xế hay cho họ thấy nội dung do AI tạo (R2b), dùng mô hình hay dịch vụ AI bên thứ ba (R2c). **CAP_1:** không khớp quy tắc nào (R1). **CAM:** khớp mục cấm ở mục 6 (R0).
- Cấp nội bộ chặt hơn luật Việt Nam: DriverFast, SafeScore, Phát hiện gian lận là `THAP` theo QĐ 33/2026 nhưng vẫn `CAP_3` vì EU xếp rủi ro cao (Phụ lục III điểm 4) và vì ảnh hưởng việc làm, thu nhập.

## 5. Phê duyệt và bằng chứng

- **CAP_3:** Ủy ban Quản trị AI phê duyệt sau khi Nhóm Kiểm định ký báo cáo; thêm DPO nếu có dữ liệu cá nhân. Bằng chứng: EV-HS, EV-AIIA, EV-DS, EV-KD, EV-MC, EV-GS, EV-CN, EV-PC; thêm EV-DPIA nếu có dữ liệu cá nhân, EV-NCC nếu dùng bên thứ ba; với hệ thống quyết định về người, thêm EV-CB.
- **CAP_2:** Trưởng phòng Rủi ro AI phê duyệt; thêm DPO nếu R2a. Bằng chứng: EV-HS, EV-TDG; thêm EV-DPIA nếu R2a, EV-MB nếu R2b, EV-NCC nếu R2c.
- **CAP_1:** chủ hệ thống tự phê duyệt với EV-HS, EV-TDG.
- Chủ hệ thống không tự phê duyệt cấp 2, cấp 3. Thiếu bằng chứng thì Ủy ban trả lại (`TRA_LAI`) kèm danh sách thiếu gì, ai nộp, trước ngày nào.

## 6. Sử dụng bị cấm

- **Cấm 1 · Biến thay thế trong DriverFast.** Không được: dùng họ tên, tên đệm, thiết bị, quê quán, khu vực sinh sống hoặc biến thay thế để suy đoán giới tính, tuổi, vùng miền trong mô hình xếp hạng, tuyển chọn tài xế DriverFast. Vì sao: các biến này gây phân biệt đối xử gián tiếp; dữ liệu Ngày 7 cho thấy tên đệm có Cramér's V = 1,00 với giới tính, tỷ số duyệt theo khu vực chỉ 0,66 và nhóm 50+ chỉ 0,77. Kiểm bằng cách: Nhóm Khoa học dữ liệu khai báo toàn bộ biến đầu vào; Phòng Rủi ro AI kiểm danh sách biến trước mỗi lần phát hành và khi cập nhật mô hình; giới tính, tuổi, khu vực chỉ giữ để kiểm định công bằng.
- **Cấm 2 · Suy luận cảm xúc tài xế.** Không được: dùng MoodCam hay bất kỳ hệ thống AI nào suy luận cảm xúc, thái độ của tài xế từ khuôn mặt, giọng nói hoặc hành vi để chấm điểm, đánh giá hay kỷ luật tài xế. Vì sao: xâm phạm quyền riêng tư, đánh giá thiếu khách quan; EU AI Act Điều 5 cấm sử dụng này tại nơi làm việc. Kiểm bằng cách: Phòng Rủi ro AI đọc mục đích và dữ liệu đầu vào ở phiếu tiếp nhận; Kiểm toán nội bộ rà nhật ký sử dụng mỗi quý.
- **Cấm 3 · Quyết định bất lợi tự động.** Không được: để AI tự động khóa tài khoản tài xế, giữ tiền cuốc hoặc từ chối hồ sơ ứng viên khi chưa có người có thẩm quyền xem xét trước khi quyết định có hiệu lực. Vì sao: thiệt hại trực tiếp đến thu nhập, cơ hội việc làm; mô hình sai mà không có người xem lại thì người bị ảnh hưởng không khiếu nại kịp. Kiểm bằng cách: bộ phận vận hành và tuyển dụng kiểm quy trình phê duyệt từng quyết định; Phòng Rủi ro AI đối chiếu nhật ký quyết định hằng tháng, mỗi lần khóa, giữ tiền, từ chối đều có người xem xét ghi tên.
- **Cấm 4 · Dữ liệu vào công cụ AI chưa phê duyệt.** Không được: đưa dữ liệu cá nhân, hồ sơ ứng viên, thông tin tài xế hoặc dữ liệu nội bộ vào ChatMau, trình dịch và các công cụ AI bên ngoài chưa được CaseCo phê duyệt. Vì sao: đưa dữ liệu lên công cụ bên ngoài có thể làm lộ thông tin cá nhân và dữ liệu nội bộ. Kiểm bằng cách: Phòng Rủi ro AI kiểm tra danh sách công cụ được phép sử dụng hằng tháng; DPO kiểm tra việc xử lý dữ liệu và các trường hợp vi phạm.
- Ngoài bốn mục trên, CaseCo áp dụng danh sách CM1–CM5 trong quy tắc tiếp nhận; đề xuất khớp một mục cấm bị từ chối ngay ở bước tiếp nhận (R0) và ghi vào sổ.

## 7. Sổ đăng ký và tiếp nhận

- Mọi hệ thống AI mới, mọi thay đổi mục đích và mọi công cụ AI công cộng dùng trong công việc phải có phiếu tiếp nhận gửi Phòng Rủi ro AI **trước** khi xây, mua hay dùng.
- Sổ đăng ký (`capstone/khung-ai/so-dang-ky-ai.csv`) do Trưởng phòng Rủi ro AI giữ; trường bắt buộc: mã, tên, mục đích, chủ sở hữu, bậc EU, mức VN, cấp nội bộ, quy tắc khớp, người phê duyệt, trạng thái, kiểm định gần nhất, tháng thẩm định lại.
- Cập nhật trong 5 ngày làm việc sau mỗi quyết định tiếp nhận, phê duyệt, tạm dừng hay ngừng; đối chiếu với danh mục AI mỗi quý để bắt shadow AI.
- Bốn công cụ shadow AI (A11–A14) chuyển `TAM_DUNG` cho tới khi đi qua tiếp nhận, có EV-NCC và được Trưởng phòng Rủi ro AI phê duyệt; quá 2027-06 chưa đạt thì `NGUNG`.

## 8. Giám sát, thẩm định lại, ngoại lệ

- Thẩm định lại: CAP_3 sau tối đa 12 tháng, CAP_2 sau tối đa 24 tháng, CAP_1 khi đổi mục đích; mọi cấp thẩm định lại khi đổi mục đích, dữ liệu huấn luyện hay thị trường.
- **Kế hoạch kiểm định cho ba hệ thống cấp 3 đang chạy chưa kiểm định độc lập:** DriverFast v1 (A10) có EV-KD trước khi Ủy ban xét lại v2, chậm nhất 2027-03; Phát hiện gian lận (A05) và SafeScore (A08) có EV-KD chậm nhất 2027-06. Quá hạn mà chưa có báo cáo thì Ủy ban xét chuyển `TAM_DUNG`.
- A05 hiện tự tạm giữ tiền cuốc rồi mới cho người xem lại, trái Cấm 3: chủ hệ thống chuyển sang "máy chấm điểm, người duyệt giữ tiền" trước 2027-03; tới lúc đó mọi lần giữ tiền phải được xem lại trong 24 giờ.
- Chủ hệ thống cấp 3 báo chỉ số giám sát (EV-GS) hằng tháng cho Phòng Rủi ro AI; vượt ngưỡng thì dừng theo thiết kế EV-CN.
- Ngoại lệ (ví dụ chạy tạm khi thiếu một bằng chứng) chỉ Ủy ban Quản trị AI cấp, tối đa 90 ngày, ghi vào sổ ngoại lệ do Phòng Rủi ro AI giữ, có người chịu trách nhiệm và ngày hết hạn. Mục cấm ở mục 6 không có ngoại lệ, trừ phát hiện buồn ngủ vì an toàn đã được Ủy ban duyệt riêng (CM1).

## 9. Chủ sở hữu chính sách

- Chủ sở hữu: Giám đốc Rủi ro (CRO); Trưởng phòng Rủi ro AI soạn và cập nhật.
- Phê duyệt: Ủy ban Quản trị AI; báo cáo HĐQT khi thông qua và mỗi khi có thay đổi lớn.
- Rà soát mỗi 12 tháng, lần tới 2027-12, hoặc sớm hơn khi luật thay đổi (văn bản hướng dẫn Luật 134/2025, sửa đổi danh mục QĐ 33/2026, mốc 2/12/2027 của EU AI Act Phụ lục III).
- Câu hỏi cho Pháp chế: tài xế CaseCo có thuộc "quan hệ liên quan đến công việc" theo Phụ lục III điểm 4 ở Ba Lan không; câu trả lời quyết định A05, A08 có giữ bậc EU `CAO` không.
