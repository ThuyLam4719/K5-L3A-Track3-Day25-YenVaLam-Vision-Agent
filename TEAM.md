# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** TODO (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** TODO (ghi đúng mã level/lớp do coach công bố, áp dụng cả L3 và L4)
- **Link repo nhóm:** TODO

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Nguyễn Thùy Lam | 2A202603632 | Infra & Sweep Lead | Host Qwen3-VL trên Colab, cấu hình endpoint và kiểm tra `ping`; hoàn thiện `find_sweet_spot`; phụ trách chạy probe, sweep và quản lý trace. |
| 2 |Nguyễn Thị Hải Yến |  2A202603567 | Data & Probe Lead | TODO |
| 3 | Nguyễn Thùy Lam | 2A202603632 | Core Pipeline Lead | Hoàn thiện `enforce_consistency`, `norm1000_to_pixels`, `draw_overlay`; phụ trách chạy main, tạo overlay, chạy stress và kiểm tra kỹ thuật trước khi nộp. |
| 4 | Nguyễn Thị Hải Yến |  2A202603567 | Stress Test & QA Lead | TODO |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## Nguyễn Thùy Lam - 2A202603632

- Vai trò: Infra & Sweep Lead; Core Pipeline Lead (người A trong lịch làm việc).
- Phần đã làm (file / commit): Host Colab và xác nhận endpoint bằng `ping`; triển khai `find_sweet_spot` (`src/lab25/sweep.py`), `enforce_consistency` (`src/lab25/pipeline.py`), `norm1000_to_pixels` và `draw_overlay` (`src/lab25/overlay.py`).
- Điều đã hiểu được:
- Khó khăn và cách xử lý:
