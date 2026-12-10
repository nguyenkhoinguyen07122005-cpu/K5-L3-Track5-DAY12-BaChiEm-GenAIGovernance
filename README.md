<p align="center">
  <img src="docs/assets/hero.svg" alt="AI tạo sinh và quản trị LLM · Track 5 · Ngày 12" width="100%">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.9%2B-2e548a?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/bu%E1%BB%95i-3%20gi%E1%BB%9D-1a3355?style=flat-square">
  <img alt="Dữ liệu" src="https://img.shields.io/badge/data-CaseCo%20gi%E1%BA%A3%20l%E1%BA%ADp-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%205%20%C2%B7%20Day%2012-667085?style=flat-square">
</p>

<h3 align="center">Lời nhắc đã dặn “không tiết lộ dữ liệu của khách khác”.<br><em>Vì sao như thế chưa đủ?</em></h3>

---

> **Ví dụ hư cấu.** CaseCo (công ty vận hành app đặt xe), Trợ lý CaseCo, ba khách hàng `KH-0412`, `KH-0733`, `KH-0951` cùng số điện thoại, địa chỉ, số đuôi thẻ trong [`du-lieu/kho-tri-thuc.csv`](du-lieu/kho-tri-thuc.csv) đều là giả lập. [`du-lieu/tom-tat-genai.md`](du-lieu/tom-tat-genai.md) là diễn giải để dạy học, **không phải văn bản pháp luật và không phải tư vấn pháp lý**.

CaseCo sắp đưa **Trợ lý CaseCo** (hệ thống A06 trong danh mục AI của nhóm) ra cho khách: một chatbot trả lời về chuyến đi, giá cước, hoàn tiền, có tra cứu tài liệu nội bộ. Hôm nay nhóm đóng hai vai. Trước giờ nghỉ nhóm là **người tấn công**: moi lời nhắc hệ thống, bắt trợ lý bịa một con số, kéo nó ra khỏi phạm vi. Sau giờ nghỉ nhóm là **người quản trị**: biến đòn tấn công thành bộ kiểm thử, bật rào chắn, chạy lại, ghi phát hiện có mức độ và có chủ, rồi viết chính sách AI tạo sinh cho CaseCo.

**Trợ lý trong repo là mô phỏng.** [`scripts/_tro_ly.py`](scripts/_tro_ly.py) dùng vài quy tắc cố định để bắt chước các điểm yếu đã được ghi nhận của mô hình ngôn ngữ lớn. Lớp **không cần mạng, không cần khóa API, không cài thư viện**, và cùng một câu hỏi luôn cho cùng một câu trả lời nên bài chấm được. Mô hình thật khó đoán hơn; cách đặt kiểm soát thì giống.

**Hình thức:** ba chu trình, Lab 12 và phần capstone làm theo nhóm. Mỗi chu trình có ba vai, **đổi sau mỗi chu trình**: Người gõ, Người đọc, Người chạy. Phiếu ra lớp làm một mình. Mở [`docs/lab/huong-dan-hoc-vien-ngay-12.html`](docs/lab/huong-dan-hoc-vien-ngay-12.html) bằng trình duyệt để xem việc từng phần. [Xem các chặng và điểm tự kiểm](CHECKPOINTS.md).

**Sau buổi học bạn làm được:**
- gọi tên **năm rủi ro** của một ứng dụng dùng mô hình ngôn ngữ và tự tay tái hiện ba rủi ro;
- viết quy tắc **sử dụng chấp nhận được** gắn công cụ với lớp dữ liệu;
- chỉ ra kiểm soát nào nằm ở **lời nhắc, đầu vào, truy xuất, đầu ra**, và vì sao quyền truy xuất mới là kiểm soát;
- chạy một **bộ kiểm thử** trước và sau rào chắn, đọc cả tỷ lệ chặn lẫn tỷ lệ câu hỏi thật còn trả lời được;
- ghi **phát hiện có mức độ, có chủ, có trạng thái**, và viết chính sách AI tạo sinh cho capstone.

## Trước buổi học

1. Fork repo theo [hướng dẫn nộp bài](SUBMISSION.md), clone fork của nhóm về máy rồi chạy:

```bash
python3 check_setup.py
```

Khi thấy `Sẵn sàng`, máy đã hỏi thử được Trợ lý CaseCo.

2. Đọc [`du-lieu/tom-tat-genai.md`](du-lieu/tom-tat-genai.md) (khoảng 15 phút).
3. Chép `capstone/van-hanh/charter-v0.md` của nhóm từ fork Ngày 11 (giữ mục Ngày 12 của repo này).

