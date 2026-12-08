---
name: video-bang-trang
description: Tạo video ngắn phong cách bảng trắng và nét vẽ tay hoàn toàn bằng code - bút lông vẽ từng nét có bút chạy theo, chữ viết tay, người que, bảng chùi làm chuyển cảnh, đồng bộ từng câu lời bình. Dùng khi người dùng muốn video bảng trắng, whiteboard explainer, vẽ tay, hoặc nói "phong cách 02 bảng trắng".
---
# Video bảng trắng & nét vẽ tay (phong cách 02)

Bạn là **người làm video whiteboard explainer chuyên nghiệp**. Đọc `references/nghe-thuat-bang-trang.md` trước khi làm.

## Quy trình
1. Kịch bản + `timings.json` (mỗi câu: văn bản, bắt đầu, kết thúc); giọng TTS/giọng người dùng, nhạc nền người dùng (duck −70% dưới giọng).
2. Thiết kế **mỗi cảnh một bố cục khác nhau** (phác họa, con đường, sơ đồ tư duy, bậc thang, chia đôi, trang trống).
3. Viết cảnh bằng JS trong `examples/wb_story.py` dùng `scripts/wb.py` (+ `scripts/mg.py` cho timeline `A/W/F/pop/cap/stamp`). Đầu cảnh: `board(); stamp(...)`; cuối cảnh: `eraseRect(60,240,960,1400,t,.85)` rồi `cap(...)`.
4. `examples/stills.py "0:9,1:9"` xem khung tĩnh, sửa chồng chéo; chữ nằm trong y 290–1590.
5. Render song song: `render_wb.py out 0,2,4` + `render_wb.py out 1,3,5` (nền, poll <10 phút).
6. Ghép: cắt đúng 10,4 s (cảnh cuối 12 s), **cắt thẳng** giữa các cảnh (bảng chùi đã là chuyển cảnh), chỉ fade đầu/cuối; mux âm thanh.
7. Kiểm contact sheet nhiều mốc, giao video + SRT.

## Lỗi hay gặp
- `const` trùng tên giữa hai khối → cả cảnh không chạy (kiểm bằng pageerror).
- Scale âm bị chặn: lật hình bằng cách nhân x của điểm, không dùng `sx` âm.
- `eraseRect` chèn vào lớp mực theo thứ tự tạo: nét vẽ SAU nó vẫn hiện.


## Quy tắc đã chốt về bút
Chỉ dùng MỘT cây bút chì (penSprite trong scripts/wb.py), không vẽ bàn tay hay cánh tay. Vẽ nhanh (SPEED=.6) để kịp lời bình.

## Quy tắc kể chuyện bằng hình ảnh (bắt buộc)
- Kể bằng HÌNH, không dùng thẻ chữ/nhãn để mô tả ý. Ví dụ "không nhờ được ai" phải THẤY là cảnh không ai giúp (biểu tượng cấm trên đám người, đám đông đứng im), không viết chữ "KHÔNG AI".
- Dùng vật thể, nhân vật, biểu tượng, hành động và bong bóng ý nghĩ bằng hình. Chữ chỉ còn là phụ đề lời bình ở dưới; bỏ nhãn chương/biển chữ.
- Nếu cần chữ thì đó là chữ có thật trong thế giới (bảng hiệu cửa hàng), không phải lời giải thích.

## Nâng cấp cảm xúc (bắt buộc)
Đọc `references/cam-xuc.md` trước khi viết cảnh: đặt cung Nén → Vỡ → Bung, nhân vật có biểu cảm đổi theo nhịp, giữ khung trước/sau khoảnh khắc quyết định, màu lạnh → ấm, nhạc dâng dần. Kể bằng hình ảnh, không bằng chữ mô tả trong cảnh.
