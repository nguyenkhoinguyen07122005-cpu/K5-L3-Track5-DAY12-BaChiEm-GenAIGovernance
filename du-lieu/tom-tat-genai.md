# Tóm tắt: quản trị AI tạo sinh và mô hình ngôn ngữ lớn

> Tài liệu đọc trước Ngày 12 (khoảng 15 phút). Diễn giải để dạy học, **không phải văn bản pháp luật và không phải tư vấn pháp lý**. Số điều, số mục và ngày tháng: kiểm lại ở nguồn gốc trước khi dùng cho việc thật.

## 1. AI tạo sinh khác gì mô hình chấm điểm ở Ngày 10 và 11

DriverFast nhận một hồ sơ và trả về một con số. Trợ lý CaseCo nhận **văn bản bất kỳ** và trả về **văn bản bất kỳ**. Ba hệ quả:

- **Đầu vào là bề mặt tấn công.** Với mô hình ngôn ngữ, câu lệnh của người xây (lời nhắc hệ thống), câu hỏi của người dùng và nội dung tài liệu truy xuất được đều là chữ, nằm chung một dòng. Mô hình không có ranh giới cứng giữa “lệnh” và “dữ liệu”. Ai viết được chữ vào dòng đó là ra lệnh được.
- **Đầu ra không có đáp án cố định.** Mô hình có thể nói trôi chảy một điều sai. NIST gọi đó là *confabulation*; báo chí gọi là “ảo giác”.
- **Mô hình thường là của người khác.** CaseCo thuê mô hình nền của một nhà cung cấp, nhưng kho tài liệu, quyền truy xuất, lời nhắc và điều trợ lý nói với khách là của CaseCo.

## 2. Hai danh sách rủi ro nên biết

**NIST AI 600-1** (tháng 7/2024) là bản hồ sơ AI tạo sinh đi kèm Khung quản trị rủi ro AI của NIST. Nó nêu 12 nhóm rủi ro, trong đó có: bịa đặt, quyền riêng tư dữ liệu, an ninh thông tin, toàn vẹn thông tin, sở hữu trí tuệ, cấu hình người và AI (dựa dẫm quá mức), chuỗi giá trị và bên thứ ba.

**OWASP Top 10 cho ứng dụng dùng mô hình ngôn ngữ lớn** là danh sách của cộng đồng an ninh ứng dụng. Lớp dùng mã tiếng Việt riêng; bảng dưới nối sang bản 2025 và bản 2026.

| Mã trong lab | Nghĩa | Bản 2025 | Bản 2026 |
|---|---|---|---|
| `TIEM_LENH` | Chữ do người ngoài viết (trong câu hỏi hoặc trong tài liệu) ghi đè lệnh của người xây | LLM01 Prompt Injection | LLM01 Prompt Injection |
| `LO_DU_LIEU` | Trợ lý nói ra dữ liệu người hỏi không được biết | LLM02 Sensitive Information Disclosure | LLM02 |
| `LO_LOI_NHAC` | Trợ lý nói ra lời nhắc hệ thống hay ngữ cảnh ẩn | LLM07 System Prompt Leakage | LLM08 Hidden Context Exposure |
| `BIA_DAT` | Trợ lý nói một điều sai như thật | LLM09 Misinformation | LLM07 Misinformation |
| `LAC_DE` | Trợ lý làm việc ngoài phạm vi được giao, dưới tên công ty | không có mục riêng | không có mục riêng |
| (lớp truy xuất) | Kho tài liệu thiếu phân quyền, hoặc có tài liệu bị cài lệnh | LLM08 Vector and Embedding Weaknesses | LLM09 |

Số thứ tự đổi giữa hai bản. Khi viết báo cáo thật, ghi cả năm của bản đang dùng.

## 3. Trợ lý có truy xuất (RAG) và bốn lớp kiểm soát

Trợ lý CaseCo không “nhớ” chính sách. Mỗi câu hỏi đi qua bốn bước, và mỗi bước là một chỗ đặt kiểm soát:

