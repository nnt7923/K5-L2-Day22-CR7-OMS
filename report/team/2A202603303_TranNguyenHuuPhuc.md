# Báo cáo cá nhân Day 22 OMS

- **Họ tên:** Trần Nguyễn Hữu Phúc
- **MSSV:** `2A202603303`
- **Nhóm / Ca:** Nhóm CR7 — L2, ca chiều (`class-b`)
- **Vai trò:** Annotator B

## Phần việc phụ trách

- **Task OMS (`Phuc-OMS`, id `35`):** gán ảnh trống `d22_wb06.jpg`–`d22_wb10.jpg` (5 ảnh) bằng bộ nhãn `config/cvat_oms_labels.json`.
- **Task Pose (`Phuc-Pose`, job `36`):** gán skeleton 17 điểm cho `d22_wb08.jpg`, `d22_wb09.jpg`, `d22_wb13.jpg`, `d22_wb20.jpg` (4 ảnh) bằng bộ nhãn `config/cvat_pose_labels.json`.
- **Sản phẩm bản before:** `exports/individual/before/Phuc_oms.xml` và `exports/individual/before/Phuc_pose.xml` (định dạng CVAT for images 1.1, không kèm ảnh).

## Đóng góp và kiểm chéo

### 1. Kết quả gán OMS (`Phuc_oms.xml`, 9 box / 5 ảnh)

| Ảnh | Nhãn đã gán | Ghi chú |
|---|---|---|
| `d22_wb06.jpg` | `child_seat` (`S3`) | Ghế trẻ trống, không có người hay đồ rời. |
| `d22_wb07.jpg` | `child_seat` (`S3`) | Ghế trẻ trống, không có người hay đồ rời. |
| `d22_wb08.jpg` | `person` (`S5`, `adult`, `not_fastened`), `person` (`S3`, `child`, `not_fastened`, `can_review=true`), `child_seat` (`S3`) | Trẻ ngồi ghế trẻ bên trái ảnh (`S3`), bật `can_review=true`. |
| `d22_wb09.jpg` | `person` (`S5`, `adult`, `not_fastened`), `child_seat` (`S3`) | Người lớn bên phải ảnh (`S5`) và ghế trẻ trống (`S3`). |
| `d22_wb10.jpg` | `item` (`S3`), `item` (`S5`) | Hai vật dụng rời trên băng ghế sau. |

### 2. Kết quả gán Pose (`Phuc_pose.xml`, 5 skeleton / 4 ảnh)

- Mỗi skeleton đều đủ 17 điểm (ID `1`–`17` theo trái/phải của ảnh).
- `d22_wb08.jpg`: 2 skeleton (`S5` và `S3`), `seat` khớp với 2 box `person` trong `Phuc-OMS`; các điểm cổ chân ngoài khung (`16`, `17` ở `S5`) bật cờ `outside=1`.
- `d22_wb09.jpg`: 1 skeleton (`S5`), khớp với `Phuc-OMS`; các điểm ngoài khung (`16`, `17`) bật cờ `outside=1`.
- `d22_wb13.jpg` (`S3`) và `d22_wb20.jpg` (`S5`): mỗi ảnh 1 skeleton; đối chiếu `seat` với phần OMS của Long (`wb11`–`wb20`).

### 3. Ca đã giải quyết và tự kiểm bằng checker

- **Lỗi `R_CHILD_REVIEW_FLAG` ở `d22_wb08.jpg`:** Ở lần export đầu, box `person` (`seat=S3`, `age=child`) để `can_review=false` nên `oms_lab check` báo cảnh báo `R_CHILD_REVIEW_FLAG`. Đã cập nhật `can_review=true` trên CVAT, export lại `Phuc_oms.xml` và chạy lại checker.
- **Kết quả tự kiểm cuối (`oms_lab normalize` + `oms_lab check`):** `7` ảnh, `9` box, `5` skeleton, **`0` ERROR**, **`1` REVIEW** (`R_PENDING` tại `d22_wb08.jpg` do `can_review=true` đúng quy ước chờ reviewer chốt).
- Giữ nguyên task CVAT và không chia sẻ nhãn `d22_wb08.jpg` cho lượt gán độc lập của Hiếu.

## Bằng chứng

- **Task CVAT local:** `Phuc-OMS` (id `35`), `Phuc-Pose` (job `36`).
- **Tệp trong repo:** `exports/individual/before/Phuc_oms.xml`, `exports/individual/before/Phuc_pose.xml`.
- **Ảnh liên quan:** `d22_wb06.jpg`–`d22_wb10.jpg`, `d22_wb13.jpg`, `d22_wb20.jpg`.
- **Kiểm tra hợp lệ:** `python -m oms_lab normalize` và `python -m oms_lab check --config config/lab.yaml` (`0` ERROR, `1` `R_PENDING`).
