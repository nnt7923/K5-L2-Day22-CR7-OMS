# Báo cáo cá nhân Day 22 OMS

## Phần việc phụ trách

Đỗ Trung Hiếu (2A202603340). Vai trò Annotator D, gán độc lập lần 2. Nhóm CR7, ca chiều class-b.

- Task OMS `Hieu-OMS-lan2`: vẽ box từ đầu trên 5 ảnh trống `d22_wb08`, `wb11`, `wb13`, `wb15`, `wb17`. Không upload `work_noisy.xml`.
- Task Pose `Hieu-Pose-lan2`: skeleton 17 điểm cho `d22_wb08`, `wb13`, `wb20`.
- File gửi riêng cho Trường: `Hieu_oms_lan2.xml`, `Hieu_pose_lan2.xml` (CVAT for images 1.1). Lượt gán độc lập không có bản after.
- Việc thêm được giao: ghi chú calibration 4 ảnh `d22_c01`–`c04`, nháp `TEAM.md` và mục "Seat map và bộ dữ liệu" trong `group_report.md`.

Mục đích: Trường đối chiếu bản này với bản của Phúc (wb08) và Long (wb11, wb13, wb15, wb17), cùng pose của Phúc (wb08, wb13, wb20). Mình không xem XML, ảnh chụp hay mô tả nhãn của Phúc/Long, và không mở `work_noisy.xml` trước khi gửi bản của mình cho Trường.

## Đóng góp và kiểm chéo

### Kết quả gán OMS (14 box, CVAT local, task id 27)

| Ảnh | Box | seat | age | belt | can_review | occluded | Ghi chú |
|---|---|---|---|---|---|---|---|
| wb08 | child_seat | S3 | | | | | Ghế nâng lưng cao |
| wb08 | person | S3 | child | not_fastened | true | | Trẻ trên ghế trẻ. Ngực thấy rõ, không có dây chéo. Dây xe treo ở cột, chốt nằm cạnh tay trẻ. |
| wb08 | person | S5 | adult | not_fastened | false | | Thân người thấy rõ, không có dây chéo |
| wb11 | person | S3 | adult | not_fastened | false | | Hông trên ghế trái ảnh |
| wb11 | person | S5 | adult | not_fastened | false | | Hông trên ghế phải ảnh. Vật tối trên đùi là vải, không phải dây. |
| wb13 | child_seat | S3 | | | | | Ghế sơ sinh quay ngược |
| wb13 | person | S3 | child | unknown | true | yes | Trẻ sơ sinh, chỉ thấy chân và tất. Ảnh rất tối, phải tăng sáng mới thấy. |
| wb13 | item | S5 | | | | | Thùng carton trên ghế phải |
| wb15 | person | S3 | adult | unknown | false | | Người lớn cúi về trước, đầu ra ngoài khung trái |
| wb15 | child_seat | S5 | | | | | |
| wb15 | person | S5 | child | not_fastened | true | | Trẻ trên ghế trẻ |
| wb17 | child_seat | S3 | | | | | |
| wb17 | person | S3 | child | not_fastened | true | | Trẻ trên ghế trẻ |
| wb17 | child_seat | S5 | | | | | Ghế trẻ trống, vẫn gán theo guideline |

### Kết quả gán Pose (3 skeleton, task id 28)

| Ảnh | Skeleton | Điểm visible | Ghi chú |
|---|---|---|---|
| wb08 | person S5 (người lớn) | 9/17 | Đầu cúi, tóc che mắt và tai nên 2–5 để occluded. Cổ chân 16, 17 ra ngoài khung dưới nên để outside. |
| wb08 | person S3 (trẻ) | 12/17 | Mặt nghiêng sang trái ảnh. Tai trái ảnh (5) không suy được nên để outside. |
| wb13 | không có | 0 | Trẻ sơ sinh chỉ thấy chân, không có mốc đầu (ID 1–5) nên chưa đủ scope. Không vẽ skeleton, vẫn giữ box OMS. |
| wb20 | person S5 (trẻ) | 14/17 | Ghế sơ sinh S3 trống. Seat S5 mình tự xác định từ ảnh, không hỏi Long. |

Mỗi skeleton có đủ 17 điểm. ID chẵn là bên phải ảnh, ID lẻ là bên trái ảnh. Seat của skeleton trùng box person cùng ảnh: wb08 khớp với task OMS của mình, còn wb20 không có trong task OMS của mình.

### Tự kiểm

