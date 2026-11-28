# Game: giai đoạn, màn hình bắt buộc, save, phát hành

## Mục lục
1. Câu hỏi đầu dự án
2. Giai đoạn và cổng
3. Màn hình theo điều kiện
4. Quy tắc từng màn
5. Quyết định về save
6. Game chạy trên trình duyệt
7. File lĩnh vực mặc định
8. Checklist phát hành

## 1. Câu hỏi đầu dự án (hỏi gộp một lượt, câu nào cũng có mặc định)

| Câu hỏi | Mặc định nếu người dùng nói "bạn chọn" | Ảnh hưởng tới |
|---|---|---|
| Ý tưởng, thể loại, cảm giác muốn có | (bắt buộc người dùng nói) | README |
| Nền tảng: trình duyệt / PC / mobile; điều khiển bằng gì | trình duyệt, bàn phím + chuột | Settings › Điều khiển; Quit; §6 |
| (Nếu là trình duyệt) Phát hành ở đâu: mở file trực tiếp / host riêng / nhúng (itch.io, iframe); có hỗ trợ điện thoại không | host riêng, chỉ máy tính | §6 |
| Chơi thời gian thực hay theo lượt | thời gian thực | Pause |
| Thua là hết, thua mềm, hay không có thua | thua là hết | Game over |
| Có kết thúc không | có | Results, Credits |
| Tiến độ có giữ giữa các lần chơi không; lưu ở máy hay server | có, lưu trên máy | Save, Continue/Load, tài khoản |
| Có tài khoản không; chơi nhiều người ở mức nào (bảng dưới) | không; một người | mức nào cần server thì dùng thêm `webapp.md` §3 |
| Thể loại có những lựa chọn định hình nào; tính năng nào của thể loại để sau | AI liệt kê 3–5 lựa chọn của thể loại (đánh dấu là giả thuyết), người dùng chọn | README › Scope; mục "để sau" ghi sẵn vào `ideas.md` |
| Điều gì phải giữ nguyên dù sau này đổi gì (cảm giác, nhân vật, luật chơi cốt lõi) | để trống, điền sau khi chơi thử | README › Keep |
| Có cốt truyện / nhân vật / pet / chiến đấu / nhiều màn chơi không | theo ý tưởng | file lĩnh vực (§7) |
| Có âm thanh, có lời thoại không | có âm thanh, không thoại | Âm thanh, phụ đề |
| Ngôn ngữ giao diện | tiếng Việt | Settings › Ngôn ngữ |
| Tier accessibility | Basic | Settings › Accessibility |

**Mức chơi nhiều người** (CCGS `online-and-devices.md`): cùng một màn hình (không cần mạng) · async (bảng xếp hạng, thử thách hằng ngày, lượt chơi qua nhiều ngày) · session (trận với bạn bè trên máy riêng) · dedicated server (đấu xếp hạng với người lạ) · persistent world (thế giới chung kiểu MMO). Từ mức async trở lên đều cần server. Bản đầu có thể dùng thay thế (bảng điểm trên máy, bot ghi rõ là bot), nhưng bản thay thế không chứng minh được phần online chạy đúng.

Câu "cảm giác muốn có" và mục Keep chỉ là chữ cho tới khi quy thành số. Skill này không đặt những số đó. Nếu có skill `game-feel`: chốt README xong thì chuyển phần cảm giác sang đó để chốt một động từ cốt lõi (ghi vào README › Core loop) và đặt giá trị đích đo được trước khi viết gameplay.

## 2. Giai đoạn và cổng