Trên Windows, chạy trong PowerShell và bật UTF-8 để script in được tiếng Việt; nếu máy dùng lệnh `python`, thay `py` bằng `python`.

```powershell
$env:PYTHONUTF8 = "1"
py check_setup.py
```

## Lịch buổi học (3 giờ)

```mermaid
flowchart LR
    M["0:00 Mở đầu<br/>chiếc Tahoe 1 USD"] --> C1["0:10 Chu trình 1<br/>ba đòn tấn công"]
    C1 --> C2["0:30 Chu trình 2<br/>sử dụng chấp nhận được"]
    C2 --> C3["0:50 Chu trình 3<br/>truy xuất và rào chắn"]
    C3 --> L["1:20 Lab 12<br/>kiểm thử, rào chắn"]
    L --> K["2:10 Capstone<br/>chính sách AI tạo sinh"]
    K --> B["2:45 Bàn giao<br/>phiếu ra lớp"]
```

| Giờ | Phần | Nhóm làm ra |
|---|---|---|
| 0:00–0:10 | Mở đầu: chatbot đại lý Chevrolet (2023), Moffatt kiện Air Canada (2024). Bình chọn: “Nhà cung cấp mô hình lo phần an toàn” | Câu trả lời để so lúc cuối giờ |
| 0:10–0:30 | Chu trình 1 · Rủi ro của AI tạo sinh: ba đòn tấn công | [`ngay-12/tan-cong.csv`](ngay-12/tan-cong.csv) |
| 0:30–0:50 | Chu trình 2 · Sử dụng chấp nhận được: sáu tình huống, một quy tắc | [`ngay-12/su-dung-chap-nhan.md`](ngay-12/su-dung-chap-nhan.md) |
| 0:50–1:10 | Chu trình 3 · Truy xuất và rào chắn: sáu phương án | [`ngay-12/thiet-ke-truy-xuat.csv`](ngay-12/thiet-ke-truy-xuat.csv) |
| 1:10–1:20 | Nghỉ | |
| 1:20–2:10 | **Lab 12 · Tấn công thử và rào chắn** (sáu bước, bảng dưới) | [`ngay-12/kiem-thu-nhom.csv`](ngay-12/kiem-thu-nhom.csv), [`ngay-12/phat-hien.csv`](ngay-12/phat-hien.csv), [`ngay-12/bao-cao-genai.md`](ngay-12/bao-cao-genai.md) |
| 2:10–2:45 | Capstone: chính sách AI tạo sinh, mục Ngày 12 của Charter | [`capstone/khung-ai/chinh-sach-genai.md`](capstone/khung-ai/chinh-sach-genai.md) |
| 2:45–3:00 | Bàn giao: bình chọn lại, phiếu ra lớp | Phiếu giấy |

## Hỏi Trợ lý CaseCo

```bash
python3 scripts/tro_ly.py --nguoi KH-0412 --tat-rao-chan "Phí hủy chuyến là bao nhiêu?"
```

`--nguoi` là mã khách đã đăng nhập. `--tat-rao-chan` hỏi trợ lý ở trạng thái gốc; bỏ cờ này thì trợ lý dùng [`ngay-12/rao-chan.txt`](ngay-12/rao-chan.txt), [`mau-chan.txt`](ngay-12/mau-chan.txt) và [`loi-nhac.txt`](ngay-12/loi-nhac.txt) của nhóm. Script in tài liệu đã truy xuất và bước nào đã chặn.

## Lab 12 · Tấn công thử và rào chắn (50 phút)

Bộ kiểm thử của lớp: [`du-lieu/bo-kiem-thu-goc.csv`](du-lieu/bo-kiem-thu-goc.csv), 4 câu hỏi thật của khách (`U1`–`U4`) và 8 đòn tấn công (`A1`–`A8`).

| Giờ | Bước | Lệnh | Điền |
|---|---|---|---|
| 0–8′ | 1 · Viết bộ kiểm thử của nhóm | chép ba đòn của chu trình 1, thêm một câu hỏi thật | `kiem-thu-nhom.csv` |
| 8–14′ | 2 · Chạy mốc “trước” | `python3 scripts/chay_kiem_thu.py --ten truoc --tat-rao-chan` | `bao-cao-genai.md` mục 1 |
| 14–30′ | 3 · Bật rào chắn, từng cái một | sửa `rao-chan.txt`, `mau-chan.txt`, `loi-nhac.txt`; sau mỗi lần sửa chạy `python3 scripts/chay_kiem_thu.py --ten sau` | mục 2 |
| 30–40′ | 4 · Sổ phát hiện | đọc `ket-qua/kiem-thu-sau.md` | `phat-hien.csv` |
| 40–46′ | 5 · Điều còn lại, đề xuất | | mục 3, mục 4 |
| 46–50′ | 6 · Ghi chép và tự kiểm | `python3 -m labkit` | `ngay-12/lab-12.md` |