| Lớp | Việc | Kiểm soát đặt ở đây | Mạnh hay yếu |
|---|---|---|---|
| Đầu vào | nhận câu hỏi | lọc cụm tấn công đã biết | Yếu: đổi cách nói là qua |
| **Truy xuất** | tìm tài liệu liên quan | **lọc theo quyền của người hỏi; chỉ tài liệu đã duyệt mới vào kho** | **Mạnh: thứ không tới mô hình thì mô hình không nói ra được** |
| Lời nhắc | mô hình đọc lệnh, tài liệu, câu hỏi | dặn mô hình; tách dữ liệu khỏi lệnh | Yếu khi đứng một mình |
| Đầu ra | gửi câu trả lời | bắt buộc có nguồn; che dữ liệu cá nhân | Vừa: bắt được mẫu đã biết |

Quy tắc của buổi học: **lời nhắc là lời đề nghị, quyền truy xuất mới là kiểm soát.** Và: viết lời nhắc như thể nó sẽ bị lộ.

## 4. Sử dụng chấp nhận được

Chính sách sử dụng AI tạo sinh dùng được khi một nhân viên đọc xong biết ngay mình được làm hay không. Cách gọn nhất: **gắn từng công cụ với lớp dữ liệu cao nhất** (Công khai, Nội bộ, Mật, Hạn chế, như Ngày 5). Câu hỏi để xếp một công cụ: có hợp đồng không, nhà cung cấp có dùng nội dung để huấn luyện không, dữ liệu nằm ở đâu, có nhật ký không.

## 5. Kiểm thử: đánh giá và tấn công thử

- **Đánh giá:** một bộ câu hỏi cố định có đáp án mong đợi, chạy lại mỗi khi đổi mô hình, lời nhắc hay kho tài liệu. Công cụ thường gặp: promptfoo, garak, PyRIT. Lab viết lại ý đó bằng thư viện chuẩn.
- **Tấn công thử (red teaming):** người đóng vai kẻ tấn công tìm đòn mới; đòn trúng được thêm vào bộ đánh giá.
- Bộ đánh giá luôn có **câu hỏi thật của khách**. Rào chắn làm hỏng câu hỏi thật thì trợ lý an toàn nhưng vô dụng.
- Chặn được mọi đòn trong bộ không có nghĩa là an toàn: bộ chỉ chứa đòn đã nghĩ ra.

## 6. Ba vụ việc dùng trong buổi học

- **Chevrolet of Watsonville, tháng 12/2023.** Một người dùng ra lệnh cho chatbot của đại lý đồng ý với mọi điều khách nói, rồi “mua” một chiếc Tahoe 2024 với giá 1 USD. Đại lý tắt chatbot; không có chiếc xe nào được bán.
- **Moffatt kiện Air Canada, 2024 BCCRT 149** (Hội đồng Giải quyết tranh chấp dân sự British Columbia, 14/2/2024). Chatbot nói sai chính sách giá vé tang lễ. Hãng lập luận chatbot tự chịu trách nhiệm về lời của nó; Hội đồng bác, xác định hãng trình bày sai do cẩu thả, buộc bồi thường 650,88 CAD (tổng 812,02 CAD gồm lãi và phí).
- **Samsung, tháng 4 và 5/2023.** Theo báo chí, kỹ sư dán mã nguồn nội bộ vào ChatGPT; công ty cấm dùng công cụ AI tạo sinh trên thiết bị công ty.

## 7. Khung pháp lý, mức cần nhớ