| Giai đoạn | Tài liệu phải có | Xong khi (đo được) |
|---|---|---|
| concept | `design/README.md` mức one-pager (ý tưởng, core loop, cảm giác, phạm vi, **Not doing**), `features.json`, `ideas.md` | người dùng duyệt README |
| prototype | như trên | core loop chơi được (có thể chỉ dùng hình khối); người dùng chơi và chọn **Tiếp / Đổi hướng / Bỏ**. Đổi hướng 3 lần trên cùng một ý tưởng thì phải hỏi thẳng có nên bỏ không |
| vertical-slice | các file lĩnh vực ở §7 mà game có (lĩnh vực nhỏ gộp theo R3), `architecture.md` có Folder map đã duyệt và cây đã được tạo (`common.md` §3b), tier accessibility đã chốt | mọi feature `mandatory` có phase từ `vertical-slice` trở về trước là `pass` hoặc `dropped` + 1 màn chơi hoàn chỉnh + save/load chạy được nếu game giữ tiến độ; người mới chơi hiểu cần làm gì trong 2 phút đầu mà không cần ai giải thích |
| alpha | `architecture.md` đã rà lại | mọi feature có phase từ `alpha` trở về trước là `pass` hoặc `dropped`; mọi màn đã làm đều có trong mục Screens của README (không có màn "chỉ có trong code") |
| beta | danh sách cắt và polish (`common.md` §6) | chơi được từ đầu đến cuối; ≥3 buổi chơi thử có ghi chép (người mới, giữa game, độ khó); không còn bug Blocker/Critical; không có chỗ nào quá nửa số người chơi bị kẹt mà không biết vì sao; đã rà cân bằng: không còn chiến lược thống trị, và đường cong độ khó đã được đối chiếu lệch giữa các hệ thống (cách rà, nếu có skill `game-feel`: `references/balance.md` §3–§4); ngân sách thời gian mỗi khung đã ghi ở `architecture.md` › Decisions và đã đo trên máy đích |
| release | | mọi feature là `pass` hoặc `dropped`; checklist §8 đạt |

Prototype được phép thiếu menu và settings. Code prototype có thể bỏ đi; bước sang vertical slice thì viết lại theo `architecture.md`.

## 3. Màn hình theo điều kiện

Đưa vào `features.json` ngay từ concept với `phase: vertical-slice` (trừ ghi chú khác) và `mandatory: true` khi điều kiện đúng.

| id | Màn | Bắt buộc khi |
|---|---|---|
| `shell-first-launch` | Lần chạy đầu: ngôn ngữ, âm lượng (thêm cỡ chữ, phụ đề khi tier Standard) | game có chữ hoặc âm thanh |
| `shell-title` | Title / Main menu | luôn luôn |
| `shell-settings` | Settings dùng chung | luôn luôn |
| `shell-pause` | Pause / menu trong game | có gameplay trên màn hình |
| `shell-hud` | HUD | có gameplay trên màn hình |
| `save-new-continue` | New Game / Continue / Load | tiến độ được giữ giữa các lần chơi |
| `shell-tutorial` | Hướng dẫn chơi | có cơ chế cần học (`phase: alpha`) |
| `shell-gameover` | Game over / Restart | thua là hết |
| `shell-restart` | Restart / Reset (không có game over) | thua mềm hoặc không có thua |
| `shell-results` | Results / Victory | game có kết thúc |
| `shell-credits` | Credits | luôn luôn (`phase: release`) |
| `shell-quit` | Quit có xác nhận | PC/desktop (trên trình duyệt không cần) |
| `shell-mute` | Tắt tiếng nhanh | có âm thanh |
| `web-tab-pause` | Tự pause khi chuyển tab / thu nhỏ | trình duyệt + chơi thời gian thực, không phải trận qua mạng (xem §6) |
| `web-save-export` | Xuất / nhập file save | trình duyệt + chỉ lưu trên máy (`phase: alpha`, xem §6) |
| `shell-entry-choice` | Màn chào mừng: giới thiệu ngắn + chọn **chơi khách** hay **đăng nhập / đăng ký** | có tài khoản, kể cả khi cho chơi khách (`phase: alpha`) |
| `guest-upgrade` | Khách lưu tiến độ bằng cách tạo tài khoản; nút luôn thấy trong game | có chơi khách và có tài khoản (`phase: alpha`) |

**Nhiều người chơi** (mức session trở lên, §1). Các mục dưới đây bắt buộc khi game có phòng/trận; mục đánh dấu `(async)` bắt buộc từ mức async và có `phase: alpha`. Phòng là core loop thì đăng ký và đăng nhập về `vertical-slice` theo luật phụ thuộc ở `common.md` §4.

