---
name: video-giay-cat
description: Tạo video ngắn phong cách thủ công giấy cắt (nhiều lớp giấy có bóng đổ, nền phát sáng từ phía sau, camera trôi và parallax) hoàn toàn bằng code, không cần công cụ ảnh hoặc video bên ngoài. Dùng khi người dùng muốn video giấy cắt, shadow puppet, paper cut, cảnh làng quê, truyện kể có chất thủ công, hoặc nói "phong cách 04 thủ công".
---

# Video thủ công giấy cắt (vẽ bằng code)

Mỗi cảnh là nhiều lớp giấy (SVG) xếp chồng, có bóng đổ thật, nền sáng từ phía sau. Camera trôi chậm và parallax: lớp xa di chuyển ít, lớp gần di chuyển nhiều. Toàn bộ chạy bằng Python + Chrome (Playwright) + ffmpeg, không tốn credit ảnh/video.

## Khi nào dùng
- Kể chuyện, quote, nội dung văn hóa, giáo dục, mở đầu cảm xúc cho video.
- Không hợp: demo giao diện phần mềm, biểu đồ số liệu, tin tức nhanh. Với các nội dung đó, đề nghị phong cách khác (giao diện, đồ họa chuyển động, dữ liệu).

## Quy trình

1. **Chốt brief (tối đa 1 câu hỏi nếu thiếu):** chủ đề/script, độ dài (mặc định 3 cảnh x 6 giây), khung (mặc định 9:16, 1080x1920), bảng màu.
2. **Viết storyboard** theo `references/storyboard-templates.md`: mỗi cảnh 1 dòng gồm bảng màu, các lớp từ xa đến gần, chuyển động, chữ.
3. **Viết script cảnh** theo mẫu `examples/muc_dong.py`: tạo `Scene(...)`, thêm lớp bằng `sc.add(tên, svg, depth, sway, flicker)`, thêm chữ bằng `sc.caption(...)`.
4. **Kiểm tra từng cảnh bằng ảnh tĩnh trước khi render video:**
   ```python
   from papercut import still
   still(scene, "kiemtra.png", t=3)   # xem ảnh thật, sửa lỗi rồi mới render
   ```
   Xem ảnh (Read) và đối chiếu checklist ở `references/style-guide.md`.
5. **Render bản nháp** (`quality="draft"`, nửa độ phân giải, nhanh) để duyệt chuyển động; duyệt xong mới render `quality="final"`.
   ```python
   from papercut import render_video
   render_video([cảnh1, cảnh2, cảnh3], "ketqua.mp4", quality="draft")
   ```
   Chạy thử bộ máy: `python3 scripts/papercut.py demo --out demo.mp4 --quality draft`.
6. **Kiểm tra video:** trích khung hình ở đầu, giữa, cuối mỗi cảnh (`ffmpeg -ss`), ghép thành một tấm và xem. Chỉ giao khi hết lỗi.
6b. **Âm thanh (bắt buộc hỏi hoặc tự thêm):** video render ra mặc định KHÔNG có tiếng. Tạo nền bằng `python3 scripts/make_audio.py nen.wav <độ_dài_giây> <giây_bắt_đầu_cảnh_đêm>` (sáo ngũ cung, gió, dế, không dính bản quyền) rồi `render_video(..., audio="nen.wav")`. Nếu người dùng có giọng đọc/nhạc riêng thì dùng file của họ. Kiểm tra bằng `ffprobe` có luồng audio và `volumedetect` không im lặng.
7. **Giao file** cho người dùng kèm 1 dòng mô tả; nếu cần, tạo bài đăng theo `references/bai-dang-tu-video.md`.

## Thư viện lớp có sẵn (trong `Scene`)
`hills` (đồi), `sun`, `moon` (trăng lưỡi liềm), `stars`, `cloud`, `bamboo`, `grass`, `kite`, `lantern`, `birds`, `boy_flute` (chú bé thổi sáo). Bảng màu: `hoang_hon`, `binh_minh`, `dem`, `rung`. Muốn thêm hình mới, viết chuỗi SVG theo quy tắc trong style-guide rồi `sc.add`.

## Quy tắc cứng
- Mọi thứ phải là "giấy": hình phẳng, mép sắc, có bóng đổ. Không dùng gradient trong thân lớp giấy (chỉ nền sau cùng được phát sáng).
- Lớp xa sáng và nhạt, lớp gần tối và đậm. Lớp gần nhất luôn là bóng đen (cỏ, tre) để tạo chiều sâu.
- Chuyển động chậm, êm: đồng thời tối đa 3 loại (camera, đung đưa, nhấp nháy). Không giật.
- Chữ tiếng Việt có dấu phải hiển thị đúng (font Lora). Chữ ngắn, một dòng, hiện/ẩn mượt.
- Không bịa số liệu, không dùng nhân vật hay thương hiệu có bản quyền, không sao chép hình hay caption của kênh khác. Nhân vật và cảnh đều là nội dung gốc.
- Nếu Chrome/ffmpeg không chạy được, báo lỗi cụ thể và đề xuất bước tiếp theo, không bỏ qua bước kiểm tra.


