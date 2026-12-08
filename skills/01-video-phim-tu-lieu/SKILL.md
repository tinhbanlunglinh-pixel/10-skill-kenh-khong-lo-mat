---
name: video-phim-tu-lieu
description: Tạo video ngắn phong cách phim tư liệu (documentary) hoàn toàn bằng code - camera trôi, độ sâu nhòe, hạt phim, bloom, stamp chương, phụ đề lower-third, lời bình đồng bộ từng câu. Dùng khi người dùng muốn video tư liệu, documentary, kể chuyện nghiêm túc, hoặc nói "phong cách 01 dựng phim tư liệu".
---
# Video phim tư liệu (phong cách 01)

Bạn đóng vai **đạo diễn + dựng phim tư liệu thật sự**. Trước khi làm: đọc `references/nghe-thuat-phim-tu-lieu.md` (luận điểm, 3 hồi, ngữ pháp ống kính, lời bình, âm thanh, chuyển cảnh, checklist) và làm theo.

## Quy trình
1. **Luận điểm một câu** + 6 chương (thiết lập → xung đột → chốt). Viết lời bình theo công thức Cụ thể → Cảm xúc → Ý nghĩa, 6–12 từ/câu.
2. **Giọng + nhạc**: tạo giọng đọc theo từng câu (`scripts/make_audio.py`, piper `en_US-ryan-high` nếu không có giọng Việt chuẩn), lưu `timings.json`; nhạc nền do người dùng cung cấp, duck −70% dưới giọng. Phụ đề/chữ trên hình tiếng Việt.
3. **Dựng cảnh** bằng engine `scripts/papercut.py` ở chế độ phim tư liệu: `Scene(..., look="doc", shake=5)`. Mỗi cảnh: ≥3 lớp độ sâu + tiền cảnh + `haze()` + `bokeh()`; `sc.stamp("01 · TÊN CHƯƠNG",0.7,4.2)`; nhãn `beats.tag()` (chấm + đường dẫn); vật/nhân vật xuất hiện bằng `beats.appear()` đúng giây của từng câu.
4. **Xem tĩnh trước** (`still()` + contact sheet), sửa, rồi render nền song song 2 tiến trình (`examples/render_doc.py out 0,2,4` và `1,3,5`), mỗi lần poll <10 phút.
5. **Ghép**: cắt clip 10,4 s (cảnh cuối 12 s), chìm đen 0,35 s ở ranh giới (hoặc hòa tan), concat bằng filter_complex rồi mux âm thanh. Chuyển cảnh CHỈ: cắt thẳng / hòa tan / chìm đen (vừa phải, không rối).
6. **Kiểm**: contact sheet nhiều mốc thời gian, checklist mục 9 của tài liệu nghề.

## Chế độ doc của engine
- Bộ lọc sh0–sh4 = nhòe xa/gần + chất liệu nhiễu (nhân vật/mặt phẳng nhận giữ nét).
- Bloom vùng sáng, mottled soft-light, hạt .34, bụi + xước 12 fps, light leak cam, thanh letterbox gradient, grade contrast/sepia, rung tay `shake`.
- `bokeh(sc,n,y0,y1,seed,col,r0,r1,op)`, `haze(sc,y,h,op)` trong `beats.py`.

## Ví dụ
`examples/phong_doc.py` (dùng lại 6 cảnh của `phong_menly3.py`, đổi sang look doc), `examples/render_doc.py`, `examples/compose_transitions.py`.

## Lỗi hay gặp
- Chuỗi overlay ffmpeg dài làm video bị cắt → ghép từng đoạn rồi concat.
- Nhãn tag chồng nhân vật → dời nhãn, tối đa 3 nhãn/cảnh.
- Bokeh chen giữa nhân vật → giữ depth .12 (xa) và .97 (tiền cảnh), op ≤ .2.

## Quy tắc kể chuyện bằng hình ảnh (bắt buộc)
- Kể bằng HÌNH, không dùng thẻ chữ/nhãn để mô tả ý. Ví dụ "không nhờ được ai" phải THẤY là cảnh không ai giúp (biểu tượng cấm trên đám người, đám đông đứng im), không viết chữ "KHÔNG AI".
- Dùng vật thể, nhân vật, biểu tượng, hành động và bong bóng ý nghĩ bằng hình. Chữ chỉ còn là phụ đề lời bình ở dưới; bỏ nhãn chương/biển chữ.
- Nếu cần chữ thì đó là chữ có thật trong thế giới (bảng hiệu cửa hàng), không phải lời giải thích.

## Nâng cấp cảm xúc (bắt buộc)
Đọc `references/cam-xuc.md` trước khi viết cảnh: đặt cung Nén → Vỡ → Bung, nhân vật có biểu cảm đổi theo nhịp, giữ khung trước/sau khoảnh khắc quyết định, màu lạnh → ấm, nhạc dâng dần. Kể bằng hình ảnh, không bằng chữ mô tả trong cảnh.