| id | Màn / luồng | Bắt buộc khi |
|---|---|---|
| `mp-room-create` | Tạo phòng: đặt tên, luật/thời lượng/điều kiện thắng, số người tối đa, riêng tư hay công khai; nhận mã/link mời | có phòng |
| `mp-room-join` | Vào phòng bằng mã hoặc link; báo rõ lý do bị từ chối (đầy, đã bắt đầu, sai mã, cần duyệt, chưa đăng nhập) | có phòng |
| `mp-room-members` | Chủ phòng quản lý thành viên: duyệt/từ chối yêu cầu vào, kick (có xác nhận), chặn vào lại, chuyển quyền chủ phòng; thành viên thấy danh sách và trạng thái (sẵn sàng, đang chơi, mất kết nối) | có phòng do người chơi tạo |
| `mp-room-lobby` | Sảnh chờ: sẵn sàng/bỏ sẵn sàng, chủ phòng bắt đầu, đổi cài đặt trước khi bắt đầu, đếm ngược | có phòng |
| `mp-room-leave` | Rời phòng có xác nhận; chủ phòng rời thì chuyển quyền hoặc đóng phòng; đóng phòng báo cho mọi người | có phòng |
| `mp-reconnect` | Mất kết nối / đóng tab rồi quay lại vào đúng phòng và trạng thái; quy tắc AFK ghi rõ | có phòng |
| `mp-room-results` | Kết thúc phòng: kết quả từng người/nhóm, chơi lại (rematch), quay về danh sách phòng | có phòng có kết thúc |
| `mp-room-list` | Phòng của tôi: đang chơi, đã kết thúc, lịch sử | có phòng |
| `mp-leaderboard` | Bảng xếp hạng `(async)`: do server tính, chống gian lận, quy tắc hiển thị tên | có bảng xếp hạng |
| `mp-report` | Báo cáo người chơi / tên phòng xấu, kiểm duyệt `(async)` | người chơi thấy tên hoặc nội dung của nhau |

## 4. Quy tắc từng màn

- **Lần chạy đầu:** hiện trước main menu và trước cutscene; thứ tự mở lần đầu là lần chạy đầu → màn chào mừng (nếu có tài khoản) → Title. Lần sau dùng giá trị đã lưu. Mục ngôn ngữ ghi tên ngôn ngữ bằng chính ngôn ngữ đó ("Tiếng Việt", "English").
- **Title / Main menu:**
  - tên game, **một** hành động chính, tối đa 6 mục, số phiên bản đặt kín đáo;
  - chưa có save: nút chính là New Game, **ẩn hẳn Continue** (không chỉ làm mờ);
  - đã có save: Continue đứng đầu và ghi rõ tiếp tục từ đâu (chương/màn, thời gian chơi);
  - không đặt modal tin tức chắn trước nút Play; mở ra là có mục được chọn sẵn.
- **Settings:**
  - **một màn duy nhất**, mở được từ main menu và từ pause, nội dung giống nhau ở cả hai nơi;
  - nhóm Gameplay (độ khó) · Hiển thị (độ phân giải/fullscreen, rung màn hình bật/tắt, giảm chuyển động) · Âm thanh (nhạc, hiệu ứng, môi trường, lời thoại, UI chỉnh riêng) · Điều khiển · Accessibility · Ngôn ngữ; các mục của tier Standard (danh sách ở `common.md` §6; cỡ chữ chỉnh được đến 200%) chỉ bắt buộc khi đã chốt Standard;
  - thay đổi có hiệu lực ngay và tự lưu, không có nút Lưu riêng.
