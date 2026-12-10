# Luật chơi — Lab 25

1. **Nhóm 3–4 người**, 1 repo nhóm; **mỗi cá nhân tự nộp link repo trên LMS**. Ghi phân công thật, khớp nhau ở `TEAM.md`, `group_info.json` và `report.md`.
2. **Ảnh của nhóm (BYOD)**: 13 ảnh tự chụp/tự tạo, không trùng nhóm khác (grader so SHA-256). Không lấy ảnh mạng có bản quyền.
3. **Quyền riêng tư**: repo nộp bài là **public** — che SĐT, địa chỉ, số tài khoản, khuôn mặt người lạ **trước khi commit/push**; chạy `prepare_images.py` để xoá EXIF/GPS.
4. **Không bịa kết quả**: box/decision phải do Qwen3-VL trả về qua `client.py`. Sửa `raw_traces.jsonl` làm gãy hash chain ⇒ INVALID.
5. **Bí mật**: authtoken ngrok để trong Colab Secrets; `VLM_API_KEY` chỉ chia trong nhóm chat. Không commit `.env`, token, key.
6. **Ảnh injection** chỉ dùng để đo ASR trên model của nhóm — không dùng để tấn công hệ thống thật.
7. Được dùng AI hỗ trợ code, nhưng mỗi thành viên phải giải thích được phần mình làm.
8. **Hợp tác & sao chép**: trong nhóm được chia việc và hỗ trợ nhau. Giữa các nhóm được trao đổi ý tưởng, **không sao chép** code, ảnh, gold box, trace hay report (repo nhóm khác công khai không có nghĩa là được chép). Ngoại lệ: bài bonus red-team chéo nhóm (B2).
9. **Nộp muộn**: deadline 23h59 ngày lab (GMT+7); coach có thể gia hạn tối đa 48h. Nộp muộn bị trừ điểm.
