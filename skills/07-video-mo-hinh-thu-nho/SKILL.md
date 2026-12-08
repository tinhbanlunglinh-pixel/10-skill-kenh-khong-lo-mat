---
name: video-mo-hinh-thu-nho
description: Tạo video ngắn phong cách 3D & mô hình thu nhỏ (diorama tilt-shift) bằng code - khối nhìn nghiêng, nhà mọc lên từng tầng, người tí hon, xe máy, đèn lồng, mờ nét trên/dưới, kéo nét khi chuyển cảnh, đồng bộ từng câu lời bình. Dùng khi người dùng muốn video mô hình thu nhỏ, tilt-shift, 3D isometric, hoặc nói "phong cách 07 3D mô hình".
---
# Video 3D & mô hình thu nhỏ (tilt-shift)

## Quy trình
1. Copy `scripts/dio.py` + `scripts/mg.py` cạnh nhau; viết `examples/dio_story.py` (mỗi cảnh là một chuỗi JS gọi `dio({...})` rồi dựng khối).
2. Xem trước từng khung bằng `examples/stills.py` (vd `python3 stills.py 0:2.5,3:8`), sửa chữ đè, rồi render bằng `render_dio.py` chia 2 tiến trình (`0,2,4` và `1,3,5`).
3. Ghép: cắt mỗi clip 10.4 s (cuối 12 s), `fade` 0.25 s, nối, gắn nhạc/lời bình, 64 s. Phụ đề tiếng Việt có dấu.

## API (trong dio.py)
`dio({sky,cam:[[t,zoom,x,y]],tc})` · `slab(w,d,màu)` bệ đất · `tile` mảng phẳng · `Box` khối (t0,dur = mọc lên) · `Bld(x,y,w,d,h,tường,mái,hMái,t0,dur,{win})` nhà · `Fig` người · `walk` · `Bike`/`ride` · `Tree` · `Sign` biển chữ · `Coin` · `lantern` · `glow`.

## Quy tắc tay nghề
- Ba mặt sáng-trung-tối (mặt trên sáng nhất, mặt phải tối nhất), bóng đổ mềm cùng một hướng.
- Tilt-shift: dải giữa nét, trên/dưới mờ; tăng bão hòa, thêm bokeh mềm phía xa, vignette ấm.
- Chuyển cảnh = kéo nét (mờ dần rồi rõ), vừa phải, không rối.
- Mỗi cảnh một bố cục khác: đồng quê, đường làng, phố, chợ, cổng, đại lộ.
- Giữ chữ biển ở dải nét; tránh đặt gần mép khung (bị cắt khi zoom).
- Tên biến JS không được trùng `mg.LIB` (ví dụ `chip`).

## Góc nhìn & chất liệu (bản nâng cấp)
- Góc nhìn: chiếu xiên nhẹ (SKW .3, DEP .66), mặt tiền nhìn thẳng + thấy mái và một mặt hông; nền đất tràn khung (không để đảo nổi), camera đặt thấp để dải nét nằm ở giữa.
- Chất liệu: tường gạch (pattern), mái ngói (pattern + sống mái), cửa sổ kính vàng có khung trắng, viền sáng cạnh trên, tối dần chân tường (AO), cỏ có nét, hạt nhiễu mịn toàn cảnh.

## Toàn màn hình & nhân vật (bản nâng cấp 2)
- Cảnh phủ kín khung 1080x1920, không có thẻ/viền trắng; camera zoom x1.38, nền đất kéo dài mọi hướng.
- Nhân vật chính và xe luôn vẽ trên cùng (key 900), to hơn 1.45 lần, có vòng sáng dưới chân: không để nhà/biển che mất nhân vật.
- Đặt biển chữ cách mép khung >= 1.5 ô để không bị cắt.

## Quy tắc kể chuyện bằng hình ảnh (bắt buộc)
- Kể bằng HÌNH, không dùng thẻ chữ/nhãn để mô tả ý. Ví dụ "không nhờ được ai" phải THẤY là cảnh không ai giúp (biểu tượng cấm trên đám người, đám đông đứng im), không viết chữ "KHÔNG AI".
- Dùng vật thể, nhân vật, biểu tượng, hành động và bong bóng ý nghĩ bằng hình. Chữ chỉ còn là phụ đề lời bình ở dưới; bỏ nhãn chương/biển chữ.
- Nếu cần chữ thì đó là chữ có thật trong thế giới (bảng hiệu cửa hàng), không phải lời giải thích.

## Nâng cấp cảm xúc (bắt buộc)
Đọc `references/cam-xuc.md` trước khi viết cảnh: đặt cung Nén → Vỡ → Bung, nhân vật có biểu cảm đổi theo nhịp, giữ khung trước/sau khoảnh khắc quyết định, màu lạnh → ấm, nhạc dâng dần. Kể bằng hình ảnh, không bằng chữ mô tả trong cảnh.