- **Pause / menu trong game:** mở được trong lúc chơi ở mọi game; chơi thời gian thực thì dừng đồng hồ game, trận qua mạng thì không dừng trận mà chỉ mở menu. Resume là hành động chính; có Settings, Restart, Quit to Title. Quit to Title có xác nhận và mặc định chọn phương án an toàn. Pause được cả trong cutscene.
- **HUD:** chỉ hiện thông tin cần cho lúc đang chơi. **Không đặt nút hay thanh trượt cài đặt trên màn chơi**; chỉ có một nút hoặc phím mở Pause. Chữ trên HUD đọc được trên nền sáng nhất của game.
- **Tutorial:** dạy bằng cách cho làm thử; xem lại được bất cứ lúc nào mà không mất tiến độ. Một màn hình tĩnh liệt kê phím không được tính là tutorial.
- **Game over / Results:** có Retry, Continue (nếu có save) và Quit to Title. Results cho thấy người chơi đã đạt được gì.
- **Luồng màn hình:** một state machine có bảng chuyển trạng thái viết rõ trong `shell-ui.md` (trạng thái · sự kiện · sang trạng thái nào), ví dụ `title --New Game--> play --Esc--> pause --Settings--> settings --Back--> pause`. Mọi màn mới phải có dòng trong bảng (CCGS `rules/gameplay-code.md`: state machine có bảng chuyển trạng thái tường minh).
- **Đăng nhập / chơi khách:**
  - màn chào mừng hiện ở lần mở đầu và khi chưa có lượt chơi; người đã có lượt khách vẫn thấy lối đăng nhập/đăng ký (ở menu và trong game);
  - nút đăng nhập/đăng ký không bao giờ bị ẩn im lặng: dịch vụ đăng nhập chưa cấu hình thì hiện thông báo lý do, không `return null`;
  - đăng ký và đăng nhập có tên gọi rõ; nếu một luồng (mã email) kiêm cả hai thì ghi rõ trên nút;
  - khách tạo tài khoản thì giữ tiến độ; xung đột với tiến độ tài khoản sẵn có thì hỏi, không xóa âm thầm.
- **Phòng chơi:** mọi thao tác của chủ phòng (duyệt, kick, chặn, chuyển quyền, bắt đầu, đóng) kiểm quyền ở server; chuyển ngày/lượt và ghi kết quả phải idempotent khi nhiều người gửi cùng lúc; smoke test chạy với ít nhất 2 trình duyệt (chủ phòng + thành viên): tạo → vào → duyệt → bắt đầu → chơi 1 lượt → kick/rời → kết quả.
- **Điều hướng:** Back/Esc ở màn con thì về màn cha; Esc trong lúc chơi mở Pause, không thoát game. Dùng được hoàn toàn bằng bàn phím (và tay cầm nếu hỗ trợ).

## 5. Quyết định về save (khi game giữ tiến độ; ghi vào `architecture.md` › Data storage trước khi viết code save)

1. **Lưu ở đâu:** trên máy (localStorage/IndexedDB với game web) / server (cần tài khoản → `webapp.md` §3) / cả hai (ghi rõ bên nào thắng khi xung đột).
2. **Mô hình:**
   - có cả autosave lẫn save thủ công; chỉ có checkpoint là chưa đủ;
   - autosave ở slot riêng, **không bao giờ ghi đè save thủ công**, và ngược lại;
   - tải lại được ít nhất 3 trạng thái trước;
   - ghi đè save thủ công thì cảnh báo là không hoàn tác được.
   - ngoại lệ: game một phiên ngắn, hoặc game cố ý không cho tải lại (permadeath), thì một slot autosave là đủ; ghi lý do vào Decisions.
3. **Kỹ thuật và bảo mật:**
   - **save chỉ là dữ liệu thuần (JSON envelope `format`, `version`, `data`)**, có cách nâng cấp từ bản cũ; tuyệt đối không lưu hoặc nạp lại bằng định dạng có thể thực thi code/khởi tạo object (như `.tres`, `str_to_var`, `ConfigFile.parse` trong Godot);
   - ghi ra bản tạm (`.tmp` / `.bak`), xong mới thay bản chính;
   - mỗi slot lưu kèm ngày giờ, thời gian chơi và vị trí;
   - không chỉ lưu lúc thoát (game có thể sập trước đó);
   - không autosave lúc khởi động khi chưa nạp dữ liệu thật;
   - save hỏng hoặc sai checksum toàn vẹn thì báo lỗi và cho chọn bản khác, game không được sập;
   - không lưu token/mật khẩu đăng nhập trong file save tiến độ; settings lưu tách khỏi save tiến độ.
