# Quy tắc chung (game và web/app)

## Mục lục
1. Bộ file trong dự án
2. architecture.md: core và module
3. features.json
4. ideas.md
5. Chất lượng chung
6. Ngôn ngữ giao diện

## 1. Bộ file trong dự án

Dự án đã có quy định cấu trúc thư mục (ví dụ `PROJECT_MAP.md`) thì đặt file theo quy định đó. Không có thì dùng đường dẫn mặc định dưới đây. Skill này không quy định cách chia hay độ dài file.

| File (mặc định) | Trả lời câu hỏi | Ai sửa |
|---|---|---|
| `design/README.md` | Làm cái gì, cho ai, phạm vi, Not doing / No-gos, danh sách màn hình, chỉ mục | skill đề xuất, người dùng duyệt |
| `design/<domain>.md` | Chi tiết từng lĩnh vực (`game.md` §7, `webapp.md` §6) | như trên |
| `design/features.json` | Danh sách tính năng, tiêu chí xong, trạng thái | skill tạo; trạng thái `pass` chỉ đổi khi có bằng chứng |
| `design/architecture.md` | Xây bằng cách nào: stack, core/module, luồng dữ liệu, quyết định kỹ thuật | skill đề xuất, người dùng duyệt |
| `refs/ideas.md` | Ý tưởng chưa được chọn | skill ghi khi người dùng nêu ý tưởng |
| `refs/evidence/` | Báo cáo check, ảnh chụp, file mã băm, nhật ký và bản ghi do skill khác ghi | skill và người làm |

ID tính năng viết tiếng Anh, `kebab-case`; văn xuôi viết tiếng Việt. Tiêu đề `##` của các file trong bộ giữ ổn định để chỉ mục và báo cáo trỏ tới được.

**Viết tắt nguồn** trong các file tham chiếu: CCGS = Claude-Code-Game-Studios; SL = scenario-labs/skills.

## 2. architecture.md: core và module

Bắt buộc có trước khi viết code thật: game là trước **vertical slice**, web/app là trước **beta**. Không cần ở prototype/alpha, vì code giai đoạn đó có thể bị bỏ.

Các mục, tên theo template: Stack and commands · Core · Modules · Data flow · Data storage · Backend & Network contract (khi có tài khoản, bảng xếp hạng, cloud save hoặc nhiều người chơi qua mạng) · 3D Asset & Export contract (khi có 3D) · Decisions.

**Tiêu chí phân loại** (ghi vào file để AI không đẩy mọi thứ vào core):
- **Core** là thứ mà từ hai module trở lên cùng phụ thuộc, hoặc mang trạng thái toàn cục:
  - game: vòng lặp/clock, quản lý màn hình (state machine), input, **settings store**, **save service**, âm thanh, i18n, kênh sự kiện;
  - web/app: xác thực/phiên, phân quyền, truy cập dữ liệu, cấu hình, i18n, xử lý lỗi, thông báo.
- **Module** là một tính năng hoặc một màn hình. Module chỉ phụ thuộc vào core, **không import module khác**; muốn trao đổi thì qua sự kiện hoặc một interface do core cung cấp.
- Màn nào cần đọc/ghi thiết lập thì gọi settings store; màn nào cần lưu thì gọi save service. Không màn nào tự làm settings hay save riêng.
- **UI chỉ hiển thị:** UI không giữ và không trực tiếp sửa trạng thái game hay dữ liệu; muốn đổi gì thì gửi lệnh hoặc sự kiện. Logic không tham chiếu trực tiếp tới UI.
- Hiệu ứng chuyển động bỏ qua được và tôn trọng thiết lập giảm chuyển động. Mọi màn đã thử ở kích thước nhỏ nhất và lớn nhất được hỗ trợ (CCGS `rules/ui-code.md`).
- **Godot 4** (SL `scenario-godot-architecture`): không quét thư mục lúc runtime (file trong `.pck` export chuyển thành `*.tres.remap` và phân biệt hoa/thường), hãy dùng Resource catalog dựng sẵn; tránh chuỗi `preload()` nối từ menu → cutscene → level làm giữ toàn bộ RAM, chỉ `preload` mảnh nhỏ và `load()` màn chơi theo nhu cầu.

