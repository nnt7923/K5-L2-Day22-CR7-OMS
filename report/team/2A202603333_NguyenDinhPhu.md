# Báo cáo cá nhân Day 22 OMS

> Bản nháp, chờ rà soát trước khi commit.

## Phần việc phụ trách

Vai trò Annotator A, ca chiều class-b, nhóm CR7.

- Task OMS `Phu-OMS`: ảnh trống `d22_wb01` đến `d22_wb05`, vẽ box từ đầu.
- Task Pose `Phu-Pose`: skeleton 17 điểm cho `d22_wb01`, `wb03`, `wb04`, `wb05`.
- File gửi Trường: `Phu_oms.xml`, `Phu_pose.xml` (bản before). Sau review sẽ có `Phu_oms_after.xml`, `Phu_pose_after.xml`.

## Đóng góp và kiểm chéo

Kết quả gán OMS (8 box) trên CVAT local, task id 35:

| Ảnh | Box | Ghi chú |
|---|---|---|
| wb01 | person S3, adult, not_fastened | Ảnh rất tối, làm sáng mới thấy người ngồi trái ảnh. Thân người nhìn rõ nhưng không có dây chéo. Dây ở S5 là dây trống treo. |
| wb02 | person S5, adult, not_fastened | Không có item. Vật góc dưới giữa là phần ghế xe bị nắng chiếu, không phải đồ rời. |
| wb03 | person S3 (cậu bé) và person S5 (phụ nữ) | Cậu bé đội mũ, yếm. Không có ghế trẻ nên khác quy tắc nhóm, xem ca cần Trường quyết dưới đây. |
| wb04 | child_seat S3, person S3 child | Trẻ ngồi ghế trẻ, can_review bật, belt unknown. |
| wb05 | child_seat S3, person S3 child | Em bé trong ghế sơ sinh, tay xách che một phần mặt nên person tick occluded, can_review bật. |

Kết quả gán Pose (4 skeleton, task id 36): wb03 có 2 skeleton (S3 và S5), wb04 và wb05 mỗi ảnh 1 skeleton. Mỗi skeleton đủ 17 điểm, `seat` trùng với box person cùng ảnh trong `Phu-OMS`.

Tự kiểm bằng checker của repo (`normalize` rồi `check` trên 2 file của mình): 5 ảnh, 8 box, 4 skeleton, 0 ERROR, 4 REVIEW. Ba mục là `R_PENDING` do `can_review` bật cho trẻ ở wb03, wb04, wb05, đúng ý đồ. Mục thứ tư là `R_SCOPE` ở wb03 (xem ca 2 bên dưới).

### Ca cần Trường quyết (báo kèm bản before)

1. **wb01 UNCERTAIN_SCOPE, không vẽ skeleton.** Có mốc đầu (tóc, vùng mặt) nhưng mặt gần như không nhìn rõ trong ảnh tối. Điểm nhìn rõ chỉ khoảng 4 (hai vai, khuỷu, cổ tay). Dưới ngưỡng 6/17 visible nên theo guideline không vẽ skeleton và không xóa box OMS.
2. **wb03 cậu bé: age=child hay adult.** Mình đặt `child` kèm `can_review` bật vì dáng và khuôn mặt rõ ràng là trẻ nhỏ, dù không ngồi ghế trẻ. Nếu theo đúng chữ "trẻ trên ghế trẻ" thì phải đổi thành adult. Cần Trường chốt bằng ảnh.
3. **wb03 bàn tay lớn ở giữa (x 440-610, y 430-620).** Chưa rõ của cậu bé hay của phụ nữ. Mình không tính tay này vào box phụ nữ và đặt cổ tay phụ nữ là occluded.
4. **belt not_fastened cho người lớn** dựa trên việc thấy thân người mà không có dây chéo. wb01 rất tối nên độ chắc chắn thấp hơn các ảnh còn lại.
5. **Pose wb05 (em bé)**: nằm ngả trong ghế, mặt và đầu bị tay xách che nên các điểm đầu để occluded. Tọa độ các điểm thân và chân là ước lượng, độ chắc chắn thấp.
6. **wb03 skeleton cậu bé (S3): `R_SCOPE`.** Checker báo có mốc đầu nhưng chưa đủ 6 điểm visible. Sau khi rà lại trên CVAT mình giữ nguyên nhãn, vì mắt bị mũ che, hông và cổ tay chỉ suy ra được nên để occluded. Theo guideline đây là `UNCERTAIN_SCOPE`, giữ skeleton và box OMS, Trường quyết giữ hay bỏ.
7. Tọa độ pose được ước lượng bằng mắt trên ảnh phủ lưới, sai số có thể vượt ±5 px của điểm visible.

## Bằng chứng

- Task CVAT local: `Phu-OMS` (id 35), `Phu-Pose` (id 36).
- Ảnh liên quan: `d22_wb01.jpg` đến `d22_wb05.jpg`.
- File export: `Phu_oms.xml`, `Phu_pose.xml` (CVAT for images 1.1, không kèm ảnh).
- Kết quả checker: 0 ERROR, 4 REVIEW (3 `R_PENDING` do can_review của trẻ, 1 `R_SCOPE` ở wb03).
- File XML nháp trong repo: `exports/individual/before/Phu_oms.xml`, `Phu_pose.xml` (đã bỏ `<meta>`).
