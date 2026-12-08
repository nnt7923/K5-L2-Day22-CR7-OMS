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

Nguồn số liệu: `reports/before`, `reports/after`, `reports/compare/compare.json` và [qc/review_log.csv](../../qc/review_log.csv) (31 dòng, mã annotation theo `work/after/boxes.jsonl`).

| | Before | After |
|---|---:|---:|
| Ảnh OMS / pose | 20 / 8 | 20 / 8 |
| Box | 41 | 41 |
| Skeleton | 9 | 8 |
| ERROR | 0 | 0 |
| REVIEW | 10 | 9 |

REVIEW còn lại ở bản after: 8 dòng `R_PENDING` là 8 trẻ đã bật `can_review` (đúng quy định) và 1 dòng `R_SCOPE` ở pose wb03 S3.

**Prelabel `work_noisy.xml` (wb11–wb20).** Checker chỉ báo 3 ERROR và 1 REVIEW: wb11 `seat=S1`, wb12 và wb19 thiếu `belt`, wb14 hai person cùng S3. Long đối chiếu ảnh và tìm thêm các lỗi checker không bắt được: 3 box `person` thực chất là đồ vật (thùng carton wb12, túi wb16, túi wb19), 1 người bị bỏ sót (wb11 S5) và 5 trẻ bị bỏ sót hoặc gán sai tuổi (wb13, wb15, wb17, wb18, wb20). Tất cả đã sửa trước bản before.

**Đối chiếu hai lượt gán độc lập.** Hiếu gán lại từ ảnh trống trên OMS wb08, wb11, wb13, wb15, wb17 và pose wb08, wb20. Pose wb13 Hiếu không vẽ vì người trong ảnh không đủ scope (xem mục Pose chưa đủ scope).

- OMS khớp hoàn toàn về số box, lớp và seat trên 5 ảnh. IoU từng cặp 0,77–0,99.
- Box trẻ lệch nhiều nhất: wb08 (IoU 0,83), wb13 (0,77), wb15 (0,78). wb08 và wb13 đã chỉnh sau review. wb15 reviewer giữ box của Long; hai bản lệch ở mép phải (x 841 so với 790), ghi nhận là rủi ro IoU với gold.
- `belt` của trẻ wb15, wb17: Long `unknown`, Hiếu `not_fastened`. Nhóm giữ `unknown` vì trẻ ngồi ghế trẻ có đai riêng, không thấy dây xe chưa đủ chứng minh trẻ không cài.
- Cờ `occluded`: nhóm chốt bật khi một phần thân bị che hoặc bị khung ảnh cắt; `child_seat` có trẻ ngồi là occluded.
- Pose wb08 S5: người lớn cúi đầu, reviewer đổi điểm mắt và tai 2, 3, 4 sang `occluded` trên bản after. Pose wb08 S3 và wb20 S5: chỉ khác visible/occluded, vị trí gần trùng, giữ bản của Phúc.

**Kiểm chéo ngoài danh sách độc lập.** wb03 S3 được gán `child` dù ngồi ghế thường; cùng nhân vật ở wb19 gán `adult`. Theo guideline chỉ gán child cho người nhỏ trên ghế trẻ, nên Phú đổi wb03 thành `adult`, tắt `can_review`. wb18 `child_seat` S5 nằm trong vùng rất tối; Long tăng sáng ảnh gốc và xác nhận đó là ghế trẻ trống, giữ box.

**Pose chưa đủ scope.** wb03 S3 (`736df97a23bc2eb4-p1`): có mốc đầu nhưng chỉ 5/17 điểm visible vì người ngồi trong vùng tối, thân dưới khó thấy. Ghi `UNCERTAIN_SCOPE`, giữ skeleton và box OMS. wb13 S3: trẻ nằm ngược trong ghế, đầu bị chăn che hoàn toàn, chỉ thấy chân và tất. Không có mốc đầu ID 1–5 nên người này không đủ scope. Bản before của Phúc có skeleton với các điểm đầu đánh visible; Hiếu và reviewer xem ảnh tăng sáng, kết luận không thấy đầu, nên xóa skeleton này khỏi bản after và giữ box person OMS. Các skeleton còn lại đều đủ scope (từ 9/17 điểm visible trở lên).

## QC và quyết định bàn giao

- Phiếu QC 4: [qc/qc_form.csv](../../qc/qc_form.csv), 8/8 mục `yes` kèm bằng chứng.
- Review log: [qc/review_log.csv](../../qc/review_log.csv), 18 `fixed`, 13 `ignored` có lý do, 1 `confirmed` (wb03 R_SCOPE), không còn mục `open`.

**Đề xuất: Release.** Bản OMS và pose cuối qua schema, `check` báo 0 ERROR, `verify-submission` đạt. Không còn trẻ bị bỏ sót; 8 trẻ đều có `can_review`. Mọi bất đồng giữa hai lượt gán độc lập đã được quyết trên ảnh và ghi lý do. Hai người không đủ scope pose (wb03 S3, wb13 S3) có nguyên nhân và bằng chứng. Rủi ro còn lại cho C2: box trẻ wb15 và các box trẻ nhỏ có thể dưới ngưỡng IoU 0,85 so với gold; nếu tỷ lệ lỗi box của Coach vượt 5% thì quyết định chuyển sang Hold theo rubric.

## Phân công và lệnh chạy lại

Phân công chi tiết ở [TEAM.md](../../TEAM.md). Mỗi thành viên gán trên CVAT local, export CVAT for images 1.1 vào `exports/individual/before/` và `exports/individual/after/`. Trưởng nhóm gộp bằng `src/merge_cvat.py`.

```text
python -m oms_lab install-pack --pack "../class-b-student"
python -m oms_lab normalize --input data/prelabels/work_noisy.xml --manifest work/images.jsonl --out work/noisy
python -m oms_lab check --input work/noisy --out reports/noisy --config config/lab.yaml

python src/merge_cvat.py --out exports/before/oms.xml --expect 20 exports/individual/before/Phu_oms.xml exports/individual/before/Phuc_oms.xml exports/individual/before/Long_oms.xml
python src/merge_cvat.py --out exports/before/pose.xml --expect 8 exports/individual/before/Phu_pose.xml exports/individual/before/Phuc_pose.xml
python src/merge_cvat.py --out exports/after/oms.xml --expect 20 exports/individual/after/Phu_oms_after.xml exports/individual/after/Phuc_oms_after.xml exports/individual/after/Long_oms_after.xml
python src/merge_cvat.py --out exports/after/pose.xml --expect 8 exports/individual/after/Phu_pose_after.xml exports/individual/after/Phuc_pose_after.xml

python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare

python -m oms_lab strip-metadata
python -m oms_lab verify-submission
```

Sau khi gộp `exports/after/pose.xml`, reviewer sửa trạng thái điểm 2, 3, 4 của skeleton wb08 S5 sang `occluded` và xóa skeleton wb13 S3 không đủ scope (cả hai ghi trong review log).