**Rà lại một lần sau vertical slice:** ranh giới thật chỉ lộ ra khi đã làm. Ghi thay đổi vào mục Decisions.

**Decisions:** mỗi quyết định ghi Ngày · Bối cảnh · Chọn gì · Bỏ gì và vì sao. Không xóa quyết định cũ; nếu thay thì ghi "thay bằng #n".

## 3. features.json

Mảng các đối tượng:
```json
{ "id": "shell-settings", "title": "Màn Settings dùng chung", "area": "shell-ui.md",
  "phase": "vertical-slice", "mandatory": true,
  "acceptance": ["mở được từ main menu và pause, cùng một màn", "đổi âm lượng có hiệu lực ngay và còn sau khi tải lại"],
  "status": "todo", "evidence": "" }
```
- `phase`: game dùng `concept | prototype | vertical-slice | alpha | beta | release`; web/app dùng `discovery | alpha | beta | live`. Một sản phẩm chỉ dùng một bộ, ghi ở README › Giai đoạn hiện tại. Game có tài khoản dùng bộ của game; các mục lấy từ `webapp.md` §3 đổi phase: `beta` → `alpha`, `live` → `release`.
- **Phụ thuộc:** mục A cần mục B mới chạy được thì B không được có phase muộn hơn A; kéo B về phase của A. Ví dụ: game lấy phòng chơi làm core loop thì `auth-signup` và `auth-login` về `vertical-slice`.
- `status`: `todo | doing | pass | dropped`.
- **`pass` chỉ khi có bằng chứng** trong `evidence`: lệnh test và kết quả, đường dẫn ảnh chụp, hoặc "người dùng đã chơi/dùng thử và xác nhận ngày …". Thay đổi giao diện phải có ảnh chụp hoặc người dùng xác nhận đã nhìn thấy.
- **Bằng chứng có thể cũ hơn code.** Lúc chụp ảnh, ghi mã băm của các file đã đổi vào `refs/evidence/stamp.txt`. Lần rà sau, so lại: file đã đổi, đã mất, hoặc không có mã băm thì ảnh có thể lỗi thời — ghi điều đó vào báo cáo, không im lặng dùng lại ảnh cũ (CCGS `dev-story`, `test-evidence-review`).
- **Không điền hộ.** Kết quả mà chỉ người dùng mới biết (đã chơi thử, thấy màn nào, cảm giác thế nào) thì để trống chờ họ trả lời, không suy ra từ code. Người dùng nói "có" cho một mục giao diện mà không còn ảnh trên đĩa thì đó là lời khẳng định, không phải bằng chứng.
- **Thứ tự chấm:** lỗi đã biết xét trước (còn Blocker/Critical thì không mục nào `pass`), rồi mới xét bằng chứng từng mục. Mục chưa kiểm được xếp **trên** `pass` và **dưới** lỗi: không có đầu vào thì kết quả là "chưa rõ", không bao giờ mặc định thành đạt. Chạy kiểm trên dự án trống rồi báo "0 lỗi" là xanh giả (CCGS `team-qa`, `perf-profile`).
- Không xóa mục. Bỏ thì đặt `dropped` và ghi lý do vào `evidence`. Bỏ một mục `mandatory: true` cần người dùng đồng ý và phải ghi vào mục Not doing / No-gos của README.
- Acceptance viết theo dạng "xong khi…", đo được.

## 4. ideas.md

- Mỗi dòng gồm: ngày · ý tưởng · vấn đề nó giải quyết · công sức ước lượng (nhỏ / vừa / lớn) · trạng thái (mới / đã chọn → id).
- Ở mốc giai đoạn (chế độ check), skill liệt kê các ý tưởng để người dùng chọn. Ý tưởng được chọn thành feature có acceptance; ý tưởng không chọn thì giữ nguyên, không phải dọn.
- Ngoại lệ: lỗi làm hỏng một feature đang `pass` không phải ý tưởng. Đó là bug, đưa vào features của chính mục đó (đặt lại `doing`).
- Ngoại lệ thứ hai: người dùng nói rõ muốn làm ngay thì xử lý theo SKILL › Chế độ idea, bước 3.

## 5. Chất lượng chung