## Nhân vật có khớp (figure.py)
Dùng `scripts/figure.py` cho người: walk/idle/sit_type/slump/sit_rest + props. QUY TẮC: mỗi cảnh một dáng riêng theo bối cảnh câu chuyện (đi, gõ máy, gục, ngồi nghỉ); không dùng một pose cho mọi cảnh. Ví dụ: examples/phong_menly.py.

## Hình hiện theo lời dẫn + chuyển cảnh (beats.py) — BẮT BUỘC cho video có lời đọc
1. Có giọng đọc trước → đo mốc từng CÂU (timings.json) → viết cảnh theo mốc đó, KHÔNG đoán.
2. Mỗi câu = 1 beat: `appear(svg, t, kind)` (pop/drop/rise/slide/slider), `tag()` thẻ chữ khóa, `fade()`, `move()`; nhân vật đổi dáng bằng 2-3 bản figure cross-fade (`op` theo mốc).
3. Caption đáy = ý của câu (ngắn, ≤28 ký tự cỡ chữ 48+), đổi đúng lúc câu đổi.
4. Chuyển cảnh có kiểu theo nội dung: `render_video(..., transitions=[...], fades=[...])` (slideleft = đi tiếp, fadeblack = vào đêm, circleopen = mở ra thế giới, horzclose = cánh cửa khép). Độ dài cảnh i = 10.4 + fades[i] để cảnh sau bắt đầu đúng i*10.4s.
5. Chiều sâu: ≥10 lớp/cảnh (trời, đồi xa, sương `mist`, bụi `motes`, tia `rays`, tiền cảnh cỏ/tre), mỗi lớp depth khác nhau.
Ví dụ: examples/phong_menly3.py + story_main3.py + timings.json.

## Chuyển cảnh giấy cắt kiểu intro (transitions.py) + lớp giấy nét
- `render_transition(kind, dir, cover, reveal)` sinh PNG alpha: `rem` (rèm giấy 4 lớp có bóng + chỉ khâu), `song` (sóng đồng tâm + trăng), `quat` (cánh quạt tia nắng), `cua` (hai cánh cửa gỗ khép rồi mở, ánh sáng ở khe), `mat` (mống mắt khép/mở), `intro` (giấy mở ra đầu video).
- Cách ghép (examples/compose_transitions.py): cắt CỨNG đúng mốc `i*10.4s` (cuối pha cover), phủ PNG theo từng đoạn rồi nối lại; KHÔNG dùng một chuỗi overlay dài (ffmpeg dễ cụt video).
- Lớp giấy nét: bóng tiếp xúc sắc + bóng khuếch tán + viền sáng mép trên (đã có sẵn trong `_defs`), tương phản ramp cao, sương mỏng (`mist` đã giảm), grain nhẹ. Tránh blur/halo lớn che các lớp.

## Quy tắc chuyển cảnh: VỪA PHẢI (yêu cầu của chủ kênh)
Chuyển cảnh chỉ để ngắt nhịp, không được rối mắt: tối đa 0.6–0.9s mỗi lần, dùng 1–2 kiểu nhẹ (rèm giấy, mờ đen, mống mắt) lặp lại cho cả video; cảnh nào cũng ưu tiên hình đang kể chuyện, không để hiệu ứng lấn nội dung. Chỉ dùng kiểu cầu kỳ (quạt nắng, cửa) khi nó là ý của câu chuyện.

## Quy tắc kể chuyện bằng hình ảnh (bắt buộc)
- Kể bằng HÌNH, không dùng thẻ chữ/nhãn để mô tả ý. Ví dụ "không nhờ được ai" phải THẤY là cảnh không ai giúp (biểu tượng cấm trên đám người, đám đông đứng im), không viết chữ "KHÔNG AI".
- Dùng vật thể, nhân vật, biểu tượng, hành động và bong bóng ý nghĩ bằng hình. Chữ chỉ còn là phụ đề lời bình ở dưới; bỏ nhãn chương/biển chữ.
- Nếu cần chữ thì đó là chữ có thật trong thế giới (bảng hiệu cửa hàng), không phải lời giải thích.

## Nâng cấp cảm xúc (bắt buộc)
Đọc `references/cam-xuc.md` trước khi viết cảnh: đặt cung Nén → Vỡ → Bung, nhân vật có biểu cảm đổi theo nhịp, giữ khung trước/sau khoảnh khắc quyết định, màu lạnh → ấm, nhạc dâng dần. Kể bằng hình ảnh, không bằng chữ mô tả trong cảnh.
