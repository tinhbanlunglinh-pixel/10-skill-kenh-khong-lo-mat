# Hướng dẫn phong cách giấy cắt

## 1. Nguyên lý nhìn
Cảm giác "giấy cắt" đến từ 4 thứ, thiếu một thứ là mất chất:
1. **Lớp xếp chồng:** 5–9 lớp, mỗi lớp là một tờ giấy cắt riêng.
2. **Bóng đổ thật:** mỗi lớp đổ bóng lên lớp sau. Lớp càng gần, bóng càng lệch và càng mờ (`sh0`..`sh4` trong code đã làm sẵn theo `depth`).
3. **Ánh sáng từ phía sau:** nền sáng ở giữa, tối dần ra mép (gradient radial + vignette), như đèn chiếu sau tờ giấy.
4. **Kết cấu giấy:** hạt giấy nhẹ (grain) và mép hơi lệch tay (chế độ `final` bật displacement).

## 2. Thang màu (xa -> gần)
Mỗi bảng màu có `ramp` 5 bậc từ xa đến gần: xa nhạt/ấm, gần đậm/lạnh. `ink` là màu đậm nhất cho bóng người, tre, cỏ.
| Bảng màu | Cảm xúc | Dùng cho |
|---|---|---|
| hoang_hon | ấm, hoài niệm | làng quê, chiều tà, kể chuyện |
| binh_minh | dịu, hy vọng | mở đầu, khởi đầu, tin vui |
| dem | yên tĩnh, huyền ảo | kết, ru ngủ, huyền thoại |
| rung | tươi, tự nhiên | thiên nhiên, giáo dục |
Quy tắc: mỗi cảnh chỉ dùng 1 bảng màu. Chuyển cảnh có thể đổi bảng màu (hoàng hôn -> đêm) để kể thời gian trôi.

## 3. Bố cục 9:16 (1080x1920)
- Vùng an toàn chữ: y từ 1400 đến 1650 (không bị che bởi nút nền tảng).
- Chủ thể chính (nhân vật, mặt trời) ở 1/3 trên hoặc giữa, lệch tâm một chút.
- Công thức 3 tầng: **trời** (mặt trời/trăng, mây, chim) / **trung cảnh** (đồi, nhân vật) / **tiền cảnh** (tre, cỏ).
- Lớp gần nhất che mép khung, tạo "nhìn qua khe".

## 4. Độ sâu và chuyển động
| Lớp | depth | Chuyển động gợi ý |
|---|---|---|
| mặt trời/trăng/sao | 0.03–0.1 | gần như đứng yên; sao nhấp nháy (`flicker`) |
| mây | 0.1 | trôi ngang chậm (`sway.amp` 15–25, period 8–12 giây) |
| đồi xa -> gần | 0.2 / 0.4 / 0.6 | chỉ parallax camera |
| nhân vật | 0.7 | đứng yên hoặc bập bênh rất nhẹ |
| diều, chim | 0.18–0.5 | đung đưa + xoay nhẹ (`rot` 3–5) |
| tre, cỏ | 0.85–1.0 | xoay quanh gốc (`rot` 0.8–1.5, period 3.5–5.5), đặt `pivot` ở gốc |
Camera: `pan` (px) và `zoom` mặc định (-40..40, 1.0..1.09). Zoom vào để tạo cảm xúc, zoom ra để mở cảnh. Một cảnh chỉ dùng một hướng.

## 5. Quy tắc vẽ SVG cho lớp giấy mới
- Hình phẳng, một màu từ bảng màu (`sc.c(i)` hoặc `sc.pal["ink"]`). Không gradient, không stroke mờ trong thân lớp.
- Mép sắc, góc bo ít. Hình hữu cơ dùng đường cong mềm, hình nhân tạo dùng cạnh thẳng.
- Muốn "khoét hoa văn" trên giấy tối: vẽ các hình nhỏ màu `glow` (xem áo `boy_flute`).
- Mọi `id` trong SVG (mask, gradient) phải duy nhất toàn cảnh.
- Tọa độ theo khung cảnh (`sc.W`, `sc.H`); phần tràn ra ngoài mép để camera di chuyển không lộ viền (đồi vẽ từ x=-40 đến W+80).

## 6. Chữ
Dải giấy kem bo góc, viền đứt nét, chữ Lora nghiêng đậm màu `ink`. Một dòng, tối đa khoảng 28 ký tự (cỡ 56–64). Hiện và ẩn 0.45 giây. Chữ ngắn, kể bằng hình là chính.

## 7. Checklist trước khi giao
- [ ] Có ít nhất 5 lớp, đủ 3 tầng trời/trung cảnh/tiền cảnh.
- [ ] Lớp gần tối hơn lớp xa; bóng đổ thấy rõ ở lớp gần.
- [ ] Không có mép trống, không lộ viền khi camera di chuyển (xem khung đầu và khung cuối).
- [ ] Chữ có dấu đúng, nằm trong vùng an toàn, không đè nhân vật.
- [ ] Chuyển cảnh mượt, nhịp 5–7 giây mỗi cảnh.
- [ ] Không có nhân vật/thương hiệu bản quyền, không có số liệu bịa.

## 8. Lỗi thường gặp
| Triệu chứng | Nguyên nhân | Cách sửa |
|---|---|---|
| Cảnh phẳng, không có chiều sâu | các lớp cùng màu hoặc `depth` gần nhau | giãn bậc `ramp`, giãn `depth` |
| Mép viền lộ khi camera di chuyển | lớp không tràn ra ngoài khung | vẽ rộng hơn khung 40–80px mỗi bên |
| Render rất chậm | bật displacement (`final`) với quá nhiều lớp | duyệt bằng `draft`, chỉ `final` ở bước cuối; gộp lớp cùng depth |
| Chữ mất dấu | thiếu font | kiểm tra `fc-list | grep -i lora`; cài hoặc đổi font hỗ trợ tiếng Việt |
| Video bị giật | nhiều chuyển động chồng nhau | giảm xuống 3 loại chuyển động, tăng `period` |