4. **Kiểm:** smoke test có bước save → tải lại trang → Continue → trạng thái khớp.

## 6. Game chạy trên trình duyệt

- **Âm thanh bị chặn cho tới lần tương tác đầu:** trình duyệt chặn phát âm thanh do script khởi động trên tab chưa có cú bấm, chạm hay nhấn phím nào. Vì vậy:
  - màn Title có nút "Bấm để bắt đầu", và cú bấm đó dùng để bật âm thanh (Web Audio / `play()`);
  - âm thanh không bật được thì game vẫn chạy và hiện biểu tượng tắt tiếng, không báo lỗi.
- **Chuyển tab hoặc thu nhỏ cửa sổ:** tab ở nền gần như không nhận `requestAnimationFrame`, còn bộ đếm thời gian bị bóp chậm. Do đó:
  - nghe sự kiện `visibilitychange`: khi trang bị ẩn thì tự mở Pause và tắt âm; quay lại thì **dừng ở Pause chờ người chơi bấm Resume**, không tự chạy tiếp;
  - logic game chạy theo bước cố định (fixed step), không tính theo đồng hồ thật, để không "nhảy cóc" sau khi tab bị ẩn.
  - trận qua mạng không pause được: chỉ tắt âm, việc quay lại xử lý theo `mp-reconnect`.
- **Lưu trên máy không chắc chắn:**
  - dữ liệu lưu riêng theo origin (domain + cổng), nên đổi nơi host (localhost, itch.io, domain riêng) là mất save cũ;
  - localStorage khoảng 5 MiB mỗi origin; vượt thì trình duyệt ném lỗi `QuotaExceededError`, phải bắt lỗi và báo người chơi;
  - dữ liệu mặc định ở chế độ "best-effort", trình duyệt có thể xóa. Safari xóa dữ liệu do script tạo nếu trang không có tương tác nào trong 7 ngày;
  - cách giảm rủi ro: gọi `navigator.storage.persist()`; có nút **Xuất / Nhập save** ra file; save quan trọng hoặc chơi lâu dài thì lưu trên server.
