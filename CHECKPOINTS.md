# Checkpoints — 3 giờ

| Mốc | Thời gian | Cần làm | Sản phẩm | Bạn cần hiểu | Tự kiểm tra |
|---|---|---|---|---|---|
| CP1 | 0:00–0:40 | Bước 1–2: chụp 13 ảnh, `prepare_images.py`, gán nhãn; song song Infra Lead dựng Colab | Ảnh trong `submission/images/`, `gold.jsonl`, endpoint chạy | Vai trò của 5 split; vì sao gán gold box trước khi gọi model; vì sao phải xoá EXIF và che thông tin cá nhân | `run_lab.py check` sạch, `run_lab.py ping` → `pong` |
| CP2 | 0:40–1:10 | `geometry.py` + Bước 3 probe/converter | `convention_probe.json`, `converter.py` | IoU là gì; thang và thứ tự trục của box Qwen3-VL; vì sao phải đo thay vì đoán | `pytest -k "iou or box or wilson or prediction"` pass, `convention_probe.json` có quy ước đúng |
| CP3 | 1:10–1:40 | Bước 4 token sweep | `token_sweep.csv` | Quan hệ giữa `max_pixels`, visual token, latency, bộ nhớ; ý nghĩa của sweet spot | `token_sweep.csv` ≥ 4 mức, có sweet spot |
| CP4 | 1:40–2:15 | Bước 5–6 main + overlay + `enforce_consistency` | `predictions_main.jsonl`, `overlays/` | Quyết định phải đi kèm vùng bằng chứng; quy tắc nhất quán; IoU@0.5 khác Decision Accuracy thế nào | Overlay hợp lý: box đỏ nằm gần box xanh |
| CP5 | 2:15–2:45 | Bước 7 abstention + injection, viết `DEFENDED_SYSTEM_PROMPT` | `predictions_stress.jsonl` | Khi nào phải từ chối; ASR là gì; phòng thủ Zero-Trust; vì sao N=3 cần Wilson CI | File có đủ dòng baseline + defended |
| CP6 | 2:45–3:00 | Bước 8: report, điền `TEAM.md`, commit + push, mỗi người nộp link LMS | `report.md`, `TEAM.md`, link repo trên LMS | Grader kiểm chứng box từ trace thế nào; giới hạn của kết quả nhóm | `report.md` không còn TODO, đủ 11 mục, `pytest tests/test_public.py` pass |

Mục tiêu là nộp ngay trong buổi; **hạn chót 23h59 ngày lab (GMT+7)**, xem [SUBMISSION.md](SUBMISSION.md).

Sau 3:00 (tuỳ chọn, bonus tối đa 10 điểm): chạy `python src/run_bonus.py all`, rồi chép `outputs/bonus/bonus_report.md` sang `bonus/bonus_report.md` để nộp (xem [BONUS.md](BONUS.md)).

Bị kẹt > 10 phút ở một mốc: báo coach.
