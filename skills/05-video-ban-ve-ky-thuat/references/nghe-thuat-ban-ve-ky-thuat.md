# Nghệ thuật video "Hình vẽ kỹ thuật" (blueprint / CAD)

Tài liệu này là kiến thức nghề của một họa viên kỹ thuật kiêm đạo diễn đồ họa. Đọc hết trước khi dựng.

## 1. Cảm giác cần đạt
Video phải giống một bản vẽ thật đang được lập ngay trước mắt: chính xác, sạch, có hệ thống. Người xem thấy "người này hiểu cấu trúc của vấn đề". Mọi thứ trên màn hình phải có chức năng: nét, kích thước, ghi chú, khung tên. Không trang trí thừa.

## 2. Ngôn ngữ nét vẽ (chuẩn ISO/TCVN rút gọn)
| Loại nét | Màu / độ dày | Dùng cho |
|---|---|---|
| Nét liền đậm | trắng #eaf2ff, 4–5 px | đường bao thấy được của vật thể |
| Nét liền mảnh | trắng 2,6 px | chi tiết bên trong, ô cửa, ren |
| Nét đứt (khuất) | xám xanh #8aa3c4, 2,4 px, đứt 10–12 | phần bị che, đường dự kiến, "ý định" |
| Nét gạch chấm | cam #ff9a3c, 2,4 px | **đường tâm / trục đối xứng** (dài–ngắn–chấm–ngắn) |
| Đường kích thước | cyan #5fd3ff, 2,6 px, mũi tên đặc | khoảng cách, chiều cao, đường kính |
| Gạch mặt cắt (hatching) | xanh nhạt 1,6 px, góc 45° | phần vật liệu bị cắt, mặt đất |
| Đám mây sửa đổi | đỏ, cung tròn liền | khoanh vùng cần chú ý / lỗi / thay đổi |
Quy tắc: tối đa 3 độ dày nét trong một khung hình. Đỏ chỉ dùng cho cảnh báo, vàng cho con số và điểm nhấn (mỗi cảnh một điểm nhấn chính).

## 3. Kích thước (dimension)
- Gồm 2 đường gióng (extension line), 1 đường kích thước có mũi tên hai đầu, 1 con số ở giữa có nền che đường.
- Đường gióng vượt đường kích thước 2–3 mm (ở đây 8–16 px), không chạm vật thể.
- Số **đếm tăng từ 0** (hoặc đếm lùi) khi vẽ: tạo cảm giác đo thật. Số ngắn gọn, đơn vị sau số (cm, NĂM, ×4).
- Con số xoay theo đường đo, luôn đọc được từ dưới hoặc từ phải.

## 4. Đường tâm & đối xứng
Đường tâm cam đi qua mọi vật đối xứng (người, nhà, cửa, tên lửa, quả địa cầu), vượt ra ngoài biên 20–40 px. Đây là "chữ ký" của bản vẽ kỹ thuật. Đường tâm vẽ **sau** vật thể 0,1–0,3 s hoặc ngay trước, không bao giờ cùng lúc với nét đậm.

## 5. Khung bản vẽ & khung tên
- Khung viền trong cách mép 34 px, có vạch chia vùng (zone tick) ở 4 cạnh.
- Khung tên ở góc phải dưới: số bản vẽ, tên bản vẽ, tỉ lệ (con số tỉ lệ màu vàng). Mỗi cảnh một bản vẽ: `BẢN VẼ 01`, `02`…, tỉ lệ thay đổi (1:1, 1:2, 1:4…) để gợi "độ phóng" của ý.
- Lưới nền: ô nhỏ 20 px rất mờ (alpha .085), ô lớn 100 px mờ (alpha .17), vignette tối ở góc.

