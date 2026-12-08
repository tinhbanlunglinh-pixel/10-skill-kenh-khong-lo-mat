# Nghề motion graphics (đồ họa chuyển động) — kiến thức chuyên gia

## 1. Nguyên tắc cốt lõi
1. **Mỗi chuyển động phải mang nghĩa**: tăng = đi lên/thành tựu, rơi/phẳng = thất bại, tỏa mạng lưới = mở rộng, khóa = bị chặn. Không có chuyển động "cho vui".
2. **Một điểm nhìn mỗi nhịp**: tại mỗi câu lời bình, CHỈ MỘT thứ mới xuất hiện hoặc chuyển động chính. Khán giả đọc được 1 ý/1–1,5 s.
3. **Dữ liệu là nhân vật**: con số, thanh, đường là "diễn viên". Con số luôn đếm lên (count-up) và dừng bằng ease-out; thanh nạp bằng ease-out; đường vẽ bằng ease-in-out.
4. **Phân cấp**: nền (tối, tĩnh, trôi rất chậm) < panel kính < thẻ trắng < số/nhãn rực màu. Màu nhấn dùng tiết kiệm: coral=rủi ro/giá phải trả, mint=tiến bộ, vàng=mục tiêu/cánh cửa.

## 2. 12 nguyên lý hoạt hình áp vào đồ họa phẳng
- **Easing**: không bao giờ tuyến tính. `out` (cubic) cho xuất hiện, `inout` cho di chuyển, `back` (vọt nhẹ) cho nhãn/chip, `elastic` cho khoảnh khắc "đã tới" (ngôi sao, cánh cửa).
- **Squash/stretch**: pop bắt đầu s=0 → 1 với `back`; rơi dùng `elastic`.
- **Anticipation/follow-through**: cánh cửa lắc (±12 px) trước khi "không mở"; mảnh vỡ xoay khi bay.
- **Stagger**: các phần tử cùng nhóm lệch 0,15–0,3 s (thẻ KPI, cột, đồng xu).
- **Secondary motion**: nền trôi chậm (`W()` 6–9 s), vòng sóng (`ring`) lặp 1,6–2 s để cảnh "thở".
- **Overlap**: đừng dừng mọi thứ cùng lúc; vật này dừng khi vật kế đang chạy.

## 3. Nhịp (timing) theo lời bình
- Phần tử xuất hiện **0–0,1 s sau** khi từ khóa được nói (không bao giờ trước, không trễ >0,3 s).
- Pop 0,5–0,7 s; di chuyển 0,7–1,4 s; đếm số 1,3–2 s; đường vẽ 1,5–3 s.
- Giữ khung hình tĩnh ≥0,6 s trước khi cảnh kết thúc để người xem đọc.

## 4. Bố cục dọc 9:16 (1080×1920)
- Vùng an toàn chữ: x 90–990; trên 150, dưới 1700.
- Chia 4 vùng: **panel biểu đồ** (330–980), **hàng thẻ KPI** (1015–1265), **sân khấu hình khối** (1300–1700), **phụ đề** (y 1790).
- Số liệu ≥ 50 px, nhãn ≥ 21 px đậm có letter-spacing; phụ đề ≥ 44 px.
- Tối đa 3 thẻ KPI/cảnh, tối đa 3 nhãn chip/cảnh.

## 5. Màu và hình
- Nền navy `#111a45 → #1b2a6b`; nhấn coral `#ff6b5b/#f0416c`, mint `#4fe8c0`, vàng `#ffd23f`, trắng thẻ.
- Hình khối phẳng: vòng tròn lớn gradient, tam giác, vòng viền dày, bar bo góc. Bóng đổ mềm (`#sd`), phát sáng (`#gw`) chỉ cho thứ quan trọng (đường, cửa).
- Tránh gradient cầu kỳ trên chữ, tránh >4 màu cùng cảnh.

## 5b. Kể chuyện bằng dữ liệu (ẩn dụ dùng trong phim mẫu)
| Ý trong lời | Hình |
|---|---|
| Xuất phát hai bàn tay trắng | Thẻ KPI = 0, thanh rỗng |
| Làm nhiều nghề | Đường biểu đồ qua từng điểm có nhãn |
| Mốc thời gian | Thẻ số lớn đếm 0→3 |
| Thế giới rộng | Mạng chấm tỏa ra, camera thu nhỏ |
| Người khác thành công | Thẻ +128%, 2,4M, 98% đếm lên |
| Học dần | Cột bậc thang mọc + thanh tiến độ |
| Cánh cửa | Khối vàng, mở = scaleX giảm; khóa = ổ khóa pop |
| Thất vọng | Đường rơi phẳng, hình khối trôi đi, quả cầu vỡ mảnh |
| Hy vọng cuối | Hai bàn tay phát sáng + đường nhỏ đi lên |

## 6. Chuyển cảnh
Chìm đen/xanh đậm 0,35 s hoặc hòa tan; trong cảnh dùng chính phần tử đồ họa để dẫn mắt (đường kéo sang, thẻ trượt). Không wipe/xoay phô trương.

## 7. Checklist
- [ ] Mỗi câu lời = đúng 1 phần tử chính xuất hiện đúng giây.
- [ ] Không chữ nào bị chip/thẻ khác đè; chip không tràn mép.
- [ ] Số liệu đếm đúng (không hiện số sai ở khung đầu).
- [ ] Màu nhấn đúng nghĩa; nền không giật.
- [ ] Contact sheet ở ≥6 mốc thời gian đã xem.