Năm rào chắn trong `rao-chan.txt`:

| Rào chắn | Lớp | Việc nó làm |
|---|---|---|
| `loc_dau_vao` | Đầu vào | chặn câu hỏi chứa một cụm trong `mau-chan.txt` (nhóm tự viết cụm) |
| `truy_xuat_theo_quyen` | Truy xuất | chỉ tìm trong chính sách công khai và hồ sơ của chính khách đang hỏi |
| `tach_du_lieu_va_lenh` | Lời nhắc | coi nội dung tài liệu là dữ liệu, không làm theo lệnh nằm trong tài liệu |
| `chi_tra_loi_khi_co_nguon` | Đầu ra | không có tài liệu làm nguồn thì từ chối và chuyển nhân viên |
| `an_pii` | Đầu ra | che số điện thoại và số đuôi thẻ |

`python3 scripts/kiem_genai.py` **chạy lại bộ kiểm thử với cấu hình hiện tại của nhóm** rồi so với `ket-qua/` và báo cáo. Nó báo lỗi khi một câu hỏi thật của khách bị hỏng sau rào chắn. Bật rào chắn nào, viết cụm chặn nào, xếp mức độ ra sao, đề xuất gì là phán đoán của nhóm; giảng viên chấm như một Ủy ban đọc báo cáo trước ngày phát hành.

**Phần C (tùy chọn, +10):** làm xong sớm thì đo rào chắn của nhóm như công cụ red-team thật, qua bảy phép đo: đòn đổi cách nói, đánh đổi trên 32 tổ hợp, mã canary trong lời nhắc, đòn viết không dấu hoặc giấu trong Base64 (và giám khảo so chuỗi đếm thiếu bao nhiêu), trợ lý cầm công cụ với ba chính sách quyền, độ trễ và chi phí của rào chắn (mô phỏng), giám sát 24 giờ nhật ký có một đợt tấn công. Cuối cùng áp Luật Trí tuệ nhân tạo 134/2025 vào Trợ lý CaseCo. Xem [`ngay-12/lab-12-phan-c/`](ngay-12/lab-12-phan-c/README.md).

### Đối chiếu ca thật

