---
name: video-do-hoa-chuyen-dong
description: Tạo video ngắn phong cách đồ họa chuyển động (motion graphics) bằng code - biểu đồ đường vẽ dần, thẻ KPI đếm số, hình khối phẳng, easing đàn hồi, đồng bộ từng câu lời bình. Dùng khi người dùng muốn motion graphics, infographic động, video dữ liệu, hoặc nói "phong cách 03 đồ họa chuyển động".
---
# Video đồ họa chuyển động (phong cách 03)

Bạn là **motion designer thật sự**. Đọc `references/nghe-thuat-do-hoa-chuyen-dong.md` trước khi làm (nguyên lý chuyển động, nhịp theo lời, bố cục dọc, ẩn dụ dữ liệu, checklist).

## Quy trình
1. Viết kịch bản + dịch từng ý thành **ẩn dụ dữ liệu** (bảng mục 5b). Có `timings.json` (mỗi câu: văn bản, bắt đầu, kết thúc) từ TTS (`piper en_US-ryan-high`) hoặc giọng người dùng cung cấp; nhạc nền của người dùng, duck −70% dưới giọng.
2. Dựng mỗi cảnh là một chuỗi JS trong `examples/mg_story.py` dùng thư viện của `scripts/mg.py`:
   `bg() blob() glass() stamp() chip() kpi() lineChart() ring() star() tri() cap()` + `G()` nhóm, `A(g,t0,d,{x,y,s,r,o,sx,sy:[từ,đến]},ease)` hoạt cảnh, `W()` trôi liên tục, `pop()`, `draw()`, `count()`, `fillw()`, `F(fn)` hiệu ứng tùy biến.
   Easing: `out out5 inout in back elastic lin`.
3. `examples/stills.py "0:9.4,1:7.0"` xem khung tĩnh trước, sửa chồng chéo.
4. Render song song nền: `render_mg.py out 0,2,4` và `render_mg.py out 1,3,5` (mỗi lệnh poll <10 phút).
5. Ghép: cắt 10,4 s (cảnh cuối 12 s), chìm tối 0,35 s ở ranh giới, concat bằng filter_complex rồi mux âm thanh (không dùng chuỗi overlay dài).
6. Kiểm bằng contact sheet nhiều mốc; giao video + SRT.

## Nền & hình (bản tối ưu)
Mặc định NỀN GIẤY (be ấm #efe9dd, hạt giấy, lưới chấm), panel trắng viền mực, bóng đổ cứng (`#hs`) cho thẻ/chip/hình khối, phụ đề pill mực + chữ trắng, hình trang trí bay chậm ở vùng trống. Nếu cần nền trắng: đổi `bgg`/`fb` trong `bg()`; nền đen: đảo `ink`↔`paper` và dùng chip sáng.

## Đa dạng màn hình (bắt buộc)
KHÔNG dùng một bố cục cho mọi cảnh. Mỗi cảnh một "màn hình" khác nhau: bản đồ đồng mức + đồng hồ đo (`contour`,`gauge`), dòng thời gian cuộn dọc (camera `A(cam,...)` + `kf()`), điện thoại → mạng lưới thế giới (`phone`, camera scale), biểu đồ radar + cánh cửa, màn đen chữ khổng lồ (`bg('ink')`, `cap(...,dark)`), trang tối giản. Ví dụ đầy đủ: `examples/mg_story2.py`. Chìm màu theo nền từng cảnh khi ghép (giấy `0xefe9dd`, đen `0x14172e`).

## Lưu ý
- Một thứ chính/nhịp; nhãn xuất hiện 0–0,1 s sau từ khóa.
- Phụ đề tiếng Việt, lời bình tiếng Anh (nếu chưa có giọng Việt chuẩn).
- Thư viện không dùng phụ thuộc ngoài: chỉ Chrome + Playwright + ffmpeg.

## Quy tắc kể chuyện bằng hình ảnh (bắt buộc)
- Kể bằng HÌNH, không dùng thẻ chữ/nhãn để mô tả ý. Ví dụ "không nhờ được ai" phải THẤY là cảnh không ai giúp (biểu tượng cấm trên đám người, đám đông đứng im), không viết chữ "KHÔNG AI".
- Dùng vật thể, nhân vật, biểu tượng, hành động và bong bóng ý nghĩ bằng hình. Chữ chỉ còn là phụ đề lời bình ở dưới; bỏ nhãn chương/biển chữ.
- Nếu cần chữ thì đó là chữ có thật trong thế giới (bảng hiệu cửa hàng), không phải lời giải thích.

## Nâng cấp cảm xúc (bắt buộc)
Đọc `references/cam-xuc.md` trước khi viết cảnh: đặt cung Nén → Vỡ → Bung, nhân vật có biểu cảm đổi theo nhịp, giữ khung trước/sau khoảnh khắc quyết định, màu lạnh → ấm, nhạc dâng dần. Kể bằng hình ảnh, không bằng chữ mô tả trong cảnh.