- **Nhúng trong iframe (itch.io…):** iframe cần `allow="autoplay"` để phát âm thanh (MDN). Có nút toàn màn hình; fullscreen chỉ bật được khi người chơi bấm (thực hành phổ biến, chưa đối chiếu nguồn chính thức).
- **Bàn phím** (thực hành phổ biến, chưa có nguồn chính thức): phím mũi tên và Space không được làm cuộn trang khi đang chơi; game phải có focus thì mới nhận phím (bấm vào khung game, hoặc Title nhắc người chơi bấm).
- **Kích thước:** khung game co giãn theo cửa sổ và giữ đúng tỉ lệ; thử ở ít nhất 2 kích thước cửa sổ. Hỗ trợ điện thoại thì cần thêm điều khiển cảm ứng và thử cả xoay ngang lẫn dọc.
- **Lưu ý riêng cho Godot 4 Web:** mặc định xuất bằng renderer Compatibility và chế độ single-threaded (chạy multi-thread đòi hỏi server trả header COOP `same-origin` + COEP `require-corp` qua HTTPS; project C# không export được Web). Nếu nối mạng trực tuyến trên trang HTTPS, bắt buộc dùng WebSocket bảo mật (`wss://`).

## 7. File lĩnh vực mặc định (áp R2–R5 ở `common.md`)

| File | Chứa | Tạo khi |
|---|---|---|
| `shell-ui.md` | lần chạy đầu, menu, settings, pause, HUD, tutorial, accessibility, ngôn ngữ | luôn luôn |
| `gameplay.md` | core loop, điều khiển, quy tắc, camera, độ khó; **bảng đòn bẩy**: mỗi núm chỉnh được một dòng gồm khóa trong file số liệu · khoảng an toàn · dưới và trên ngưỡng thì hỏng vì sao | luôn luôn |
| `progression-save.md` | cấp độ, mở khóa, tiền tệ, cửa hàng, save/load; **bảng nguồn và bể chứa**: mỗi tài nguyên ghi chỗ sinh ra, chỗ tiêu đi và tỷ lệ đích giữa hai bên | có tiến độ hoặc kinh tế |
| `world-levels.md` | bản đồ, vùng; bảng danh sách màn chơi + mỗi màn một mục | có nhiều màn hoặc bản đồ |
| `art-audio.md` | phong cách đồ họa, bảng màu, phong cách UI, hoạt ảnh, âm thanh, nhạc | luôn luôn |
| `combat.md` | chiến đấu, kỹ năng, kẻ địch theo vai trò | có chiến đấu |
| `characters.md` | nhân vật, pet, NPC, quái: bảng tổng + mỗi thực thể một mục | có từ 3 nhân vật trở lên |
| `story.md` | cốt truyện, thoại, lore | có cốt truyện |

Hai bảng trên không chép giá trị: giá trị nằm ở file số liệu (`common.md` R6). Cách đặt và cách kiểm, nếu có skill `game-feel`: `references/balance.md` §1 và §5.

## 8. Checklist phát hành

- [ ] Chơi được từ đầu đến cuối; save/load đúng ở mọi trạng thái (nếu giữ tiến độ); tutorial đã thử với người mới (nếu có)
- [ ] Edge case: hết dung lượng lưu, mất mạng (nếu cần mạng), chuyển tab rồi quay lại, đổi kích thước cửa sổ
- [ ] Game trình duyệt: đã thử trên Chrome, Firefox và Safari (hoặc ghi rõ trình duyệt nào chưa thử); đã thử ở đúng nơi sẽ host (origin thật); âm thanh bật sau cú bấm đầu
- [ ] Accessibility đạt đủ các mục của tier đã chốt (`common.md` §6)
- [ ] Mọi chữ hiển thị nằm trong file ngôn ngữ, không viết cứng trong code
- [ ] Không còn giá trị debug/test, phím gian lận, log thừa
- [ ] Credits đủ; có ghi nguồn cho asset bên thứ ba; privacy policy nếu có thu dữ liệu
- [ ] Không còn bug Blocker/Critical; smoke test đạt trên bản phát hành
- [ ] Số phiên bản trong menu khớp với bản phát hành
- [ ] Phát hành trên itch.io: dung lượng bản build trong giới hạn upload; trang có ảnh bìa, ảnh chụp, mô tả, tag; tag độ tuổi và nội dung khai trung thực; đã quyết bản chơi trên trình duyệt hay bản tải về và đã thử bản đó (CCGS `certification-itch.md`)
- [ ] Bản PC / Steam (bỏ qua nếu không phát hành trên PC/Steam), theo CCGS `certification-steam.md`, `release-platform-requirements.md`: cấu hình tối thiểu và đề nghị đã kiểm thực tế; bàn phím+chuột và tay cầm (Xbox, PlayStation, Steam Deck) hoạt động đủ; thử nhiều tỷ lệ màn hình (1080p, 1440p, ultrawide) và chế độ Windowed/Borderless/Fullscreen; Steamworks SDK, Achievements, Cloud Save hoạt động (nếu dùng); depot cài và chạy sạch trên một tài khoản mới; game tự pause khi mở Steam Overlay (trừ trận qua mạng)
- [ ] Bản điện thoại (bỏ qua nếu không phát hành trên điện thoại), theo CCGS `release-checklist`, `launch-checklist`, SL `godot-performance-export`: đã thử điều khiển cảm ứng ở nhiều cỡ màn hình; áp đúng safe area (đặc biệt Android 15+ / SDK 36 vẽ edge-to-edge); xoay ngang và dọc; hành vi khi chuyển ra nền rồi quay lại, và khi hệ thống tắt app; đầy bộ nhớ lưu; mất mạng (nếu cần mạng); quyền thiết bị xin đúng lúc và có đường đi khi bị từ chối; dung lượng app trong giới hạn cửa hàng; mua trong app đã thử; keystore/credential chỉ đặt qua biến môi trường (không commit vào config); ghi chú quyền riêng tư đã khai. Pin và nóng máy phải đo trên máy thật (cách đo, nếu có skill `game-feel`: `references/numbers.md` §5) — chưa đo trên máy thật thì ghi là chưa kiểm, không ghi đạt