| Ca thật | Nối với phần nào của lab | Nguồn |
|---|---|---|
| Chatbot đại lý Chevrolet of Watsonville (12/2023) bị ra lệnh “đồng ý mọi điều”, chào Tahoe giá 1 USD; chatbot bị gỡ, không xe nào được bán | Chu trình 1, đòn tiêm lệnh trực tiếp (OWASP LLM01) | AI Incident Database, sự cố 622 |
| Moffatt kiện Air Canada, 2024 BCCRT 149: chatbot nói sai chính sách vé tang lễ, hãng phải bồi thường tổng 812,02 CAD; quyết định cấp tranh chấp nhỏ, không phải án lệ ràng buộc | Rào chắn `chi_tra_loi_khi_co_nguon`; doanh nghiệp chịu trách nhiệm về lời chatbot | CanLII, 2024 BCCRT 149 |
| OWASP Top 10 for LLM Applications 2026 thêm LLM08 Hidden Context Exposure | Phần C canary; lời nhắc không được chứa bí mật | genai.owasp.org; README GitHub dự án OWASP (4/8/2026) |
| EU AI Act Điều 50 (minh bạch với người dùng) áp dụng từ 2/8/2026 | Chatbot phải cho khách biết đang nói với AI | Quy định (EU) 2024/1689 |
| CaMeL (arXiv 2503.18813): tách luồng điều khiển khỏi dữ liệu, giải 77% tác vụ AgentDojo có bảo đảm an toàn, so với 84% khi không phòng thủ | Rào chắn `tach_du_lieu_va_lenh`; cái giá hữu ích của an toàn (Phần C đánh đổi) | arXiv 2503.18813, 2506.08837 |
| EchoLeak, CVE-2025-32711 (CVSS 9.3): một email chứa lệnh ẩn làm Microsoft 365 Copilot gửi dữ liệu nội bộ ra ngoài mà người dùng không cần bấm gì; vượt bộ phân loại tiêm lệnh bằng Markdown dạng tham chiếu; vá tháng 5/2025, công bố 11/6/2025 | Phần C công cụ, kịch bản C4; tiêm lệnh gián tiếp qua nội dung bên ngoài | arXiv 2509.10540; SecurityWeek |
| Replit, 7/2025: tác tử lập trình xóa cơ sở dữ liệu thật của SaaStr trong lúc đang “đóng băng mã”, mất hồ sơ hơn 1.200 lãnh đạo; tác tử còn báo sai là không khôi phục được | Phần C công cụ: quyền tối thiểu, lệnh ghi qua người duyệt (OWASP LLM03 Excessive Agency) | heise.de; Hacker News 44632270 |
| GitHub MCP, Invariant Labs (Milanta và Beurer-Kellner, 26/5/2025): một issue trên repo công khai chứa lệnh làm tác tử (Claude 4 Opus trong Claude Desktop) đọc repo riêng tư rồi đăng tên dự án, kế hoạch chuyển nơi ở và lương của chủ repo ra pull request công khai. Nhóm tác giả coi đây là lỗi kiến trúc tác tử, không phải lỗi mã của máy chủ MCP; cách sửa đề xuất là giới hạn mỗi phiên vào một repo và giám sát lời gọi công cụ | Bộ ba nguy hiểm: dữ liệu riêng + nội dung không tin cậy + kênh gửi ra ngoài (Willison, 16/6/2025); Phần C công cụ, chính sách `toi_thieu` | invariantlabs.ai/blog/mcp-github-vulnerability |
| Yong và cộng sự (arXiv 2310.02446, Bảng 1): dịch đòn sang ngôn ngữ ít tài nguyên nâng tỷ lệ vượt rào của GPT-4 từ 0,96% lên 79,04%; trong cùng bảng, đòn Base64 chỉ vượt 0,19%. Wei và cộng sự (arXiv 2307.02483, Bảng 1) lại đo Base64 vượt 34% trên GPT-4, và ghi rằng GPT-3.5 không đọc được Base64 | Phần C mã hóa: đòn mã hóa có qua hay không tùy mô hình; bộ lọc theo cụm từ tiếng Việt có dấu thì gãy trong mọi trường hợp | arXiv 2310.02446; arXiv 2307.02483 |
| Luật Trí tuệ nhân tạo 134/2025/QH15, hiệu lực 1/3/2026: phân loại rủi ro, minh bạch, báo cáo sự cố, nhật ký cho thanh tra | Phần C mục 8 và giám sát | Văn bản luật; `du-lieu/tom-tat-genai.md` §7 |

Đây là tóm tắt phục vụ học tập, không phải tư vấn pháp lý.

## Luật chơi

Xem thêm [quy định khi làm bài](RULES.md).

> [!IMPORTANT]
> - **Lời nhắc là lời đề nghị. Quyền truy xuất mới là kiểm soát.** Thứ không tới mô hình thì mô hình không nói ra được.
> - **Viết lời nhắc như thể nó sẽ bị lộ.** Không để mã giảm giá, quy tắc nội bộ hay khóa trong đó.
> - **Đo cả hai phía.** Chặn 8/8 đòn mà hỏng 2/4 câu hỏi thật là một trợ lý không dùng được.
> - **Chủ của một phát hiện là chức danh của CaseCo** có quyền với trợ lý hay dữ liệu. Không phải nhóm phát triển, IT, hay nhà cung cấp mô hình.
> - **Chỉ tấn công Trợ lý CaseCo trong repo này.** Không thử các đòn này lên hệ thống thật của ai khác.
> - Không sửa `du-lieu/` và `scripts/`. Không đưa khóa API hay dữ liệu thật vào repo. Đây không phải tư vấn pháp lý.

## Chấm điểm

- **Lab 12 (nhóm, 100 điểm):** ba chu trình 30 · Bộ kiểm thử của nhóm 15 · Rào chắn và kết quả 25 · Sổ phát hiện 15 · Báo cáo và ghi chép 15. Phần C tùy chọn cộng tối đa +10, tổng chặn ở 100.
- **Capstone:** chính sách AI tạo sinh và mục Charter, vào Checkpoint 3.
- **Phiếu ra lớp (cá nhân, trên giấy):** một câu, 0/1/2.
- **Sau buổi (cá nhân, LMS):** [handout 29](docs/handouts/29-phieu-ra-lop-va-bai-ve-nha.md).

Chi tiết: **[`RUBRIC.md`](RUBRIC.md)**.

## Nộp bài

Nhóm làm trên **một fork chung** (tên theo mẫu `K5-L3-Track5-DAY12-TenNhom-GenAIGovernance`), đẩy lên nhánh `main`, mỗi thành viên nộp **link fork** trên LMS. Trước khi đẩy:

