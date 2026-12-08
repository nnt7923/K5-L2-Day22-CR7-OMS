# Báo cáo nhóm Day 22 OMS

## Seat map và bộ dữ liệu

> Nháp: Hiếu. Trường rà lại trước khi chốt.

### Ca và gói đề

| Mục | Giá trị |
|---|---|
| Nhóm / Level / ca | CR7, L2, ca chiều |
| Mã gói | `class-b` (`class-b-student.zip`) |
| Ảnh bài làm | 20 ảnh `d22_wb01.jpg`–`d22_wb20.jpg`, RGB 960×640, `split=work` |
| Ảnh có pose (`pose_required=true`) | 8 ảnh: wb01, wb03, wb04, wb05, wb08, wb09, wb13, wb20 |
| Prelabel | 10 ảnh trống (`prelabel=none`, wb01–wb10) và 10 ảnh sửa từ `work_noisy.xml` (`prelabel=noisy`, wb11–wb20) |
| Gán độc lập lần 2 | OMS wb08, wb11, wb13, wb15, wb17; pose wb08, wb13, wb20 |
| Calibration (không nộp) | `d22_c01`–`d22_c04` có sẵn trong repo |
| Manifest | `qc/pack_manifest.jsonl` do `install-pack` tạo, giữ nguyên khi nộp. SHA-256 của 20 ảnh đã được kiểm khi cài gói. |

### Seat map áp dụng

Seat map `zoe_rear_v1` ([config/seat_maps/zoe_rear.json](../../config/seat_maps/zoe_rear.json)), camera `sviro_zoe_rear`, nhìn về băng ghế sau của Renault Zoe.

| Seat | Trạng thái | Vị trí trên ảnh |
|---|---|---|
| S1 (ghế lái) | `not_present` | Camera không thấy. Gán S1 là lỗi `E_SEAT_LAYOUT`. |
| S2 (ghế phụ) | `not_present` | Camera không thấy. Gán S2 là lỗi `E_SEAT_LAYOUT`. |
| S3 | `observable` | Ghế bên trái ảnh |
| S4 | `observable` | Chỗ giữa băng sau. Chỉ gán khi hông nằm giữa. Trong bộ ảnh này chỗ giữa thường trống. |
| S5 | `observable` | Ghế bên phải ảnh |

Quy ước nhóm thống nhất khi calibration:
- Seat xác định theo chỗ hông đặt lên bệ ghế, không theo đầu hay tay.
- Không suy seat chỉ từ tọa độ x. File seat map có `bands_x_fraction`, nhưng checker không dùng thông số này và STUDENT_LAB cấm suy ghế từ vị trí x.
- CVAT mặc định `seat=S3`, nên người gán phải kiểm lại từng box.
- `item` có thể mang `seat` S3–S5, hoặc `floor`/`other`.
- Hai `person` cùng seat là ca REVIEW. Người lớn bế trẻ là ngoại lệ hợp lệ.
- `child_seat` và `person` cùng seat là bình thường.
- Skeleton pose mang thuộc tính `seat` để nối với box `person` cùng ảnh.

### Nguồn dữ liệu và giấy phép

- **Nguồn:** SVIRO (Synthetic Vehicle Interior Rear Seat Occupancy), Renault Zoe, tập train, `source_revision=zoe_RGB_wholeImage`. Dias da Cruz, Wasenmüller, Beise, Stifter, Stricker, WACV 2020. https://sviro.kl.dfki.de/
- **Giấy phép:** CC BY-NC-SA 4.0, ghi công DFKI / SVIRO. Không dùng cho mục đích thương mại. Nếu sửa và phát lại thì giữ cùng giấy phép. Chi tiết ở [data/licenses/SVIRO.md](../../data/licenses/SVIRO.md) và [docs/DATA_USAGE.md](../../docs/DATA_USAGE.md).
- **Loại ảnh:** ảnh render tổng hợp (`capture_kind=synthetic`), không phải hành khách thật. Bộ ảnh không có trẻ thật, không có nhãn dây an toàn từ nguồn, và không nhìn thấy ghế trước.
- **Quản lý dữ liệu:** JPEG của gói lớp, file zip và `work_noisy.xml` chỉ giữ trên máy, không commit vào fork public. `.gitignore` đã chặn `/data/images/d22_w*.jpg`, `/data/prelabels/` và `*.zip`.

## Before/after và ca khó

Ghi tên ảnh, mã annotation khi có, bất đồng giữa hai lượt gán và cách reviewer xử lý. Nêu trường hợp pose chưa đủ scope kèm bằng chứng.

## QC và quyết định bàn giao

Liên kết phiếu QC và review log. Ghi Release, Hold hoặc Rework cùng căn cứ.

## Phân công và lệnh chạy lại

Liên kết TEAM.md. Ghi lệnh dùng để chuẩn hóa, chạy checker và kiểm bài nộp.
