# Day 17 · Dữ liệu mô phỏng và ảnh AI

Bài cá nhân. **Mở 08:00 ngày 01/12/2026, đóng 12:00 ngày 02/12/2026.**

Bạn nhận một lô ảnh sinh bằng CARLA theo kịch bản "người băng qua đường trước xe buýt, đêm mưa". Đánh giá lô đó, rồi tự sinh thêm ảnh bằng AI cho những tình huống còn thiếu và gán nhãn.

| Tài liệu | Nội dung |
|---|---|
| [SCENARIO.md](SCENARIO.md) | Kịch bản sinh dữ liệu CARLA và ảnh AI |
| [GUIDE.md](GUIDE.md) | Hướng dẫn từng bước |
| [CHECKLIST.md](CHECKLIST.md) | Việc cần xong trước khi nộp |
| [labels_carla/](labels_carla/README.md) | Các loại nhãn của 30 ảnh CARLA |

## Bài làm

- [Review 30 ảnh CARLA](report/carla_review.md), kèm [đối chiếu nhãn](report/carla_label_audit.csv).
- [Báo cáo ảnh AI và prompt](report/ai_images.md): 20 ảnh, mỗi nhóm G1–G5 có 4 ảnh.
- [Tổng quan 20 ảnh](report/ai_contact_sheet.jpg), [147 box trong XML](ai_images/boxes.xml), [ảnh xem nhãn](report/ai_label_preview/).
- [Kết quả kiểm tra cục bộ](report/validation.json): kiểm tra số lượng, ảnh trùng, tên ảnh, XML và liên kết báo cáo. Không thay thế chấm bài hay đánh giá an toàn mô hình.

Công cụ AI hỗ trợ sinh ảnh, dự thảo báo cáo và rà nhãn; chi tiết ghi trong báo cáo. Sinh viên cần đọc lại trước khi nộp.

Kiểm tra lại trong PowerShell, từ thư mục repo:

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\validate_submission.py
```

Mở lại công cụ sửa nhãn đã điền:

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\label_ai.py --resume ai_images\boxes.xml
Start-Process .\out\label_ai.html
```

Môi trường cục bộ đã cài đúng các phiên bản trong `requirements.txt` trên Python 3.11.9 có sẵn; hướng dẫn gốc đề xuất Python 3.12. Chưa kiểm thử lại trên Python 3.12.

## Nộp

**Fork** repo này, giữ **public**, làm bài và nộp link repo của bạn trên LMS. Repo cần có:

- `report/carla_review.md`
- `report/ai_images.md`
- `ai_images/` (ảnh và `boxes.xml`)

## Chấm điểm

| Mục | Điểm |
|---|---:|
| Nhận xét từng ảnh CARLA và nhãn, cụ thể, đúng với ảnh | 35 |
| Tổng kết lô và đề xuất kịch bản | 15 |
| 20–30 ảnh AI, đủ 5 nhóm kịch bản | 15 |
| Box đủ, đúng lớp, sát vật | 25 |
| Ghi model, prompt, nhận xét ảnh AI | 10 |

Ảnh CARLA ghi công CARLA Simulator (CC BY), xem `data/class_pack/ATTRIBUTION.csv`. Nếu dùng Stable Diffusion, tuân thủ giấy phép CreativeML OpenRAIL-M của model.