## 6. Nhịp động (timing)
1. **Bám câu lời bình.** Mỗi câu = một vật thể/nhóm ghi chú mới, bắt đầu đúng giây bắt đầu câu (lấy từ `timings.json`). Vật thể vẽ xong trước khi câu kết thúc.
2. Thứ tự đọc của mắt: vật thể → đường tâm → kích thước → ghi chú. Mỗi tầng chậm hơn tầng trước 0,1–0,3 s.
3. Tốc độ nét: chia thời gian theo **độ dài nét** (hàm `obj`) để mọi nét có cùng vận tốc, không nét nào lê thê.
4. Con trỏ CAD (chữ thập vàng + ô vuông) chạy theo đầu nét đang vẽ: một con trỏ duy nhất, ẩn khi không vẽ.
5. Máy quay chỉ trôi chậm (phóng 4% trong cảnh). Không lia, không rung.
6. Chuyển cảnh vừa phải: **vạch quét cyan** đi từ trái sang phải, bản vẽ phía sau vạch biến mất; cảnh sau bắt đầu từ tờ giấy lưới trống. Kèm fade 0,25 s ở đầu/cuối clip.

## 7. Bố cục: mỗi cảnh một kiểu (bắt buộc)
Không dùng lại một khuôn. Các kiểu bố cục đã dùng, chọn kiểu hợp ý:
1. **Hình chiếu đứng + bảng thông số** (con người, ngôi nhà, bảng "VỐN / CHỖ DỰA / ĐƯỜNG TẮT").
2. **Trục thời gian** nằm ngang, các vật đứng trên trục, đường kích thước "3 NĂM" phía dưới, bậc thang giá phải trả phía trên.
3. **Sơ đồ mạch / so sánh tỉ lệ**: chip AI với đường mạch tỏa ra; vòng tròn nhỏ ("thế giới của anh") bên cạnh quả địa cầu lớn gấp ×4.
4. **Hình lắp ráp**: bánh răng ăn khớp quay, bóng số, bảng chi tiết (BOM), cửa với người tiến lại gần và khoảng cách đếm lùi.
5. **Cảnh báo / mặt cắt**: cánh cửa bị khoanh mây đỏ, đồng hồ chờ bị gạch chéo, tên lửa nét liền bay đi.
6. **Chi tiết phóng to**: vòng tròn đứt nét "CHI TIẾT A (2:1)" chứa hai bàn tay, người ngồi hình chiếu cạnh, mảnh vỡ của giấc mơ.

## 8. Biểu tượng = hình học thật
Vẽ bằng hình học sạch, không bằng "nét tay": đường thẳng, cung tròn, đa giác. Thư viện `part` trong `bp.py`: `fig` người đứng, `seat` người ngồi, `house`, `bottle`, `bowl`, `cart`, `building`, `chip`, `globe`, `gear`, `door`, `lock`, `rocket`, `star`, `hand`. Thêm biểu tượng mới: trả về danh sách `{d, c, w, dash}`, vẽ quanh gốc (chân vật ở y=0, đối xứng quanh x=0).

## 9. Lỗi thường gặp
- Chồng chữ lên nét: giữ ≥ 24 px khoảng trống, dùng nền che (`dim` tự có).
- Dùng `A()` cho nhóm đặt tại vị trí khác (0,0): giá trị trong `A` là **tuyệt đối**, không phải độ lệch. Với nhóm `G(x,y)` phải ghi `x:[x, x+dx]`.
- Quá nhiều màu: giữ trắng + cyan + cam + vàng; đỏ chỉ cho lỗi.
- Chữ Việt in hoa phải kiểm tra dấu (Montserrat đủ dấu).

## 10. Checklist trước khi giao
- [ ] 6 cảnh, 6 bố cục khác nhau; mỗi cảnh có khung tên riêng.
- [ ] Mỗi câu lời bình có một hình/ghi chú mới đúng giây.
- [ ] Có đường tâm, đường kích thước với số đếm, ít nhất một nét đứt, một mặt cắt gạch.
- [ ] Không chữ nào đè nét; xem khung hình ở cuối mỗi cảnh.
- [ ] Chuyển cảnh: vạch quét + fade; không hiệu ứng khác.
- [ ] Phụ đề tiếng Việt khớp giây; nhạc và giọng giữ nguyên.