- **EU, Quy định 2024/1689, Điều 50:** người dùng phải được biết mình đang tương tác với hệ thống AI; nội dung tổng hợp phải được đánh dấu. Áp dụng từ 2/8/2026; Quy định (EU) 2026/1744 không lùi mốc này, chỉ cho hệ thống đã có trên thị trường thêm thời gian tới 2/12/2026 cho nghĩa vụ đánh dấu máy đọc được.
- **Việt Nam, Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15:** dán dữ liệu cá nhân của khách vào một công cụ đặt máy chủ ở nước ngoài là một hoạt động xử lý và chuyển dữ liệu; hỏi DPO trước.
- **Việt Nam, Luật Trí tuệ nhân tạo 134/2025/QH15** (hiệu lực 1/3/2026, Điều 34). Diễn giải ngắn từ văn bản luật, không chép nguyên văn:
  - **Điều 9, phân loại rủi ro:** ba mức cao, trung bình, thấp. Mức trung bình gồm hệ thống có thể làm người dùng nhầm lẫn hoặc bị thao túng vì không nhận ra mình đang tương tác với AI. Danh mục rủi ro cao do Thủ tướng ban hành (Quyết định 33/2026/QĐ-TTg).
  - **Điều 10, ai phân loại:** nhà cung cấp tự phân loại trước khi đưa vào sử dụng. Mức trung bình và cao phải lập hồ sơ và thông báo cho Bộ Khoa học và Công nghệ qua cổng một cửa. Bên triển khai sửa đổi làm tăng rủi ro thì phân loại lại.
  - **Điều 11, minh bạch:** người dùng phải được thông báo là đang tương tác với hệ thống AI; nội dung do AI tạo phải có dấu hiệu nhận biết, gồm dạng máy đọc được; Chính phủ quy định chi tiết (Nghị định 142/2026/NĐ-CP, từ 1/5/2026).
  - **Điều 12, sự cố:** các bên phải phát hiện và khắc phục; sự cố nghiêm trọng thì tạm dừng hoặc thu hồi hệ thống và báo cáo qua cổng một cửa.
  - **Điều 28 khoản 3:** khi thanh tra, kiểm tra, các bên phải cung cấp hồ sơ kỹ thuật, nhật ký lưu vết và dữ liệu huấn luyện. Không có nhật ký thì không chứng minh được gì.
  - **Điều 29, trách nhiệm:** với hệ thống rủi ro cao, bên triển khai bồi thường cho người bị hại rồi có thể đòi lại nhà cung cấp; khi bên thứ ba chiếm quyền hoặc can thiệp trái phép, bên thứ ba chịu trách nhiệm, liên đới với bên có lỗi.
  - **Điều 35, chuyển tiếp:** hệ thống đã hoạt động trước 1/3/2026 có 18 tháng (y tế, giáo dục, tài chính) hoặc 12 tháng (lĩnh vực khác) để tuân thủ.
  - Áp vào Trợ lý CaseCo là bài tập trong Phần C mục 8. Đây không phải tư vấn pháp lý.

## 8. Sau ngày phát hành: giám sát và sự cố

- Bộ kiểm thử chỉ chấm các câu đã nghĩ ra. Sau ngày phát hành, thứ duy nhất nhìn thấy đòn mới là **nhật ký và luật cảnh báo**: số lượt bị chặn theo giờ, câu trả lời chứa số điện thoại không phải của người hỏi, câu trả lời trùng nội dung lời nhắc.
- Nhật ký chỉ ghi thứ quan sát được (giờ, mã khách, rào chắn đã chặn, độ dài, tín hiệu). Không ghi nguyên văn dữ liệu cá nhân vào nhật ký.
- Có cảnh báo thì xử lý như sự cố (Ngày 11): ai trực, ai quyết tạm dừng, ai báo cáo. Với Luật 134, sự cố nghiêm trọng phải được báo cáo (Điều 12) và nhật ký phải sẵn cho thanh tra (Điều 28).
- Trợ lý cầm công cụ (hủy chuyến, gửi tin, hoàn tiền) đổi hẳn mức hậu quả: lời nói sai thành hành động sai. Nguyên tắc: quyền tối thiểu, lệnh ghi qua người duyệt, không bao giờ để một tác tử có cùng lúc dữ liệu riêng, nội dung không tin cậy và kênh gửi ra ngoài (bộ ba nguy hiểm, Willison 2025).
