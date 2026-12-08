---
name: video-ban-ve-ky-thuat
description: Tạo video ngắn phong cách hình vẽ kỹ thuật / blueprint bằng code - tờ giấy lưới tối, nét trắng vẽ dần, đường kích thước đếm số, đường tâm cam, khung tên, mặt cắt gạch chéo, đồng bộ từng câu lời bình. Dùng khi người dùng muốn video bản vẽ kỹ thuật, blueprint, CAD, hoặc nói "phong cách 05 hình vẽ kỹ thuật".
---

# Video hình vẽ kỹ thuật (phong cách 05)

Video dọc 1080×1920, mỗi cảnh là một tờ bản vẽ khác nhau, được "lập" ngay trước mắt theo từng câu lời bình. Toàn bộ vẽ bằng code (SVG + JS) và chụp từng khung bằng Chrome, ghép bằng ffmpeg. Không cần công cụ ảnh hay video bên ngoài.

**Trước khi dựng, đọc `references/nghe-thuat-ban-ve-ky-thuat.md`** (ngôn ngữ nét, kích thước, đường tâm, nhịp, bố cục, lỗi thường gặp).

## Quy trình
1. Lấy lời bình và thời điểm từng câu (`examples/timings.json`: mỗi cảnh một danh sách `[câu, bắt đầu, kết thúc]`).
2. Chia 5–6 cảnh (mỗi cảnh ~10,4 s). **Mỗi cảnh một bố cục khác nhau** (xem mục 7 trong tài liệu).
3. Viết cảnh trong `examples/bp_story.py` (mỗi cảnh là một chuỗi JS) với engine `scripts/bp.py`.
4. Xem nhanh: `python3 examples/stills.py 0:9,3:9.2` → ảnh `/home/claude/work/b_sheet.png`. Sửa chồng chữ, lệch bố cục.
5. Render: chia 2 tiến trình song song: `python3 examples/render_bp.py <thư mục> 0,2,4` và `1,3,5` (~4–5 phút).
6. Ghép: cắt mỗi clip 10,4 s (clip cuối 12 s), `fade` 0,25 s đầu/cuối, `concat` bằng filter_complex, gắn âm thanh đã trộn (giọng + nhạc), AAC 192k. Không dùng chuỗi overlay dài.
7. Xuất phụ đề `.srt` tiếng Việt, đóng gói `.skill`.

## API engine (scripts/bp.py)
- `sheet()` dựng tờ giấy lưới, khung, con trỏ CAD, camera trôi. Gọi đầu mỗi cảnh. Dùng cùng `stamp(num,tên)` và `cap(chữ,t0,t1,cỡ)` của `mg.py`.
- `obj(list,t0,D,{parent,cur})` vẽ vật thể gồm nhiều nét, chia thời gian theo độ dài nét. `st(d,màu,độ dày,t0,thời lượng,{dash,fc,fo,parent,cur})` vẽ một nét.
- `tx(x,y,chữ,cỡ,màu,t0,thời lượng,{anchor,wt,ls,rot,val,unit})` chữ hiện dần (hoặc đếm số với `val`).
- `dim(a,b,lệch,chữ|{val,from,unit,t0,d},t0,d,{size,col})` đường kích thước có mũi tên và số đếm.
- `cen(x1,y1,x2,y2,t0,d)` đường tâm gạch-chấm. `hatch(pts,gap,t0,d)` gạch mặt cắt. `cloud(x,y,w,h,t0,d)` đám mây sửa đổi.
- `arrow(pts,màu,độ dày,t0,d)` mũi tên đặc. `lead(...)` đường dẫn chú thích. `tblock(số,tên,tỉ lệ,t0)` khung tên.
- `sweep(t0,d)` vạch quét chuyển cảnh (đặt ở ~9,5 s).
- `part.*` thư viện hình: `fig, seat, house, bottle, bowl, cart, building, chip, globe, gear, door, lock, rocket, star, hand`. Trả về danh sách nét cho `obj`.
- Hoạt hình nhóm: `const g=G(x,y,DR); obj(...,{parent:g,cur:false}); A(g,t0,d,{x:[x0,x1],y:[y0,y1],r:[0,30]},'inout')` (giá trị `A` là tuyệt đối).

## Quy tắc đã chốt với người dùng
- Mỗi cảnh một màn hình khác nhau, không dùng một khuôn.
- Chuyển cảnh vừa phải (vạch quét + fade), không rối.
- Giọng, nhạc, kịch bản giữ nguyên giữa các phong cách; chỉ thay hình.
- Phụ đề tiếng Việt, viết đúng dấu.

## Quy tắc kể chuyện bằng hình ảnh (bắt buộc)
- Kể bằng HÌNH, không dùng thẻ chữ/nhãn để mô tả ý. Ví dụ "không nhờ được ai" phải THẤY là cảnh không ai giúp (biểu tượng cấm trên đám người, đám đông đứng im), không viết chữ "KHÔNG AI".
- Dùng vật thể, nhân vật, biểu tượng, hành động và bong bóng ý nghĩ bằng hình. Chữ chỉ còn là phụ đề lời bình ở dưới; bỏ nhãn chương/biển chữ.
- Nếu cần chữ thì đó là chữ có thật trong thế giới (bảng hiệu cửa hàng), không phải lời giải thích.

## Nâng cấp cảm xúc (bắt buộc)
Đọc `references/cam-xuc.md` trước khi viết cảnh: đặt cung Nén → Vỡ → Bung, nhân vật có biểu cảm đổi theo nhịp, giữ khung trước/sau khoảnh khắc quyết định, màu lạnh → ấm, nhạc dâng dần. Kể bằng hình ảnh, không bằng chữ mô tả trong cảnh.
