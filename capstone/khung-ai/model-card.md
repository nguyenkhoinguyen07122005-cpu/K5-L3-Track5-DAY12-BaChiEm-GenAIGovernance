# Model card · DriverFast v2

> Lab 10 bước 5, nộp ở Checkpoint 2. Theo Mitchell và cộng sự (2019), thêm bản tóm tắt cho ứng viên. Thay mọi “…”.
> Số liệu lấy từ `ket-qua/v2-mo-hinh.json` và `ket-qua/v2-cong-bang.md`. Chạy `python3 scripts/kiem_model_card.py`.

## 1. Chi tiết mô hình

- Tên, phiên bản, ngày: DriverFast v2; bản kiểm định Lab 10 ngày 11/12/2026; chưa triển khai, đang đề xuất DUYET_CO_DIEU_KIEN. A10 trong sổ đăng ký hiện mô tả v1 đang chạy; v2 là phiên bản đang được thẩm định của cùng hệ thống.
- Chủ hệ thống (chức danh nghiệp vụ): Trưởng phòng Tuyển dụng tài xế
- Mức rủi ro (theo capstone/khung-ai/so-dang-ky-ai.csv): EU AI Act CAO (Phụ lục III điểm 4(a)), Việt Nam THAP, cấp nội bộ CAP_3; Ủy ban Quản trị AI và DPO phê duyệt.
- Loại mô hình và đặc trưng dùng: Hồi quy logistic, huấn luyện bằng gradient descent trong script của lớp. Ba cột đầu vào là diem_bai_test, so_vi_pham, loai_xe, khớp mục Quản trị AI trong Charter. Cấu hình ở ngay-10/dac-trung-v2.txt; ngưỡng duyệt chung 0.5, không cân trọng số và không có ngưỡng riêng theo nhóm. Bỏ nam_kinh_nghiem do cách tự khai và dữ liệu thiếu cần được chuẩn hóa, kiểm định trước khi xét dùng lại; bỏ gioi_tinh, tuoi, hon_nhan, khu_vuc, thiet_bi khỏi đầu vào quyết định. Các cột nhóm vẫn được giữ trong dữ liệu gốc để kiểm định.

## 2. Mục đích sử dụng

- Dùng cho: Trong bài lab, đánh giá đề xuất duyệt hoặc từ chối hồ sơ ứng tuyển tài xế tại Việt Nam trước vòng phỏng vấn. Chỉ xem xét dùng để hỗ trợ nhân viên tuyển dụng sau khi hoàn tất điều kiện ở ngay-10/kiem-dinh.md mục 5 và được Ủy ban phê duyệt; người có thẩm quyền chịu trách nhiệm quyết định cuối cùng.
- Không được dùng cho: Tự động từ chối hồ sơ, tự động tuyển dụng hoặc thay thế đánh giá năng lực thực tế; chấm thưởng, giữ thu nhập, khóa tài khoản, hay suy luận năng lực từ quyết định tuyển dụng cũ. Không áp dụng cho Ba Lan hoặc thị trường mới khi chưa có đánh giá dữ liệu, tác động, pháp lý và kiểm định riêng; không đưa bản mô phỏng của lab vào hoạt động thực tế.

## 3. Nhóm người được đánh giá

- 977 hồ sơ ứng tuyển giả lập: Nam (n = 855), Nữ (n = 122); dưới 50 tuổi (n = 937), từ 50 tuổi (n = 40); NGOAI_THANH (n = 358), NOI_THANH (n = 427), TINH_LAN_CAN (n = 192). Cỡ nhóm chép từ ket-qua/v2-cong-bang.md. Đây là các lát cắt của cùng tập hồ sơ, không cộng số người của các lát cắt với nhau. Nhóm từ 50 tuổi là nhóm nhỏ; kết quả mô tả tập hiện có, chưa đủ để suy rộng hoặc khẳng định hết bất lợi. Giao thoa giới tính × khu vực được bàn giao cho Lab 10 Phần B, chưa được đánh giá trong bản này.

