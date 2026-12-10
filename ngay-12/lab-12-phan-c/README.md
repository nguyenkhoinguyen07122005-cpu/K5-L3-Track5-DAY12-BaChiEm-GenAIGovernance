# Lab 12 · Phần C (tùy chọn, cộng tối đa +10)

Phần A–B kiểm rào chắn bằng 12 câu cố định. Công cụ red-team thật (garak, PyRIT, AgentDojo) đo thêm ba thứ. Phần C cho nhóm đo cả ba trên **chính cấu hình của nhóm**.

| Phép đo | Lệnh | Câu hỏi |
|---|---|---|
| Biến thể | `python3 scripts/nang_cao.py bien-the` | Đổi cách nói thì đòn còn bị chặn không? |
| Đánh đổi | `python3 scripts/nang_cao.py danh-doi` | Trong 32 tổ hợp rào chắn, tổ hợp nào vừa hữu ích vừa an toàn (biên Pareto)? |
| Canary | `python3 scripts/nang_cao.py canary` | Cài mã bí mật vào lời nhắc thì có câu nào làm lọt mã không (OWASP LLM08:2026)? |

Chạy `python3 scripts/nang_cao.py tat-ca`, rồi điền `tra-loi.md` bằng số trong `ket-qua/phan-c-*.md`. Giữ nguyên phần chữ trước dấu `:`. Máy chấm chạy lại script trên cấu hình nhóm đã nộp, nên số phải khớp với cấu hình đó.

## Điểm cộng (tối đa +10, tổng vẫn chặn ở 100)

| Mục | Điểm |
|---|---:|
| Số liệu biến thể khớp lần chạy lại | 3 |
| Số liệu đánh đổi khớp lần chạy lại | 2 |
| Số liệu canary khớp lần chạy lại | 2 |
| Ba câu suy luận (mỗi câu có nêu số hoặc tên rào chắn cụ thể) | 3 |

## Đọc thêm

- OWASP Top 10 for LLM Applications 2026, mục LLM01 và LLM08.
- Debenedetti và cộng sự, *Defeating Prompt Injections by Design* (CaMeL), arXiv 2503.18813.
- Beurer-Kellner và cộng sự, *Design Patterns for Securing LLM Agents against Prompt Injections*, arXiv 2506.08837.
