# Nghề video bảng trắng (whiteboard explainer) — kiến thức chuyên gia

## 1. Vì sao bảng trắng hiệu quả
Não người dõi theo **nét vẽ đang hình thành** (nguyên lý "tiến trình lộ ra"): người xem luôn đoán nét tiếp theo nên chú ý cao. Vì vậy: vẽ TỪNG NÉT thay vì hiện cả hình; bút luôn ở đúng chỗ đang vẽ.

## 2. Nguyên tắc
1. **Một ý một lần vẽ**: mỗi câu lời bình = một hình/chữ mới, vẽ xong trong đúng độ dài câu (0,5–1,2 s hình, 0,6–1,1 s chữ).
2. **Chữ ngắn viết tay** 1–3 từ, cỡ ≥ 46 px; từ khoá màu đỏ, nhãn xanh dương, "đúng" xanh lá, nhấn mạnh gạch dưới đỏ.
3. **Hình đơn giản nhận ra tức thì**: người que, nhà, bậc thang, cửa, giỏ hàng, lịch, toà nhà. Nét dày 8–11 px, rung nhẹ (±1,6 px), nét đầu/cuối vượt nhau như người thật vẽ.
4. **Bố cục thay đổi theo ý**: phác họa cảnh, con đường, sơ đồ tư duy, bậc thang, chia đôi bảng, trang trống. Không lặp bố cục hai cảnh liền nhau.
5. **Bảng chùi là chuyển cảnh**: cuối mỗi chương bảng chùi quét 0,85 s; cảnh sau bắt đầu từ bảng sạch → cắt thẳng, không cần hiệu ứng khác (đúng quy tắc chuyển cảnh vừa phải).
6. **Chùi cũng là kể chuyện**: "mộng đã vỡ" = chùi giấc mơ ngay trên bảng (`eraseRect`).

## 3. Bảng màu bút (màu thật của bút lông)
xanh dương `#1f3fa8` (thông tin, nhãn), đỏ `#e0382d` (từ khoá, cảnh báo, số 0), xanh lá `#1f9d55` (đúng, tiến bộ), cam `#e8891d` (mặt trời, ngôi sao, tiền), đen `#222428` (khung, chữ chính).

## 4. Nhịp (timing)
- Bút chạm bảng 0–0,1 s sau từ khoá; hình lớn vẽ nhanh (ease in-out), chữ viết tốc độ đều (linear) để bút chạy theo.
- Ngắt thở ≥0,6 s giữa hai cụm; câu cuối giữ im 0,6 s rồi chùi.
- Đường dài dùng ease tuyến tính để bút không "khựng".

## 5. Kỹ thuật làm trong engine
`ink(pts,màu,độ dày,t0,d,{dash,gap,parent,pen})` vẽ nét; `write(x,y,chữ,cỡ,màu,t0,d,góc)` chữ Comic Relief hiện dần kèm bút; `stick(x,y,s,t0,d,màu,{hat})` người que (di chuyển được bằng `A`); `eraseRect(x,y,w,h,t0,d)` bảng chùi; `board()` nền phòng + bảng + khay bút + vệt mờ cũ. Hình bút chì dùng `CI()` vòng tròn, `RC()` hình chữ nhật có nét vượt.

## 6. Checklist
- [ ] Mỗi câu lời có đúng một thứ mới được vẽ, đúng giây.
- [ ] Không chữ nào bị cắt mép bảng (vùng an toàn x 90–990, y 290–1590).
- [ ] Không hình đè chữ; nhãn không giao nhau.
- [ ] Cảnh sau không giống bố cục cảnh trước.
- [ ] Có ít nhất một khoảnh khắc "chùi" kể chuyện.

## 7. Nâng cấp "đẳng cấp" (bản v2)
- **Một cây bút chì duy nhất, KHÔNG có bàn tay/cánh tay** (người dùng đã chốt: chỉ cần cây bút chì chuẩn, đẹp: thân vàng lục giác có sáng/tối, đầu gỗ + chì, khuyên kim loại, tẩy hồng). Bút luôn ở đúng điểm đang vẽ, kể cả khi vẽ nhân vật. Không thêm lại tay.
- **Tốc độ nhanh** (`SPEED=.6`): vẽ xong sớm hơn lời bình, để hình luôn đi trước/ngang lời, không bắt người xem chờ.
- **Nét tự nhiên**: đường hơi cong ngẫu nhiên (`bow`), rung tần số thấp, góc vượt nét, mực marker `multiply` nên chỗ chồng nét đậm hơn, mép bảng có loá sáng quét chậm, camera đẩy vào 4,5% suốt cảnh.
- **Tô màu lệch nét** (`fc`/`fo`): màu tô dịch 4–5 px so với viền như marker thật.
- **Chữ lệch từng ký tự** (dy/rotate ngẫu nhiên) nên giống người viết.
- **Nhân vật** `person(x,y,s,t0,d,{pose:'stand|walk|sit',arms:'open|up|knock',hat})`: đầu tóc mặt, áo tô màu, tay chân cong.
