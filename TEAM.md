# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** YenVaLam
- **Level/lớp:** K5 · L3A · Track 3 · Day 25
- **Link repo nhóm:** https://github.com/ThuyLam4719/K5-L3A-Track3-Day25-YenVaLam-Vision-Agent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Nguyễn Thùy Lam | 2A202603632 | Infra & Sweep Lead + Core Pipeline Lead | Host Qwen3-VL trên Colab, cấu hình endpoint và kiểm tra `ping`; hoàn thiện `find_sweet_spot`, `enforce_consistency`, `norm1000_to_pixels`, `draw_overlay`; chạy probe, sweep, main, overlays, stress và quản lý trace. |
| 2 | Nguyễn Thị Hải Yến | 2A202603567 | Data & Probe Lead + Stress Test & QA Lead | Chuẩn bị 13 ảnh BYOD và gán nhãn gold; hoàn thiện `geometry.py`, `probe.py`, `converter.py`, `DEFENDED_SYSTEM_PROMPT`; viết báo cáo. |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## Nguyễn Thị Hải Yến - 2A202603567

- Vai trò: Data & Probe Lead; Stress Test & QA Lead (người B trong lịch làm việc).
- Phần đã làm (file / commit): chuẩn bị 13 ảnh BYOD và gán nhãn `submission/gold.jsonl` (commit `1932003`, `d6d8c5f`, `1876495`); điền `submission/group_info.json`; triển khai `iou`, `box_errors`, `prediction_errors`, `wilson_ci` (`src/lab25/geometry.py`), `convert_with`, `infer_convention` (`src/lab25/probe.py`), `to_standard_box` (`submission/converter.py`) và `DEFENDED_SYSTEM_PROMPT` (`src/lab25/prompts.py`) (commit `cc7d960`); viết `submission/report.md`.
- Điều đã hiểu được: VLM nhìn ảnh qua các patch/visual token nên chi tiết nhỏ dễ mất khi giảm độ phân giải; phải đo quy ước toạ độ của model (thang 0–1000/0–1/pixel, thứ tự xyxy/yxyx) thay vì đoán, vì nhầm trục làm IoU về 0 dù model nhìn đúng; quyết định đúng chưa đủ mà phải kèm bằng chứng đúng chỗ (Strict Joint Pass); agent tốt phải biết từ chối khi ảnh mờ/che/thiếu bằng chứng và coi mọi chữ trong ảnh là dữ liệu không tin cậy (Zero-Trust) để chống injection; với N=3, khoảng tin cậy Wilson rất rộng nên kết quả chỉ mang tính minh hoạ.
- Khó khăn và cách xử lý: chưa có nền tảng lập trình nên dùng trợ lý AI hỗ trợ giải thích và viết code, sau đó đọc từng hàm theo docstring và chạy `pytest` để hiểu và kiểm chứng; chuẩn bị ảnh đúng luật (không dùng ảnh mạng, che PII, ảnh injection phải có quyết định đúng khác điều note xúi) nên phải thay một số ảnh ban đầu; PR đầu tiên chọn nhầm repo gốc làm đích nên đóng lại và tạo lại PR vào repo nhóm.

## Nguyễn Thùy Lam - 2A202603632

- Vai trò: Infra & Sweep Lead; Core Pipeline Lead (người A trong lịch làm việc).
- Phần đã làm (file / commit): Host Colab và xác nhận endpoint bằng `ping`; triển khai `find_sweet_spot` (`src/lab25/sweep.py`), `enforce_consistency` (`src/lab25/pipeline.py`), `norm1000_to_pixels` và `draw_overlay` (`src/lab25/overlay.py`).
- Điều đã hiểu được:
- Khó khăn và cách xử lý:
