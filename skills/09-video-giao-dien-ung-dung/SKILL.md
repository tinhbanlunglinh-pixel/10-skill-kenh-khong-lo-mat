---
name: video-giao-dien-ung-dung
description: Tạo video ngắn phong cách giao diện & ứng dụng (UI motion) bằng code - thẻ bo góc nổi bóng, vòng tiến độ, công tắc, bản đồ định vị, màn hình khóa vuốt mở, bảng xếp hạng, con trỏ bấm, đồng bộ từng câu lời bình. Dùng khi người dùng muốn video UI/app, mockup điện thoại động, hoặc nói "phong cách 09 giao diện ứng dụng".
---
# Video Giao diện & ứng dụng

## Quy trình
1. `scripts/ui.py` + `scripts/mg.py` cùng thư mục; viết `examples/ui_story.py` (mỗi cảnh một chuỗi JS bắt đầu bằng `uibg()`); xem trước `examples/stills.py` (vd `python3 stills.py 0:8,4:8`), kiểm lỗi JS bằng `dbg.py`.
2. Render 2 tiến trình (`render_ui.py 0,2,4` và `1,3,5`), ghép 10.4 s/cảnh (cuối 12 s), `xfade fade 0.25`, nhạc + lời bình, phụ đề tiếng Việt có dấu.

## API (ui.py)
`uibg(a,b)` nền + thanh trạng thái · `ucard(x,y,w,h,t0)` thẻ · `uring` vòng tiến độ · `utoggle` · `cursor([[t,x,y,tap]])` con trỏ bấm · `uava` avatar · `utoast` thông báo. Từ mg.py: `A/F/G/draw/count/cap`.

## Tay nghề
- Giao diện phủ kín khung, không viền điện thoại; thẻ trắng bo 44-60, bóng tím mờ, gradient tím → xanh ngọc.
- Kể bằng hình giao diện: ví trống = tay trắng, biểu tượng cấm = không ai giúp, ghim xe máy chạy trên bản đồ = ra đi, ô nhà lấp đầy + vòng 100% = xây thành phố, số dư đếm lên + thông báo xu = kiếm tiền, vuốt mở khóa = tự mở cửa, bảng xếp hạng đổi chỗ = đi trước thắng.
- Thông báo/hàng chữ dùng thanh xám (skeleton), không viết nhãn.
- Tên biến JS không trùng mg.LIB (`bg`, `chip`, `ring`, `row`, `phone`...).

## Quy tắc kể chuyện bằng hình ảnh (bắt buộc)
- Kể bằng HÌNH, không dùng thẻ chữ mô tả ý. Chữ chỉ là phụ đề lời bình ở dưới.

## Giao diện thật (bắt buộc)
- Mỗi cảnh là một màn hình app thật: thanh trạng thái, header có avatar, thẻ số dư gradient, lưới nút có icon, danh sách có avatar + tiêu đề + phụ đề, tab bar 4 mục. Không dùng thanh xám/skeleton làm nội dung chính.
- Dùng helper `appbg, appheader, tabbar, T, ic, face` trong `scripts/ui.py`; chữ thật bằng tiếng Việt, số liệu có nghĩa (số dư, km, %, điểm).
- Kể chuyện bằng thao tác: con trỏ bấm, khóa mở, thanh tiến độ chạy, hạng nhảy lên #1 — không dùng chú thích mô tả trong cảnh.

## Nâng cấp cảm xúc (bắt buộc)
Đọc `references/cam-xuc.md` trước khi viết cảnh: đặt cung Nén → Vỡ → Bung, nhân vật có biểu cảm đổi theo nhịp, giữ khung trước/sau khoảnh khắc quyết định, màu lạnh → ấm, nhạc dâng dần. Kể bằng hình ảnh, không bằng chữ mô tả trong cảnh.
