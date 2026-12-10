# Nộp bài

Bài **nhóm 3–4 người**. Mỗi nhóm có **1 repo fork** trên GitHub, và **mỗi cá nhân tự nộp link repo đó trên LMS**.

## Hình thức nộp

1. **Chỉ trưởng nhóm** fork repo đề bài, đặt đúng tên (mục dưới) ngay lúc fork, và giữ repo **public** (fork của repo public không chuyển sang private được).
2. Trưởng nhóm mời các thành viên làm collaborator. Các thành viên **clone fork của trưởng nhóm**, không tự fork.
3. Mỗi cá nhân tự dán **cùng một link repo nhóm** vào LMS. Ai chưa tự nộp link trên LMS thì tính là chưa nộp.

## Quy tắc đặt tên repo

```
K5-<L3A/L3B>-Track3-DAY25-TenNhom-VisionAgent
```

Ví dụ: `K5-L3A-Track3-DAY25-Nhom01-VisionAgent`. Tên nhóm viết không dấu, không khoảng trắng.

## Deadline

- **23h59 ngày lab (GMT+7, giờ Việt Nam).** Coach có thể gia hạn tối đa 48h.
- TA chấm **commit cuối cùng trên nhánh `main`** trước hạn (hoặc hạn đã gia hạn). Commit sau hạn tính là nộp muộn.
- Nộp muộn bị trừ điểm.

## Cấu trúc nộp bài

**Gốc repo:** [TEAM.md](TEAM.md) đã điền đủ.

**Thư mục `submission/`** — đúng 11 mục (xem README "Cấu trúc nộp bài"):

| File | Bắt buộc |
|---|---|
| `group_info.json`, `submission/images/`, `gold.jsonl` | ✔ |
| `convention_probe.json`, `converter.py`, `token_sweep.csv` | ✔ |
| `predictions_main.jsonl`, `predictions_stress.jsonl`, `raw_traces.jsonl` | ✔ |
| `overlays/`, `report.md` | ✔ |

File thừa trong `submission/` bị trừ điểm (xem [RUBRIC.md](RUBRIC.md)). Code bạn làm trong `src/lab25/` có sẵn trong repo, không chấm riêng.

**Thư mục `bonus/`** (tuỳ chọn, xem [BONUS.md](BONUS.md)): `bonus_report.md` và `bonus_gold.jsonl`. Bonus là điểm lab (tối đa 10), **không phải** điểm pitching hay phát biểu.

## Các bước nộp

1. Kiểm tra theo checklist bên dưới.
2. `git add`, `git commit`, `git push` lên nhánh `main` của repo nhóm.
3. Mở link repo trong cửa sổ ẩn danh để chắc repo public và đã có bài mới nhất.
4. Mỗi thành viên tự nộp link trên LMS.

> [!WARNING]
> `submission/raw_traces.jsonl` là **hash chain**. Khi nhiều người cùng chạy model, hãy chạy **lần lượt**:
> `git pull` → chạy lệnh → commit và push `raw_traces.jsonl` ngay. Không chạy song song trên nhiều máy rồi merge,
> không tự sửa conflict của file này — chuỗi hash gãy thì bài bị INVALID.

## Checklist kiểm tra trước khi nộp

- [ ] `python src/run_lab.py check` sạch (lệnh này chỉ kiểm tra `group_info.json`, ảnh và `gold.jsonl`)
- [ ] `pytest tests/test_public.py` pass
- [ ] Đủ 11 mục trong `submission/`, không có file thừa
- [ ] `report.md` không còn TODO
- [ ] `TEAM.md` điền đủ, mỗi thành viên có mục riêng
- [ ] Tên repo đúng quy tắc, repo public
- [ ] Mỗi cá nhân đã tự nộp link trên LMS

## Che thông tin cá nhân & bí mật

- Repo **public**: che mọi số điện thoại, địa chỉ, số tài khoản, khuôn mặt, tên người nhận trên ảnh **trước khi `git add`**. Xoá ở commit sau thì ảnh vẫn còn trong lịch sử git.
- Chạy `python src/prepare_images.py` để xoá EXIF/GPS.
- Không commit `.env`, token, API key, `.venv`, `outputs/`.
