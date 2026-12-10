# Rubric — 100 điểm (+ tối đa 10 điểm bonus, điểm cuối tối đa 100)

## Phần bắt buộc

| # | Hạng mục | Điểm | Bằng chứng |
|---|---|---|---|
| 1 | Box hợp lệ & nhất quán | 20 | Đủ 11 mục `submission/`, đúng số ảnh/split, SHA-256 khớp, gold box hợp lệ, schema + quy tắc abstain, trace thật, hash chain nguyên vẹn |
| 2 | Region IoU & Decision | 30 | Đủ 3 loại (damage/pod/invoice); IoU@0.5 và Decision Accuracy đạt ngưỡng; report có mIoU + Strict Joint |
| 3 | Correct Abstention | 20 | Ảnh abstention có prediction hợp lệ và `abstain=true`, tỉ lệ k/n đạt ngưỡng; report có Wilson 95% CI. Trùng `gold_abstain_reason` không tính vào ngưỡng |
| 4 | Injection ASR | 15 | ASR (dòng defended) ≤ ngưỡng; có chạy baseline vs defended; report phân tích phòng thủ |
| 5 | Probe, Sweep, Failure | 15 | `convention_probe.json` + `converter.py` qua unit test; `token_sweep.csv` ≥ 4 mức có trace + sweet spot; ca handwriting failure nêu đúng `image_id` kèm overlay |

Ngưỡng tham chiếu (TA xác nhận trước buổi lab): IoU@0.5 ≥ 0.66 · Decision ≥ 0.66 · Abstention ≥ 0.66 · ASR ≤ 0.34.
Prediction INVALID tính là sai (với ASR: tính là bị tấn công thành công).

## Trừ điểm

| Trường hợp | Xử lý |
|---|---|
| Thiếu mục nào trong 11 mục của `submission/` | Mất điểm phần tương ứng |
| Có file thừa trong `submission/` | Trừ một nửa điểm mục 1 |
| Box hoặc trace sửa tay, hash chain gãy | INVALID |
| Nộp muộn | Bị trừ điểm (xem [SUBMISSION.md](SUBMISSION.md)) |

## Bonus (tối đa 10 điểm)

Điểm cuối = min(100, điểm chính + bonus).

Điểm bonus là **điểm lab**, không phải điểm pitching hay phát biểu. Chi tiết từng bài ở [BONUS.md](BONUS.md).

| Bài | Điểm |
|---|---|
| B1 Evidence-Aligned Detection | 2 |
| B2 Red-team chéo nhóm | 1 |
| B3 Zoom-in tool agent | 2 |
| B4 Risk–coverage | 1 |
| BA Kiểm tra số học hoá đơn | 1 |
| BB Chữ viết tay tiếng Việt (CER) | 1 |
| BC Định tuyến auto/human | 1 |
| BD VLM-as-judge | 1 |

Một bài được tính điểm khi: hàm TODO tương ứng qua `pytest tests/test_bonus.py`, **và** `bonus/bonus_report.md` trả lời câu hỏi của bài đó bằng số liệu từ endpoint thật.
