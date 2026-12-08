# 10 skill xây kênh không lộ mặt

Bộ 10 skill cho Claude để làm **video ngắn dọc 9:16 hoàn toàn bằng code** — không cần quay mặt, không cần công cụ tạo ảnh/video AI trả phí. Mỗi skill là một phong cách hình ảnh riêng, dùng chung một kịch bản và lời bình, đồng bộ hình theo từng câu.

**Tác giả:** Phong Menly · **Đồng tác giả:** nhóm Master mind

## 10 phong cách

| # | Skill | Phong cách | Tải gói |
|---|-------|-----------|---------|
| 01 | [video-phim-tu-lieu](skills/01-video-phim-tu-lieu) | Phim tư liệu: camera trôi, hạt phim, stamp chương, lower-third | [.skill](dist/01-video-phim-tu-lieu.skill) |
| 02 | [video-bang-trang](skills/02-video-bang-trang) | Bảng trắng & nét vẽ tay, người que, chùi bảng chuyển cảnh | [.skill](dist/02-video-bang-trang.skill) |
| 03 | [video-do-hoa-chuyen-dong](skills/03-video-do-hoa-chuyen-dong) | Motion graphics: biểu đồ vẽ dần, thẻ KPI đếm số | [.skill](dist/03-video-do-hoa-chuyen-dong.skill) |
| 04 | [video-giay-cat](skills/04-video-giay-cat) | Thủ công giấy cắt nhiều lớp, parallax, nền phát sáng | [.skill](dist/04-video-giay-cat.skill) |
| 05 | [video-ban-ve-ky-thuat](skills/05-video-ban-ve-ky-thuat) | Bản vẽ kỹ thuật / blueprint, đường kích thước | [.skill](dist/05-video-ban-ve-ky-thuat.skill) |
| 06 | [video-tro-choi-dien-tu](skills/06-video-tro-choi-dien-tu) | Trò chơi 8-bit: pixel, HUD, hộp thoại RPG | [.skill](dist/06-video-tro-choi-dien-tu.skill) |
| 07 | [video-mo-hinh-thu-nho](skills/07-video-mo-hinh-thu-nho) | 3D mô hình thu nhỏ (tilt-shift diorama) | [.skill](dist/07-video-mo-hinh-thu-nho.skill) |
| 08 | [video-du-lieu-ban-do](skills/08-video-du-lieu-ban-do) | Dữ liệu & bản đồ Việt Nam vẽ dần | [.skill](dist/08-video-du-lieu-ban-do.skill) |
| 09 | [video-giao-dien-ung-dung](skills/09-video-giao-dien-ung-dung) | Giao diện & ứng dụng (UI motion), mockup điện thoại | [.skill](dist/09-video-giao-dien-ung-dung.skill) |
| 10 | [video-chu-dong-ap-phich](skills/10-video-chu-dong-ap-phich) | Chữ động & áp phích (kinetic typography) | [.skill](dist/10-video-chu-dong-ap-phich.skill) |

## Cài đặt

**Cách 1 — Claude (claude.ai / app desktop):** tải file `.skill` trong thư mục [`dist/`](dist), vào *Settings → Capabilities → Skills* và tải lên.

**Cách 2 — Claude Code:** chép thư mục skill vào `~/.claude/skills/`:

```bash
git clone https://github.com/tinhbanlunglinh-pixel/10-skill-kenh-khong-lo-mat.git
cp -r 10-skill-kenh-khong-lo-mat/skills/* ~/.claude/skills/
```

Sau đó chỉ cần nói với Claude, ví dụ: *"làm video phong cách 06 trò chơi điện tử về câu chuyện …"*.

## Cần có trên máy

- Python 3 + [Playwright](https://playwright.dev/python/) (Chromium) để chụp từng khung hình
- [ffmpeg](https://ffmpeg.org/) để ghép video, nhạc, lời bình
- (Tuỳ chọn) [Piper TTS](https://github.com/rhasspy/piper) để tạo giọng đọc; hoặc dùng giọng/nhạc của bạn

## Cấu trúc mỗi skill

```
SKILL.md        hướng dẫn cho Claude (quy trình, API, checklist)
references/     nghệ thuật của phong cách + cách nâng cảm xúc
scripts/        bộ máy dựng hình (SVG/JS) và âm thanh
examples/       ví dụ hoàn chỉnh: "Chàng trai Phong Menly"
```

Các ví dụ dùng câu chuyện của anh Phong Menly để minh hoạ; khi làm video của bạn, hãy thay kịch bản, nhân vật và tên bằng nội dung của chính bạn.

## Giấy phép

Phát hành theo giấy phép [MIT](LICENSE). Khi chia sẻ lại, vui lòng giữ ghi công tác giả.