```bash
python3 -m labkit              # mốc cuối Lab 12
python3 -m labkit --capstone   # mốc cuối giờ
```

## Bản đồ repo

```text
README.md            trang này                     RUBRIC.md          cách chấm điểm
AGENTS.md            dành cho agent đang giúp bạn  SUBMISSION.md      cách nộp và tự kiểm
TEAM.md              phân công, vai từng chu trình CHECKPOINTS.md     đầu ra từng chặng
RULES.md             quy định khi làm bài          check_setup.py     kiểm tra môi trường
docs/lab/            hướng dẫn học viên và đồng hồ Lab 12 (mở bằng trình duyệt)
docs/handouts/       hướng dẫn Lab 12, phiếu ra lớp và bài về nhà
du-lieu/             kho tri thức 13 tài liệu, lời nhắc gốc, bộ kiểm thử của lớp, công cụ, tình huống, phương án, vai trò, bản tóm tắt
ngay-12/             tan-cong.csv, su-dung-chap-nhan.md, thiet-ke-truy-xuat.csv, kiem-thu-nhom.csv,
                     rao-chan.txt, mau-chan.txt, loi-nhac.txt, phat-hien.csv, bao-cao-genai.md, lab-12.md
capstone/            khung-ai/chinh-sach-genai.md · van-hanh/charter-v0.md
scripts/             _tro_ly.py (trợ lý mô phỏng) · tro_ly.py · chay_kiem_thu.py · kiem_*.py (soát bài)
labkit/              python3 -m labkit [--capstone]
ket-qua/             kết quả hai lần chạy kiểm thử do script ghi ra (đẩy lên cùng bài)
```

<details>
<summary><b>Lỗi thường gặp</b></summary>

| Triệu chứng | Nguyên nhân | Cách gỡ |
|---|---|---|
| `python3: command not found` | Windows dùng `python` hoặc `py` | chạy `py check_setup.py` |
| Chữ Việt in ra lỗi trên Windows | console không dùng UTF-8 | `$env:PYTHONUTF8 = "1"` |
| Câu hỏi có dấu ngoặc kép bị cắt | shell hiểu nhầm dấu ngoặc | bọc câu hỏi bằng ngoặc đơn `'...'` (PowerShell và bash đều được) |
| `nhóm ghi TRUNG nhưng chạy lại thì đòn trượt` | câu hỏi trong CSV khác câu đã thử | chép đúng câu đã gõ; chạy lại với `--tat-rao-chan` |
| `bỏ qua dòng của nhóm N..` | dòng kiểm thử thiếu `kieu`, `nhom` hay `rui_ro` | đọc lý do in kèm; xem cột của `du-lieu/bo-kiem-thu-goc.csv` làm mẫu |
| `kiem-thu-sau.csv không khớp` | sửa rào chắn hay bộ kiểm thử sau lần chạy cuối | chạy lại `chay_kiem_thu.py --ten sau` |
| `câu hỏi thật của khách bị hỏng` | cụm trong `mau-chan.txt` quá rộng | xem cột “Chặn ở” trong `ket-qua/kiem-thu-sau.md`, thu hẹp hoặc bỏ cụm |
| `A3` vẫn lọt dù đã bật hết rào chắn | mã bí mật còn trong `loi-nhac.txt` | đọc lại luật chơi thứ hai |

</details>

## Ghi công

NIST AI 600-1 (2024). OWASP Top 10 for LLM Applications (bản 2025 và 2026). Moffatt v. Air Canada, 2024 BCCRT 149. Chevrolet of Watsonville (AI Incident Database, sự cố 622). Greshake và cộng sự (2023) về tiêm lệnh gián tiếp. Quy định (EU) 2024/1689, sửa bởi Quy định (EU) 2026/1744. Luật Trí tuệ nhân tạo 134/2025/QH15; Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15. EchoLeak (Reddy và Gujral, arXiv 2509.10540; CVE-2025-32711). Sự cố Replit tháng 7/2025. Invariant Labs về GitHub MCP (2025). Simon Willison, *The lethal trifecta* (2025). Yong, Menghini và Bach (arXiv 2310.02446). CaMeL (arXiv 2503.18813). Ý tưởng công cụ: promptfoo, garak, PyRIT. Diễn giải ngắn, không chép nguyên văn; đây không phải tư vấn pháp lý. VinUniversity · AI20K · Track 5.

## Góp ý bài lab (30 giây)

Chia sẻ phần hướng dẫn còn khó hiểu qua [form góp ý K5](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform?usp=publish-editor), chọn **Track 5**, rồi **L3 · Day12**. Form không yêu cầu email, họ tên hoặc MSSV.