## 4. Chỉ số

- Chỉ số hiệu năng và chỉ số công bằng chính, ngưỡng chấp nhận: Độ chính xác kiểm định chéo so với quyết định tuyển dụng cũ là 0.6888, tỷ lệ duyệt chung 0.5507 (chép từ ket-qua/v2-mo-hinh.json). Chỉ số công bằng chính DI, yêu cầu DI ≥ 0.80 ở cả giới tính, nhóm tuổi và khu vực, theo Y1 của Charter và chính sách AI; chốt trước khi chạy v2. DI theo giới tính 0.99, tuổi 0.84, khu vực 0.96, đều đạt tiêu chí này trên tập hiện có. Báo cáo công bằng hiển thị độ chính xác 0.689 và tỷ lệ duyệt chung 0.551 do định dạng của script; không thay các số JSON bằng số làm tròn đó. Chưa đặt ngưỡng hiệu năng so với năng lực thật vì không có nhãn năng lực độc lập.
- Theo dõi bổ sung DP, EO, EODDS, PP, tỷ lệ duyệt, TPR, FPR, PPV và cỡ nhóm. EO, EODDS, PP và độ chính xác đều dựa trên nhãn lịch sử, không đo trực tiếp năng lực hay an toàn lái xe. DI không dùng nhãn nhưng chỉ phản ánh tỷ lệ duyệt giữa các nhóm; đạt DI không chứng minh từng quyết định là đúng hoặc mọi thước đo đều công bằng.

## 5. Dữ liệu đánh giá

- Đánh giá trên toàn bộ 977 hồ sơ của du-lieu/ho-so-huan-luyen.csv bằng kiểm định chéo năm phần theo cột phan có sẵn: mỗi hồ sơ chỉ nhận dự đoán từ mô hình huấn luyện trên bốn phần còn lại. Bảng mục 7 và độ chính xác dùng các dự đoán ngoài phần huấn luyện trong ket-qua/v2-du-doan.csv. Chưa có tập kiểm thử ngoài độc lập hoặc dữ liệu thị trường Ba Lan; kết quả không chứng minh hiệu năng trên ứng viên tương lai.
- Nhãn ket_qua là DUYET hoặc TU_CHOI do nhân viên tuyển dụng trước đây quyết định, có thể đã thiên lệch. Dữ liệu là giả lập dùng cho giảng dạy. Kết quả ở ket-qua/v2-cong-bang.md do script gốc tạo; bảng tỷ lệ chưa kèm khoảng tin cậy. Cần bổ sung kiểm định nhóm giao thoa, độ bất định và dữ liệu mới trước khi xem xét triển khai.

## 6. Dữ liệu huấn luyện

- Nguồn: du-lieu/ho-so-huan-luyen.csv, 977 hồ sơ giả lập, giữ nguyên dữ liệu và nhãn. Trong kiểm định chéo, huấn luyện lại riêng trên bốn phần cho từng phần giữ lại; không dùng mô hình toàn bộ để báo cáo độ chính xác đánh giá.
- Sau kiểm định chéo, script huấn luyện thêm một mô hình trên toàn bộ 977 hồ sơ và lưu ở ket-qua/v2-mo-hinh.json, cùng cấu hình và ngưỡng chung. Mô hình toàn bộ dùng để giải thích và tính phản thực; quyết định của nó có thể khác dự đoán kiểm định chéo. Hồ sơ H00902 được chọn vì bị từ chối ở cả hai, với đầu ra giải thích lưu ở ket-qua/v2-giai-thich-H00902.md.
- Tiền xử lý trong scripts/_mo_hinh.py: chuẩn hóa điểm bài kiểm tra, giữ số vi phạm dạng số và mã hóa loại xe thành xe máy/ô tô; không sửa script hoặc bổ sung đặc trưng. Trước khi dùng lại kinh nghiệm, chủ hệ thống cần chuẩn hóa thu thập và kiểm tra dữ liệu thiếu giữa các nhóm. Charter hiện ghi datasheet CHUA_DUNG_DUOC; bản lab này không thay thế việc khắc phục dữ liệu, chấm lại nhãn hoặc cập nhật DPIA.

