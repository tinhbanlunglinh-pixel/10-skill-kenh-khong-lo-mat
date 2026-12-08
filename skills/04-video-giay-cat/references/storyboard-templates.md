# Mẫu storyboard giấy cắt

Mỗi cảnh một khối. Điền xong là chuyển được thành code theo `examples/muc_dong.py`.

```
CẢNH {n} | {độ dài} giây | bảng màu: {hoang_hon|binh_minh|dem|rung}
Camera: pan {a}->{b}, zoom {z0}->{z1}
Lớp (xa -> gần):
  1. {tên} | depth {0-1} | {chuyển động hoặc "tĩnh"}
  2. ...
Chữ: "{câu ngắn}" ({t0}s - {t1}s)
Chuyển sang cảnh sau: mờ dần 0.6 giây
```

## Mẫu A - Kể chuyện 3 cảnh (18 giây)
1. **Mở (bình minh):** trời + mặt trời, 2 lớp đồi, nhân vật nhỏ ở xa, cỏ tiền cảnh. Chữ nêu bối cảnh.
2. **Giữa (hoàng hôn):** nhân vật lớn hơn, một đạo cụ chuyển động (diều/chim), tre hai bên. Chữ nêu biến cố hoặc cảm xúc.
3. **Kết (đêm):** trăng, sao, đèn lồng nhấp nháy. Chữ chốt thông điệp.

## Mẫu B - Quote 1 cảnh (6–8 giây)
Một cảnh, chủ thể đơn giản (mặt trời, một cây, một con thuyền), chữ lớn cỡ 64 ở giữa-dưới, camera zoom vào chậm.

## Mẫu C - Giải thích 3 ý (3 cảnh)
Mỗi cảnh một ý, mỗi ý một vật tượng trưng bằng giấy cắt (hạt giống, cây non, tán cây). Chữ là tên ý. Giữ cùng một bảng màu để cảm giác liền mạch.

## Mẫu D - Mở đầu thương hiệu (4–6 giây)
Cảnh đơn, các lớp mở ra lần lượt (depth khác nhau), chữ là tên kênh bằng dải giấy kem. Chỉ dùng chữ do người dùng cung cấp, không tự tạo logo giống thương hiệu nào.

## Nhịp gợi ý
- 1 cảnh: 5–7 giây. Dưới 4 giây thì chuyển động không kịp thấy.
- Tổng: 15–45 giây. Dài hơn thì tách nhiều video.
- Nếu cần giọng đọc/nhạc: tạo riêng rồi truyền `audio="file.mp3"` vào `render_video`; đo độ dài âm thanh để chia thời lượng cảnh cho khớp.
