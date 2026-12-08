---
name: video-tro-choi-dien-tu
description: Tạo video ngắn phong cách trò chơi điện tử 8-bit bằng code - lưới pixel, nhân vật nhảy/chạy, HUD tim-điểm-xu, hộp thoại RPG, bản đồ thế giới, GAME OVER/CONTINUE, đồng bộ từng câu lời bình. Dùng khi người dùng muốn video pixel art, game retro, 8-bit, hoặc nói "phong cách 06 trò chơi điện tử".
---

# Video trò chơi điện tử 8-bit (phong cách 06)

Video dọc 1080×1920; mỗi cảnh là một màn chơi khác nhau, kể câu chuyện bằng luật chơi (tim, điểm, cửa khoá, game over). Vẽ hoàn toàn bằng code (SVG + JS), chụp từng khung bằng Chrome, ghép bằng ffmpeg. Không cần công cụ ảnh hay video bên ngoài.

**Đọc `references/nghe-thuat-tro-choi-8bit.md` trước khi dựng** (lưới pixel, màu, HUD, nhịp, 6 kiểu màn chơi, lỗi thường gặp).

## Quy trình
1. Lấy lời bình và thời điểm từng câu (`examples/timings.json`).
2. Chia 5–6 cảnh (~10,4 s, cảnh cuối 12 s), mỗi cảnh một kiểu màn chơi khác nhau.
3. Viết cảnh trong `examples/px_story.py` (mỗi cảnh là một chuỗi JS) bằng engine `scripts/px.py`.
4. Kiểm tra lỗi JS và xem nhanh: `python3 examples/stills.py 0:9,2:8.5` → `/home/claude/work/p_sheet.png`.
5. Render chia 2 tiến trình song song: `python3 examples/render_px.py <thư mục> 0,2,4` và `1,3,5` (~4 phút).
6. Ghép: cắt mỗi clip 10,4 s (clip cuối 12 s), `fade` 0,25 s, `concat` bằng filter_complex, gắn âm thanh đã trộn, AAC 192k.
7. Phụ đề `.srt` tiếng Việt; đóng gói `.skill`.

## API engine (scripts/px.py)
- `game(sky,hud)` dựng khung màn hình, bầu trời băng màu, HUD, scanline; `iris(tClose,cx,cy)` mở/đóng vòng tròn chuyển cảnh.
- `hud({hearts:[[t,n]],score:[[t,v]],coin:[[t,v]],lv:'1-1'})` (đã gọi trong `game`).
- Hình: `spr(map,pal,x,y,parent,flip)`, thư viện `SP` (hero 5 khung, heart, slime, bottle, bowl, cart, gear, star, hand, rocket), `grass`, `ground`, `mount`, `stars`, `grow`, `pxr` (ô chữ nhật theo lưới).
- Hành động: `hero(keys,{flash})` với keyframe `[t,x,y,'stand|walk|jump|sit|hide',độ_cao_nhảy]`, `item(map,x,y,t0,tNhặt,điểm)`, `burst(x,y,t0,màu,n)`, `floatTx(x,y,chữ,màu,t0)`.
- Chữ: `ptx(x,y,chữ,cỡ,màu,t0,d,{anchor,blink,until})`, hộp thoại `dbox(x,y,w,h,t0,t1)`.
- Đối tượng trong `examples/px_story.py`: `houseG`, `castleG`, `doorG`, `padlock`, `seaWaves`.
- Lưu ý: giá trị trong `A()` là tuyệt đối; tên biến JS không trùng `mg.py` (ví dụ `chip`).

## Quy tắc đã chốt với người dùng
- Mỗi cảnh một màn hình khác nhau.
- Chuyển cảnh vừa phải (iris + fade).
- Giọng, nhạc, kịch bản giữ nguyên giữa các phong cách; chỉ thay hình.
- Phụ đề tiếng Việt, đúng dấu.

## Quy tắc kể chuyện bằng hình ảnh (bắt buộc)
- Kể bằng HÌNH, không dùng thẻ chữ/nhãn để mô tả ý. Ví dụ "không nhờ được ai" phải THẤY là cảnh không ai giúp (biểu tượng cấm trên đám người, đám đông đứng im), không viết chữ "KHÔNG AI".
- Dùng vật thể, nhân vật, biểu tượng, hành động và bong bóng ý nghĩ bằng hình. Chữ chỉ còn là phụ đề lời bình ở dưới; bỏ nhãn chương/biển chữ.
- Nếu cần chữ thì đó là chữ có thật trong thế giới (bảng hiệu cửa hàng), không phải lời giải thích.

## Nâng cấp cảm xúc (bắt buộc)
Đọc `references/cam-xuc.md` trước khi viết cảnh: đặt cung Nén → Vỡ → Bung, nhân vật có biểu cảm đổi theo nhịp, giữ khung trước/sau khoảnh khắc quyết định, màu lạnh → ấm, nhạc dâng dần. Kể bằng hình ảnh, không bằng chữ mô tả trong cảnh.