Chạy `normalize` rồi `check` của repo trên hai file của mình: 6 ảnh, 14 box, 3 skeleton, **0 ERROR**, 4 REVIEW. Cả 4 REVIEW đều là `R_PENDING`, sinh ra do `can_review` được bật cho trẻ ở wb08, wb13, wb15 và wb17, đúng như ý định.

### Ca đã giải quyết

**wb15, belt của người lớn S3.** Lượt đầu mình đặt `not_fastened`. Khi rà lại trên ảnh, người này đang cúi về trước nên chỉ thấy lưng và vai, vùng vai–hông phía trước bị che. Guideline quy định thiếu bằng chứng thì chọn `unknown`, nên mình đổi sang `unknown` trước khi export.

### Ca cần Trường quyết khi đối chiếu

1. **wb13, trẻ sơ sinh S3.** Đây là ca dễ bị bỏ sót vì ảnh tối và prelabel không có person. Mình gán `person` child, `can_review` bật, occluded. Nếu bản của Long không có box này thì cần ghi vào review log.
2. **wb13, pose chưa đủ scope.** Không có mốc đầu và dưới 6 điểm visible nên mình không vẽ skeleton. Cần đối chiếu với bản pose của Phúc.
3. **Belt `not_fastened` cho trẻ trên ghế trẻ (wb08, wb15, wb17).** Mình dựa vào việc không thấy dây xe chéo vai–hông, và không tính đai riêng của ghế trẻ. Nếu nhóm thống nhất cách khác thì cần chốt lại.
4. Tọa độ pose được ước lượng bằng mắt trên ảnh phủ lưới, nên sai số có thể vượt ±5 px với điểm visible.

### Việc thêm

- Ghi chú calibration `d22_c01`–`c04`: đã làm. Ghi cho từng ảnh lớp, seat, age, belt và ghế trống:
  - c01: ghế sơ sinh và em bé S3
  - c02: phụ nữ S3, ảnh tối
  - c03: ghế sơ sinh trống S3
  - c04: ghế trẻ và trẻ S5, ảnh gần như đen

  Từ đó rút ra 8 quy ước dùng chung: tăng sáng ảnh tối, seat theo hông, ghế trống vẫn gán, child kèm can_review, ba mức belt, không gán bộ phận xe, box phần nhìn thấy, scope pose. Ghi chú để ngoài fork theo STUDENT_LAB ("tệp calibration làm thêm giữ trên máy").
- Nháp `TEAM.md`: bảng đã có đủ 5 thành viên, MSSV và vai trò. Đã báo Trường URL fork trong `TEAM.md` (`K5-L2-DAY22-CR7-OMS`) khác remote hiện tại (`K5-L23-Day22-CR7-OMS`).
- Mục "Seat map và bộ dữ liệu" trong `group_report.md`: đã viết nháp, gồm ca và gói đề, bảng seat map `zoe_rear_v1`, quy ước seat và nguồn, giấy phép SVIRO. Chờ Trường rà.

### Sử dụng AI

Mình dùng Claude (Claude Code, có điều khiển trình duyệt) để đọc tài liệu đề, đề xuất và nhập box, thuộc tính và điểm pose vào CVAT qua API, phủ lưới ảnh để soát, và chạy checker. Sau đó mình tự rà lại từng nhãn trên CVAT và chỉnh tay một số điểm pose (mũi, mắt, tai, gối của wb08 và wb20) cùng box person S5 ở wb11. Mình chịu trách nhiệm về toàn bộ nhãn và giải thích được từng nhãn theo guideline.

## Bằng chứng

- Task CVAT local: `Hieu-OMS-lan2` (task id 27, job 27), `Hieu-Pose-lan2` (task id 28, job 28).
- Ảnh liên quan: `d22_wb08.jpg`, `d22_wb11.jpg`, `d22_wb13.jpg`, `d22_wb15.jpg`, `d22_wb17.jpg`, `d22_wb20.jpg`.
- File export gửi Trường: `Hieu_oms_lan2.xml`, `Hieu_pose_lan2.xml` (CVAT for images 1.1, không kèm ảnh).
- Ghi chú kèm file gửi Trường: bảng nhãn và lý do wb13 không có pose.
- Kết quả checker: 0 ERROR, 4 REVIEW `R_PENDING`. Mã annotation: `845c2db7baf30990-b3` (wb08), `b3c031e8f6ed0651-b3` (wb13), `1d68e48fb28ae4c4-b1` (wb15), `6ff1d6acf6ed5832-b2` (wb17).
- Lệnh chạy lại:

```text
python -m oms_lab normalize --input <thư_mục_chứa_2_xml> --manifest work/images.jsonl --out work/hieu
python -m oms_lab check --input work/hieu --out reports/hieu --config config/lab.yaml
```
