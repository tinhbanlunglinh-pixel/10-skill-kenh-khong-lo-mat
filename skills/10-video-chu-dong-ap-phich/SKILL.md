---
name: video-chu-dong-ap-phich
description: Tạo video ngắn phong cách chữ động & áp phích (kinetic typography) bằng code - nền kem chấm bi, dải chéo đỏ-đen trượt vào, chữ Anton khổng lồ có khối 3D và bóng lặp, vạch tốc độ, vòng tròn mũi tên, đập chữ, đồng bộ từng câu lời bình. Dùng khi người dùng muốn video chữ động, áp phích, typography, hoặc nói "phong cách 10 chữ động".
---
# Video Chữ động & áp phích

## Quy trình
1. `scripts/kin.py` + `scripts/mg.py` cùng thư mục; viết `examples/kin_story.py` (mỗi cảnh một chuỗi JS bắt đầu bằng `kbg(màuDải)`); xem trước `examples/stills.py`, kiểm lỗi JS bằng `dbg.py`.
2. Render 2 tiến trình (`render_kin.py 0,2,4` và `1,3,5`), ghép 10.4 s/cảnh (cuối 12 s), `xfade fade 0.25`, nhạc + lời bình, phụ đề tiếng Việt có dấu.

## API (kin.py)
`kbg(band,t0)` nền + dải chéo · `kword(chữ,cx,cy,cỡ,t0,t1,{rot,col,depth})` đập chữ có khối 3D · `kspeed(t0,t1,n)` vạch tốc độ · `kcirc(x,y,t0)` vòng mũi tên · `kbar` thanh/gạch · `kwipe(t0)` quét đen chuyển ý.

## Tay nghề
- Chữ chính là hình: mỗi nhịp lời bình = một từ khổng lồ (1-2 dòng, <= 6 ký tự/dòng ở cỡ 330-520), nghiêng -5° đến -7°, đập vào có rung.
- Ý kể bằng hình chữ: ba số 0 lệch nhau = tay trắng, "ĐI" + vạch tốc độ = ra đi, gạch xếp thành tường = xây dựng, ký hiệu $ rơi = tiền, quét đen rồi "MỞ" vàng = mở cửa, số "1" vàng = đi trước.
- Mỗi cảnh đổi màu dải chéo (đỏ, xanh dương, xanh lá, tím) nhưng giữ nền kem chấm bi và dải đen.
- Font Anton (có dấu tiếng Việt). Không dùng nhãn mô tả dài, chỉ từ ngắn có sức nặng.
- Tên biến JS không trùng mg.LIB.

## Quy tắc kể chuyện bằng hình ảnh (bắt buộc)
- Kể bằng HÌNH; với phong cách này chữ khổng lồ chính là hình, nhưng vẫn không viết câu mô tả. Phụ đề lời bình ở dưới.

## Nâng cấp cảm xúc (bắt buộc)
Đọc `references/cam-xuc.md` trước khi viết cảnh: đặt cung Nén → Vỡ → Bung, nhân vật có biểu cảm đổi theo nhịp, giữ khung trước/sau khoảnh khắc quyết định, màu lạnh → ấm, nhạc dâng dần. Kể bằng hình ảnh, không bằng chữ mô tả trong cảnh.

## Hình họa đầy đủ (bắt buộc)
Áp phích không chỉ là chữ: mỗi cảnh có một minh họa lớn nét đen dày, màu phẳng (thư viện `il*` trong `scripts/kin.py`: `ilHero` mặt buồn/vui, `ilBike`, `ilHouse`, `ilField`, `ilCity`, `ilStack`, `ilCoin`, `ilDoor`, `ilFig`, `ilPodium`, `ilConfetti`, `ilSun`). Chữ chỉ là tiêu đề 1 từ; câu chuyện kể bằng hình.
