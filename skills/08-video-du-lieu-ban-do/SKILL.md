---
name: video-du-lieu-ban-do
description: Tạo video ngắn phong cách dữ liệu & bản đồ (data storytelling) bằng code - giấy kem nét mực, bản đồ Việt Nam vẽ dần, tuyến đường, cột nhà cao tầng mọc lên, đường biểu đồ, rào cản, đường đua, đồng bộ từng câu lời bình. Dùng khi người dùng muốn video infographic dữ liệu, bản đồ, biểu đồ kể chuyện, hoặc nói "phong cách 08 dữ liệu bản đồ".
---
# Video Dữ liệu & bản đồ

## Quy trình
1. `scripts/dat.py` + `scripts/mg.py` cùng thư mục. Viết `examples/dat_story.py` (mỗi cảnh một chuỗi JS) rồi xem trước bằng `examples/stills.py` (vd `python3 stills.py 0:7,3:8`), kiểm lỗi JS bằng vòng `pageerror`.
2. Render 2 tiến trình song song (`render_dat.py 0,2,4` và `1,3,5`), ghép: cắt 10.4 s (cảnh cuối 12 s), `xfade fade 0.25`, gắn nhạc + lời bình, phụ đề tiếng Việt có dấu.

## API (dat.py)
`paper()` nền giấy · `cam([[t,zoom,cx,cy]])` camera · `vnMap(WG,t0)` bản đồ VN · `MP(x,y)` tọa độ bản đồ · `pulse` điểm nhấp nháy · `person` · `bikeG` · `along(path,g,t0,d)` chạy dọc đường · `stripes` dải nhiệt · `meter` + icon (`coinIc,handIc,arrowIc,banIc`).
Từ mg.py: `draw` vẽ nét, `count` đếm số, `cap` phụ đề, `A/F/G`.

## Tay nghề
- Kể bằng hình dữ liệu: đồng hồ rỗng = tay trắng, đường đi vẽ dần = ra đi, cột nhà mọc = xây thành phố, đường cong + chồng xu = kiếm tiền, rào cản vỡ = mở cửa, đường đua = đi trước.
- Chỉ dùng con số (đếm 0 → 1.000.000); không viết nhãn mô tả.
- Màu mực nâu + đỏ gạch + cam + xanh dịu, nền giấy kem có lưới mờ; font Lora cho số.
- Tên biến JS không trùng mg.LIB (ví dụ `bg`, `chip`, `ring`).

## Quy tắc kể chuyện bằng hình ảnh (bắt buộc)
- Kể bằng HÌNH, không dùng thẻ chữ/nhãn mô tả ý. Chữ chỉ là phụ đề lời bình ở dưới.

## Bản đồ thật (bắt buộc)
- Dùng dữ liệu địa lý thật (Natural Earth qua npm `world-atlas` countries-10m + `d3-geo` Mercator): `scripts/vn_geo.json` chứa đường bờ biển Việt Nam, nước láng giềng, lưới kinh vĩ tuyến và tọa độ thật Hà Nội, Thanh Hóa, Vinh, Huế, Đà Nẵng, Nha Trang, TP.HCM; tuyến đường đi theo dọc bờ biển (`ROUTE`).
- Không vẽ bản đồ tự chế. Tạo lại dữ liệu bằng `geo.mjs` (d3-geo fitExtent) khi cần đổi khung.
- Khung Mercator không chứa Hoàng Sa, Trường Sa; nếu cần hiển thị quần đảo, thêm lớp riêng từ nguồn chính thống.

## Nâng cấp cảm xúc (bắt buộc)
Đọc `references/cam-xuc.md` trước khi viết cảnh: đặt cung Nén → Vỡ → Bung, nhân vật có biểu cảm đổi theo nhịp, giữ khung trước/sau khoảnh khắc quyết định, màu lạnh → ấm, nhạc dâng dần. Kể bằng hình ảnh, không bằng chữ mô tả trong cảnh.
