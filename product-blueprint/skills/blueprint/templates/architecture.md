# Architecture: <Tên sản phẩm>

Trạng thái: Nháp · Cập nhật: YYYY-MM-DD · Liên quan: design/README.md

## Mục lục
Stack and commands · Folder map · Core · Modules · Data flow · Data storage · Backend & Network contract · 3D Asset & Export contract · Decisions

## Stack and commands
- Ngôn ngữ / framework: <...>
- Chạy: `<lệnh>` · Test: `<lệnh>` · Build: `<lệnh>`

## Folder map
Theo: <tên framework/engine và bố cục chính thức của nó, hoặc "cây mặc định của blueprint"> · Quy ước tên: <theo engine; mặc định kebab-case> · Duyệt: <ngày, người dùng>

```
<cây thư mục, mỗi thư mục một dòng mục đích>
design/            thiết kế sản phẩm; evidence/ chứa báo cáo check, ảnh chụp, mã băm
data/              số liệu chỉnh được (tuning.json)
assets/            images/ models/ audio/ fonts/ + CREDITS.md
src/core/          dịch vụ có trạng thái, dùng chung
src/modules/<id>/  mỗi module một thư mục, mọi file của module nằm trong đó
src/shared/        component/hàm không giữ trạng thái, ≥2 module dùng
tests/             unit/ integration/
prototypes/<name>/ prototype, tách khỏi code thật
```

Thêm thư mục cấp một hoặc module mới: sửa cây này trước rồi mới tạo; thư mục cấp một mới cần người dùng đồng ý.

## Core
Tiêu chí: thứ mà từ hai module trở lên cùng phụ thuộc, hoặc mang trạng thái toàn cục.

| Dịch vụ | Trách nhiệm | Ai dùng |
|---|---|---|
| settings | đọc/ghi thiết lập, phát sự kiện khi đổi | mọi màn |
| save | lưu/tải tiến độ, phiên bản dữ liệu | <...> |

## Modules
Quy tắc: module chỉ phụ thuộc core, không import module khác; trao đổi qua sự kiện hoặc interface của core.

| Module | Màn / feature (id) | Phụ thuộc core |
|---|---|---|

## Data flow
<Dữ liệu đi từ đâu tới đâu: input → state → hiển thị → lưu.>

## Data storage
<Lưu ở đâu, định dạng (JSON thuần, không chạy code), số phiên bản, cách nâng cấp dữ liệu cũ; settings tách khỏi tiến độ.>

## Backend & Network contract
*(Bỏ qua nếu sản phẩm offline 100%; bắt buộc khi có tài khoản, bảng xếp hạng, cloud save hoặc multiplayer)*
- Quyền tác giả dữ liệu: state quan trọng (máu, tiền, điểm, kết quả, xếp hạng) do server quyết định; client chỉ gửi yêu cầu/input.
- Đồng bộ & xung đột save: chính sách giải quyết xung đột giữa bản trên máy và server (chọn bản mới hơn hay hỏi người chơi).
- Giao thức & bảo vệ: version hóa API/message; rate-limit và kiểm tra kích thước/miền giá trị đầu vào ở server; kiểm sender id trước mọi `await`; không giữ secret hoặc logic chống gian lận ở client.

## 3D Asset & Export contract
*(Bỏ qua nếu không có 3D; điền khi dùng 3D / Blender MCP, theo `references/assets-3d.md` của skill blueprint)*
- Định dạng & preset: `.glb` (Godot 4 không nén Draco hay meshopt / Web+Three.js có meshopt).
- Quy ước gốc: đơn vị mét, Z-up trong Blender, mặt trước `-Y`, pivot ở tâm đáy `Z=0`, apply scale `(1,1,1)`.
- Ngân sách: <tối đa tam giác nhân vật/prop, độ phân giải texture tối đa>.

## Decisions
| # | Ngày | Bối cảnh | Chọn | Bỏ và vì sao |
|---|---|---|---|---|