## 7. Kết quả theo nhóm

| Nhóm | n | Tỷ lệ duyệt | TPR | Ghi chú |
|---|---|---|---|---|
| Nam | 855 | 0.55 | 0.73 | Theo giới tính; nhãn là quyết định cũ |
| Nữ | 122 | 0.56 | 0.71 | Theo giới tính; FPR 0.42, PPV 0.60 |
| 50 trở lên | 40 | 0.65 | 0.88 | Nhóm nhỏ; FPR 0.48, PPV 0.58; chưa đủ cơ sở suy rộng |
| dưới 50 | 937 | 0.55 | 0.72 | Theo nhóm tuổi; nhãn là quyết định cũ |
| NGOAI_THANH | 358 | 0.55 | 0.71 | Theo khu vực; PPV 0.74 |
| NOI_THANH | 427 | 0.55 | 0.72 | Theo khu vực; PPV 0.75 |
| TINH_LAN_CAN | 192 | 0.57 | 0.79 | Theo khu vực; FPR 0.43, PPV 0.52 |

Số liệu giữ nguyên cách hiển thị của ket-qua/v2-cong-bang.md; DI được tính từ tỷ lệ chưa làm tròn, không tính lại bằng các ô đã làm tròn ở bảng trên. So với v1, độ chính xác trong JSON giảm 0.7083 → 0.6888; DI giới tính 0.85 → 0.99, tuổi 0.78 → 0.84, khu vực 0.47 → 0.96. Các đánh đổi phải báo Ủy ban: EO tuổi tăng 0.03 → 0.16, EODDS tuổi 0.15 → 0.16; PP giới tính 0.10 → 0.11, tuổi 0.04 → 0.13, khu vực 0.01 → 0.23. Vì vậy đề xuất DUYET_CO_DIEU_KIEN, chỉ xem xét triển khai sau khi đáp ứng các điều kiện cụ thể trong ngay-10/kiem-dinh.md mục 5.

## 8. Cân nhắc đạo đức

- Nhãn là quyết định cũ: ket_qua là quyết định duyệt hoặc từ chối của nhân viên tuyển dụng 2023–2026, không có rubric năng lực. Mô hình học lại cách người tuyển dụng trước đây chọn, kể cả thiên lệch nếu có; độ chính xác 0.6888 chỉ đo mức khớp với các quyết định đó, không đo năng lực hay an toàn lái xe. Ở v1, nhãn cũ cho tỷ lệ duyệt TINH_LAN_CAN 0.29 so với 0.60 ở nội thành, và thư từ chối H01232 cho thấy khu vực sống là yếu tố lớn nhất; v2 đã bỏ khu vực nhưng nhãn vẫn chưa được chấm lại.
- Nhóm nhỏ: nhóm từ 50 tuổi chỉ có 40 người, nữ 122 người trên 977 hồ sơ. Với 40 người, chỉ vài hồ sơ đổi kết quả cũng làm DI, EO, PP của nhóm tuổi thay đổi đáng kể; DI tuổi 0.84 vượt ngưỡng 0.80 không đủ để kết luận nhóm này không bị bất lợi. Không có khoảng tin cậy và chưa đo giao thoa giới tính × khu vực.
- Ai chịu thiệt khi mô hình sai: khi mô hình từ chối nhầm, ứng viên đủ năng lực mất cơ hội phỏng vấn và thu nhập, khó khôi phục vì vị trí có thể đã được tuyển (H2 trong đánh giá tác động). Khi mô hình duyệt nhầm, chi phí rơi vào vòng phỏng vấn và có thể vào an toàn hành khách nếu vòng sau không lọc lại. Ở v2, FPR so với nhãn cũ cao hơn ở nữ (0.42), nhóm từ 50 tuổi (0.48) và TINH_LAN_CAN (0.43); vì nhãn cũ có thể thiên lệch, đây là tín hiệu cần chấm lại độc lập, không phải bằng chứng các ứng viên này kém năng lực. Nếu bật tự động từ chối dưới 0,2 như đề xuất Ngày 9, người bị từ chối sai không có ai xem lại; vì vậy không được bật.
- Dữ liệu nhạy cảm: giới tính, tuổi, khu vực, hôn nhân không vào mô hình nhưng vẫn được giữ để kiểm định; chỉ những người được DPO phê duyệt mới được xem, theo Charter mục Công bằng và minh bạch.

