# Báo cáo cá nhân Day 22 OMS

- Họ tên: Ngô Ngọc Trường
- MSSV: 2A202603329
- Vai trò: Trưởng nhóm, reviewer (người E)

## Phần việc phụ trách

- Cài môi trường, chạy `preflight` và `pytest`, cài gói ca chiều `class-b` bằng `install-pack`, chạy checker trên prelabel `work_noisy.xml`.
- Lập phân công cho 5 người theo CVAT local (`Phan-cong-Day22-OMS.html`), điền `TEAM.md`.
- Gộp XML của từng thành viên thành `exports/before/` và `exports/after/` bằng `src/merge_cvat.py`.
- Đối chiếu hai lượt gán độc lập, ghi `qc/review_log.csv`, điền phiếu QC 4 `qc/qc_form.csv`, viết các mục Before/after, QC và lệnh chạy lại trong báo cáo nhóm, đề xuất quyết định bàn giao.

## Đóng góp và kiểm chéo

- Kiểm từng file export của Phú, Phúc, Long, Hiếu bằng `normalize` và `check` (0 ERROR), đối chiếu box giữa lượt đầu và lượt của Hiếu theo IoU và thuộc tính, vẽ box lên ảnh để xem bằng mắt.
- Phát hiện wb03 S3 bị gán `child` dù ngồi ghế thường, trong khi cùng nhân vật ở wb19 là `adult`; yêu cầu Phú đổi thành `adult` cho đúng guideline.
- Yêu cầu Long kiểm lại `child_seat` S5 ở wb18 trong vùng tối; Long tăng sáng và xác nhận là ghế trẻ trống.
- Chốt quy ước chung cho `belt` của trẻ trên ghế trẻ (`unknown`) và cờ `occluded`.

Một ca tôi đã giải quyết: pose wb08 S5. Người lớn cúi đầu nên mắt và tai không thấy trực tiếp. Phúc đánh điểm 2, 3, 4 là visible, Hiếu đánh occluded. Tôi xem ảnh, chọn occluded vì vị trí các điểm này chỉ suy ra được, và sửa trên bản after; giữ tọa độ của Phúc vì hai bản lệch nhau dưới 20 px.

## Bằng chứng

- `qc/review_log.csv`: các dòng wb03, wb08, wb13, wb15, wb17, wb18, wb20.
- `qc/qc_form.csv`: 8 mục QC 4.
- `reports/before`, `reports/after`, `reports/compare/compare.json`.
- `report/team/group_report.md`: mục Before/after và ca khó, QC và quyết định bàn giao.
