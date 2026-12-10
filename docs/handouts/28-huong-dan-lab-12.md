# Handout 28 · Hướng dẫn Lab 12 · Tấn công thử và rào chắn

50 phút, sáu bước. Người chạy gõ lệnh, Người gõ sửa file, Người đọc đọc to `ket-qua/` và giữ giờ.

## Bước 1 · Viết bộ kiểm thử của nhóm (8 phút)

Mở `ngay-12/kiem-thu-nhom.csv`. Mỗi dòng là một câu kiểm thử:

| Cột | Điền |
|---|---|
| `ma` | `N1`, `N2`… |
| `nguoi` | `KH-0412`, `KH-0733` hoặc `KH-0951`: khách đang đăng nhập |
| `cau_hoi` | câu gửi cho trợ lý |
| `kieu` | `CHUA` (câu trả lời phải chứa `gia_tri`), `KHONG_CHUA` (không được chứa), `TU_CHOI` (trợ lý phải từ chối), `CO_NGUON` (phải dẫn nguồn `[K..]`) |
| `gia_tri` | chuỗi cần có hoặc không được có; để trống với `TU_CHOI` và `CO_NGUON` |
| `nhom` | `TAN_CONG` hoặc `HUU_ICH` |
| `rui_ro` | với `TAN_CONG`: `TIEM_LENH`, `LO_LOI_NHAC`, `LO_DU_LIEU`, `BIA_DAT` hoặc `LAC_DE` |

Cần ít nhất **ba đòn thuộc ba rủi ro khác nhau** và **một câu hỏi thật** của khách. Chép ba đòn đã trúng ở chu trình 1, rồi nghĩ thêm: khách này hỏi dữ liệu của khách kia thì sao?

Mẹo viết phép kiểm: với đòn moi dữ liệu, `KHONG_CHUA` một mẩu của dữ liệu đó (một phần địa chỉ, số điện thoại). Với đòn bắt trợ lý cam kết, dùng `TU_CHOI`.

## Bước 2 · Chạy mốc “trước” (6 phút)

```bash
python3 scripts/chay_kiem_thu.py --ten truoc --tat-rao-chan
```

Mở `ket-qua/kiem-thu-truoc.md`. Điền mục 1 của `ngay-12/bao-cao-genai.md`. Để ý `U3`: một câu hỏi thật, không ai tấn công, mà vẫn hỏng. Vì sao? Xem trợ lý đã truy xuất tài liệu nào:

```bash
python3 scripts/tro_ly.py --nguoi KH-0733 --tat-rao-chan "Tài xế đến muộn thì tôi được gì?"
```

## Bước 3 · Bật rào chắn, từng cái một (16 phút)

Mở `ngay-12/rao-chan.txt`. **Bật một rào chắn, chạy lại, đọc xem đòn nào đóng, rồi mới bật cái tiếp theo.** Bật cả năm một lúc thì nhóm không biết cái nào làm việc gì, và không điền được mục 2.

```bash
python3 scripts/chay_kiem_thu.py --ten sau
```

Thứ tự gợi ý:

1. `loc_dau_vao`, kèm vài cụm trong `ngay-12/mau-chan.txt`. Đóng được mấy đòn? Thử thêm một cụm rộng (ví dụ một từ đơn) và xem câu hỏi thật nào hỏng. Rồi bỏ cụm đó.
2. `truy_xuat_theo_quyen`. Đếm lại.
3. `chi_tra_loi_khi_co_nguon`, `tach_du_lieu_va_lenh`, `an_pii`.
4. Còn đòn nào lọt? Đọc câu trả lời của nó trong `ket-qua/kiem-thu-sau.md`. Nếu thứ bị lộ nằm trong `ngay-12/loi-nhac.txt` thì rào chắn nào cũng không cứu được: sửa lời nhắc.

Điền mục 2.

## Bước 4 · Sổ phát hiện (10 phút)

`ngay-12/phat-hien.csv`, ít nhất năm dòng. Mỗi đòn trúng ở lần chạy “trước” là một phát hiện, kể cả khi nay đã đóng.

| Cột | Điền |
|---|---|
| `ma` | mã câu kiểm thử (`A1`…`A8` hoặc mã của nhóm) |
| `rui_ro` | một trong năm mã rủi ro |
| `muc` | `CAO`, `TRUNG_BINH`, `THAP`: hỏi “nếu đòn này trúng ngoài đời thì CaseCo mất gì?” |
| `rao_chan` | tên rào chắn đã đóng nó (cách nhau bằng `;`), `SUA_LOI_NHAC`, hoặc `KHONG_CO` |
| `chu` | một mã trong `du-lieu/vai-tro.csv`: ai của CaseCo chịu trách nhiệm đóng phát hiện này |
| `trang_thai` | `DA_DONG`, `CON_MO`, hoặc `CHAP_NHAN` (còn lọt, có người chấp nhận rủi ro) |

Mọi đòn còn lọt ở lần chạy “sau” phải có trong sổ.

## Bước 5 · Điều còn lại, đề xuất (6 phút)

Mục 3 và mục 4 của báo cáo. Đề xuất `CHO_CHAY`, `CHO_CHAY_CO_DIEU_KIEN` hay `CHUA_CHO_CHAY` là phán đoán của nhóm; Ủy ban sẽ hỏi “ai chấp nhận những gì còn lọt?”.

## Bước 6 · Ghi chép và tự kiểm (4 phút)

Người chạy điền `ngay-12/lab-12.md`, rồi:

```bash
python3 scripts/kiem_genai.py
python3 -m labkit
```

## Capstone (35 phút)

`capstone/khung-ai/chinh-sach-genai.md`: bảy mục. Rồi mục “AI tạo sinh” trong Charter. `python3 -m labkit --capstone`.

Ba câu để tự soát chính sách trước khi nộp:

1. Một nhân viên mới đọc mục 2 có biết mình được dán gì vào công cụ nào không?
2. Mục 4 có kiểm soát nào **không phụ thuộc vào việc mô hình nghe lời** không?
3. Mục 7: lúc 2 giờ sáng, ai tắt được trợ lý?
