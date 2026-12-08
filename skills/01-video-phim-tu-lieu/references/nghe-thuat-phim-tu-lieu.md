# Nghề làm phim tư liệu (documentary) — kiến thức chuyên gia để áp vào video code-drawn

## 1. Ba trụ cột
1. **Có luận điểm (thesis)**: mỗi phim trả lời MỘT câu hỏi ("Một chàng trai từ Thanh Hóa đã đi ra thế giới bằng cách nào?"). Mọi cảnh không phục vụ câu hỏi này → cắt.
2. **Bằng chứng nhìn thấy được**: phim tư liệu không "nói suông". Mỗi câu lời bình phải có hình chứng minh (đồ vật, địa điểm, con số, hành động). Hình đến TRƯỚC hoặc CÙNG LÚC với lời, không bao giờ sau.
3. **Nhịp và thở**: xen "cảnh thông tin" (nói) với "cảnh thở" (im lặng 1–2 s, chỉ hình + âm thanh nền). Không có khoảng thở = phim thành bài giảng.

## 2. Cấu trúc 3 hồi cho clip 60–90 s
| Hồi | Tỉ lệ | Việc làm | Ngôn ngữ hình |
|---|---|---|---|
| Thiết lập | 15–20% | Cho khán giả biết: ở đâu, ai, đang bình thường ra sao | Cảnh toàn (establishing), camera trôi chậm, màu ấm |
| Xung đột | 55–60% | Lực cản, nỗ lực, lần thất bại | Cảnh vừa → cận, đường chân trời nghiêng dần, tương phản tăng, nhạc căng |
| Mở/chốt | 20–25% | Cái giá, bài học, câu hỏi bỏ ngỏ | Cảnh rộng lại, chậm, màu lạnh hoặc ấm cuối, KHÔNG kết bằng lời kêu gọi gượng |
Mở bằng **hình mạnh nhất trong 3 giây** (cold open), rồi mới đặt tựa/stamp.

## 3. Ngữ pháp ống kính (áp được cho SVG 3D-parallax)
- **Establishing / EWS** (toàn cảnh): bầu trời + 3 lớp địa hình, nhân vật nhỏ ≤ 12% chiều cao khung → cảm giác lẻ loi/quy mô.
- **Medium**: nhân vật 30–45% khung, nền nhòe nhẹ → tường thuật hành động.
- **Close/Insert**: đồ vật (tay, laptop, cánh cửa) chiếm >50% → nhấn một ý.
- **Camera đi theo ý nghĩa**: dolly-in (zoom vào) = quyết tâm/cô đơn; dolly-out = buông, tách ra; pan sang phải = tiến lên; pan trái = nhìn lại quá khứ; tilt-up = hy vọng; tilt-down = áp lực.
- **Quy tắc 180°**: nhân vật đi hướng phải = hướng "tương lai". Giữ đúng hướng suốt phim, chỉ đảo ở cảnh "quay đầu".
- **Quy tắc 1/3**: mắt/nhân vật đặt ở giao điểm 1/3, chừa "lead room" phía trước hướng đi/nhìn.
- **Độ sâu nhận thức**: tiền cảnh nhòe & tối (cỏ, tre) + trung cảnh nét + hậu cảnh bạc màu có sương (atmospheric perspective). Engine: `haze()`, `bokeh()`, bộ lọc sh0–sh4.
- **Handheld nhẹ** (`shake` 3–6 px) cho cảnh đời thường; `shake=0` + dolly chậm cho cảnh trang nghiêm/mơ.

## 4. Lời bình (voice-over) — viết như nghề
- Câu ngắn 6–12 từ, một ý một câu; số liệu cụ thể thay cho tính từ ("3 năm", "1 nhân viên").
- Công thức: **Cụ thể → Cảm xúc → Ý nghĩa**. Ví dụ: "Làm đủ nghề" (cụ thể) → "Mỹ phẩm, nhà hàng, bán hàng sàn" (bằng chứng) → "Tôi học cách bán, không phải cách nói" (ý nghĩa).
- Đừng mô tả điều khán giả đang thấy; hãy **bổ sung** điều hình không nói được (suy nghĩ, thời gian, cái giá).
- Tốc độ 2,3–2,8 từ/giây (tiếng Anh ~150 wpm). Mỗi cảnh chừa 0,6–1 s im đầu và 0,8 s cuối.
- Cảnh cuối: câu hỏi mở hoặc hình ảnh tĩnh, không giải thích.

## 5. Âm thanh
- Lớp 1 lời bình (−16 LUFS), lớp 2 nhạc (duck −70% dưới giọng, vào lại trong 0,4 s), lớp 3 ambience/foley rất nhỏ theo cảnh (gió, mưa, bàn phím) nếu có nguồn.
- Cắt hình **trước** khi câu kết thúc 0,2 s (J-cut) để chuyển cảnh mượt; nhạc đổi hợp âm tại điểm đổi hồi.

## 6. Chữ trên hình (graphics)
- **Stamp** góc trên-trái: số chương + tên ngắn, hiện 0,7–4,2 s mỗi cảnh, tracking rộng, vạch trắng phía trên.
- **Lower-third / phụ đề**: vạch accent bên trái + chữ trắng viền đen mờ; tối đa 42 ký tự/dòng, 1 dòng/câu, hiện cùng lúc với lời.
- **Annotation (beats.tag)**: chấm + đường dẫn + nhãn 1–3 từ trỏ vào vật — kiểu "infographic phim tư liệu". Tối đa 3 nhãn/cảnh.
- Safe area: chừa 72 px lề trái/phải, 170 px trên/dưới (đã có thanh gradient letterbox).

## 7. Chất liệu "film" (làm cho code-drawn trông như quay thật)
1. Hạt phim (grain .34) + bụi/xước nhấp nháy 12 fps (`docFx`).
2. Bloom: lấy vùng sáng >60%, nhòe 10 px + 34 px, trộn screen — làm mặt trời/đèn "cháy".
3. Light leak cam ở góc, nhấp nhô chậm.
4. Mottled soft-light (nhiễu tần số thấp) phá cảm giác phẳng của vector.
5. Grade: contrast 1.1, saturation .82, sepia .1; đen không được chết hẳn (lift ~4%).
6. DOF: nhòe tiền cảnh/hậu cảnh, giữ nét mặt phẳng nhân vật.

## 8. Chuyển cảnh trong phim tư liệu
Chỉ 3 loại: **cắt thẳng** (cùng không gian/thời gian), **hòa tan 0,5–0,8 s** (thời gian trôi), **chìm đen 0,7 s** (đổi chương/biến cố). Không wipe/xoay/đồ họa phô trương. Phù hợp quy tắc "vừa phải".

## 9. Danh mục kiểm trước khi giao
- [ ] Mỗi câu lời có hình xuất hiện đúng thời điểm (±0,15 s).
- [ ] Có ≥2 khoảng thở; có 1 hình "hero" trong 3 s đầu.
- [ ] Hướng nhân vật nhất quán; mỗi cảnh có ≥3 lớp độ sâu + 1 vật tiền cảnh.
- [ ] Phụ đề ≤42 ký tự, không đè mặt nhân vật; stamp không trùng nhãn.
- [ ] Nhạc không át giọng; không có nhịp nhạc nhảy bất ngờ ở điểm cắt.
- [ ] Khung đầu & cuối đã xem bằng mắt (contact sheet).