- **Keep (giữ nguyên):** README có mục Keep, gồm những điều người dùng thích và không được làm hỏng. Trước khi đề xuất thay đổi hay cắt bỏ, đối chiếu với Keep và Not doing / No-gos; đụng tới mục nào thì nói rõ và hỏi.
- **Cắt phạm vi trước phát hành** (ở beta, theo CCGS `cut`), đề xuất cắt theo thứ tự:
  1. mục chưa làm mà Not doing / No-gos đã loại;
  2. mục đã làm nhưng kiểm không đạt: hỏi cắt hay polish;
  3. mục chưa làm mà không gắn với vision, core loop hay mục tiêu.

  **Không bao giờ đề xuất cắt mục trong Keep.** Danh sách polish chỉ lấy từ bằng chứng (kiểm không đạt, smoke test lỗi, người dùng nêu), không tự nghĩ ra. Sản phẩm để bán thì chốt ngày phát hành và ngày đóng băng tính năng (mặc định ở mốc 70% quãng thời gian từ hôm nay tới ngày phát hành); sau ngày đóng băng chỉ sửa lỗi và polish.
- **Definition of Done của dự án** (ghi trong README): một feature chỉ `pass` khi đạt acceptance, không làm hỏng smoke test, và có bằng chứng.
- **Smoke test** sau mỗi feature:
  - game: mở → menu → New Game → vào màn → chơi 10 giây; game giữ tiến độ thì thêm save → load → so trạng thái;
  - web: mở trang chủ → thao tác chính; có tài khoản thì đăng nhập trước và đăng xuất sau.
- **Thang bug:** Blocker (không mở được hoặc không vào được luồng chính) · Critical (hỏng save, thanh toán, cơ chế chính) · Major (hỏng nhưng có cách vượt) · Minor · Trivial. Mức nghiêm trọng (severity) tách riêng với độ gấp (priority).
- **Thử với người thật:** cổng ở `game.md` §2 và `webapp.md` §2 nêu số buổi và điều kiện đạt; người dùng cho biết kết quả, skill không tự kết luận. Cách quan sát người chơi, nếu có skill `game-feel`: `references/playtest.md` §6–§7.
- **Accessibility:** chốt tier trước khi viết code thật; chưa chốt là không đạt, "Basic" cũng được tính là đã chốt. Web/app không chia tier: mức đích là WCAG 2.2 AA cho các luồng chính (`webapp.md` §7). Game:
  - Basic: chữ đọc được, không dùng màu làm dấu hiệu duy nhất, âm lượng riêng từng loại;
  - Standard: Basic + đổi phím, cỡ chữ, phụ đề, chế độ mù màu, thời gian chỉnh được.

## 6. Ngôn ngữ giao diện

Áp khi giao diện có từ 2 ngôn ngữ trở lên.

Chọn ngôn ngữ lúc chạy, theo thứ tự:
1. Người dùng đã tự chọn: dùng lựa chọn đã lưu. Không bao giờ để việc tự dò ghi đè lựa chọn này.
2. Chưa chọn: lấy danh sách ngôn ngữ ưu tiên của hệ điều hành hoặc trình duyệt, chọn ngôn ngữ đầu tiên sản phẩm hỗ trợ; khớp cả mã chính (`vi-VN` → `vi`).
3. Hệ thống không cho biết hoặc không có ngôn ngữ nào được hỗ trợ: đoán theo múi giờ của máy (`Asia/Ho_Chi_Minh` → `vi`). Bảng múi giờ → ngôn ngữ đặt trong dữ liệu, không viết cứng trong code.
4. Vẫn không xác định được: dùng ngôn ngữ gốc.

Ngôn ngữ hệ thống đứng trước múi giờ vì đó là lựa chọn người dùng đã đặt cho máy; múi giờ chỉ cho biết vị trí, không cho biết người dùng đọc tiếng gì.

- Chỉ lưu khi người dùng tự chọn (kể cả chọn ở lần chạy đầu), vào chỗ lưu settings. Kết quả tự dò không lưu, để lần sau dò lại theo máy đang dùng.
- Settings có mục đổi ngôn ngữ; tên mỗi ngôn ngữ ghi bằng chính ngôn ngữ đó ("Tiếng Việt", "English"). Đổi xong áp dụng ngay hoặc báo rõ khi nào áp dụng.
- Số, ngày, tiền và số nhiều định dạng bằng API của nền tảng theo ngôn ngữ đang dùng.
