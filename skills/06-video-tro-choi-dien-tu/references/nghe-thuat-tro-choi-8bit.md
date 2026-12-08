# Nghệ thuật video "Trò chơi điện tử 8-bit"

Kiến thức nghề của một họa sĩ pixel kiêm thiết kế màn chơi. Đọc hết trước khi dựng.

## 1. Cảm giác cần đạt
Người xem phải thấy mình đang xem một màn chơi thật: có HUD, nhân vật điều khiển được, vật phẩm, kẻ địch, hộp thoại. Câu chuyện đời được kể bằng **luật chơi**: kho đồ trống = hai bàn tay trắng, mất tim = trả giá, cửa khoá = không ai mở sẵn, GAME OVER rồi CONTINUE = còn đôi tay.

## 2. Lưới pixel (quan trọng nhất)
- Màn chơi là lưới **94 × 138 ô, mỗi ô 10 px** (vừa khung 940 × 1380). Mọi hình đều là hình chữ nhật nguyên ô, `shape-rendering: crispEdges`. Không có nét cong, không làm mờ.
- Nhân vật cao 14 ô, rộng 12 ô. Vật phẩm 8–12 ô. Chữ HUD 2,4–3,6 ô.
- Chuyển động bị **lượng tử hoá**: vị trí làm tròn về ô nguyên (hàm `hero`), hạt nổ làm tròn mỗi khung. Chuyển động mượt sẽ phá cảm giác 8-bit.
- Sprite là bản đồ ký tự (`SP.hero`, `SP.heart`…): mỗi chữ cái một màu trong bảng `P`, dấu chấm là trong suốt. Thêm sprite = thêm một mảng chuỗi.

## 3. Màu
- Mỗi màn một dải bầu trời 9 băng màu (`game(sky)`), băng cứng không chuyển mượt: hoàng hôn tím-hồng-cam (màn 1), xanh chạng vạng (màn 2), xanh biển (bản đồ), xanh ngọc tối (menu), tím tối (cửa), đen tím (game over).
- Bảng màu giới hạn: đỏ #e0383c, xanh #2f5fd0, vàng #ffd23f, xanh lá #3ddc84, cyan #5fd3ff, trắng. Vàng cho điểm và chữ nhấn, đỏ cho mất mát, xanh lá cho tích cực.
- Scanline CRT (vạch ngang mờ 16%) và vignette ở mép: ít thôi, đủ để có chất máy chơi game.

## 4. HUD và luật chơi
- Trên cùng: 3 tim (trái), `SCORE 000000` vàng và `COIN x NN  LV x-y` (phải). Điểm đếm tăng trong 0,45 s mỗi khi nhặt đồ; tim mất kèm chữ `-1` đỏ bay lên.
- Mỗi lời bình có một sự kiện chơi: nhặt vật phẩm (+100, hạt nổ vàng), mất tim, cánh cửa khoá (ACCESS DENIED), bản đồ thế giới, thanh XP, đếm ngược CONTINUE.
- Hộp thoại kiểu RPG: nền tối, viền trắng + viền cyan mảnh, chữ gõ từng ký tự. Chữ nhấp nháy (`blink`) cho lời kêu gọi hành động.

## 5. Nhịp và thời gian
1. Mỗi câu lời bình = một sự kiện mới đúng giây bắt đầu câu (lấy từ `timings.json`).
2. Nhân vật di chuyển bằng keyframe `[t, x, y, trạng_thái, độ_cao_nhảy]` (`stand|walk|jump|sit|hide`); đoạn có độ cao nhảy vẽ cung parabol. Hai khung đi bộ đổi mỗi 1/7 s.
3. Vật phẩm lơ lửng nhún 1 ô, biến mất khi nhặt cùng hạt nổ và điểm cộng.
4. Camera chỉ phóng nhẹ 2,5% suốt cảnh; không rung.
5. Chuyển cảnh vừa phải: **iris** (vòng tròn thu lại, rồi mở ra ở cảnh sau), lượng tử hoá bước 32 px cho đúng chất retro, kèm fade 0,25 s.

## 6. Mỗi cảnh một màn chơi khác nhau (bắt buộc)
1. **Màn 1-1 đi ngang**: cánh đồng hoàng hôn, nhà tranh, tre, kho đồ ba ô trống, nhân vật chạy ra khỏi khung.
2. **Leo bậc thang platformer**: nhảy qua 4 bệ, nhặt chai mỹ phẩm, bát phở, xe hàng; thanh thời gian "3 NĂM"; lâu đài công ty; mất tim.
3. **Bản đồ thế giới**: đảo nhỏ quê nhà đối diện lục địa lớn ×4 có chip AI, sao thành tựu, đường chấm đưa nhân vật đi.
4. **Menu nâng cấp RPG**: LEVEL UP, thanh XP, ba kỹ năng có 10 ô, rồi nhân vật tiến lại cánh cửa với bộ đếm khoảng cách.
5. **Cánh cửa khoá**: cửa to, ổ khoá đỏ, ACCESS DENIED, nhân vật bật ngược mất tim, ghế trống, tên lửa bay đi.
6. **GAME OVER / CONTINUE**: nhân vật ngồi, pha lê vỡ thành hạt, hai bàn tay, đếm ngược 9→0, PRESS START, tim hồi đủ.

## 7. Lỗi thường gặp
- Tên biến JS trùng thư viện (`chip` trùng hàm của `mg.py`): đặt tên khác, kiểm tra bằng vòng lặp `pageerror`.
- Thứ tự vẽ: phần tử tạo sau nằm trên. Muốn đưa lên trên hãy `GR.appendChild(g)`.
- Nhóm `G` dùng `A()` với giá trị **tuyệt đối**, không phải độ lệch.
- Chữ hộp thoại phải nằm trong hộp; kiểm tra khung hình ở giữa và cuối cảnh.
- Chữ có dấu tiếng Việt dùng DejaVu Sans Mono Bold (đủ dấu).

## 8. Checklist giao
- [ ] 6 cảnh, 6 màn chơi khác nhau, HUD luôn đúng (tim, điểm, xu).
- [ ] Mỗi câu lời bình có một sự kiện mới đúng giây; không chữ nào đè nhân vật.
- [ ] Chuyển động lượng tử hoá, không nét cong.
- [ ] Iris + fade, không hiệu ứng khác.
- [ ] Phụ đề tiếng Việt khớp giây; nhạc và giọng giữ nguyên.