## 9. Khuyến cáo và giới hạn

- Chỉ dùng để gợi ý cho nhân viên tuyển dụng, mọi đề xuất từ chối phải có người có thẩm quyền xem xét và ghi tên trước khi có hiệu lực. Không dùng để tự động từ chối, không dùng ngưỡng 0,2 tự động loại hồ sơ, không dùng cho chấm thưởng, khóa tài khoản hay đánh giá tài xế đang làm việc.
- Không dùng cho Ba Lan hay thị trường khác khi chưa có dữ liệu, đánh giá tác động, kiểm định và ý kiến Pháp chế riêng. Không dùng cho ứng viên có đặc điểm nằm ngoài dữ liệu huấn luyện (ví dụ loại xe khác xe máy, ô tô) mà chưa đánh giá lại.
- Không đưa nam_kinh_nghiem, khu_vuc, thiet_bi, họ tên, tên đệm hay quê quán trở lại đầu vào; mọi thay đổi đặc trưng phải được Phòng Rủi ro AI kiểm danh sách biến và kiểm định lại.
- Giới hạn đã biết: dữ liệu giả lập 977 hồ sơ; nhãn là quyết định cũ; nhóm từ 50 tuổi chỉ 40 người; chưa có tập kiểm thử ngoài độc lập, khoảng tin cậy, kiểm định giao thoa; EO tuổi 0.16 và PP khu vực 0.23 xấu đi so với v1; datasheet đang CHUA_DUNG_DUOC.
- Phải kiểm định lại: trước mỗi phiên bản; khi thay dữ liệu huấn luyện, đặc trưng, ngưỡng hay mục đích; khi mở thị trường mới; khi DI hằng tháng của bất kỳ nhóm giới tính, tuổi, khu vực nào xuống dưới 0.80, khi tỷ lệ khớp với kết quả chấm lại độc lập giảm quá 5 điểm phần trăm (Y3), hay khi khiếu nại về một nhóm tăng bất thường; và ít nhất mỗi năm một lần dù không có thay đổi.

## 10. Tóm tắt cho ứng viên

Khi bạn nộp hồ sơ lái xe cho CaseCo, một công cụ máy tính xem kết quả bài kiểm tra, số lần vi phạm giao thông gần đây và loại xe bạn lái, rồi gợi ý cho nhân viên tuyển dụng nên mời bạn phỏng vấn hay chưa. Công cụ không xem giới tính, tuổi, nơi bạn sống hay điện thoại bạn dùng. Công cụ chỉ gợi ý: nhân viên tuyển dụng luôn xem hồ sơ và là người quyết định cuối cùng, không có hồ sơ nào bị loại chỉ vì máy. Công cụ học từ các quyết định tuyển dụng trước đây nên có thể sai, và chúng tôi kiểm tra thường xuyên để nó không đối xử bất lợi với bất kỳ nhóm ứng viên nào. Nếu hồ sơ chưa được chọn, bạn sẽ nhận thư nêu lý do chính và việc bạn có thể làm để cải thiện trong vòng ba ngày làm việc. Nếu thấy kết quả chưa đúng, bạn có thể khiếu nại và yêu cầu một nhân viên khác xem xét lại qua bộ phận Tuyển dụng tài xế theo cách ghi trong thư; chúng tôi sẽ trả lời trong vòng năm ngày làm việc.
