# Tài sản 3D và hợp đồng xuất Blender MCP

> Chỉ đọc file này khi dự án là game 3D/2.5D hoặc dùng Blender MCP tạo model, rig, hoạt cảnh.

## Mục lục
1. Hợp đồng trục, tỷ lệ và pivot (Blender → Engine)
2. Preset xuất theo stack nhẹ (Godot 4 và Web/Three.js)
3. Hợp đồng Rig, UV/Bake và Collision
4. Cổng kiểm Asset Audit (chế độ `check`)

## 1. Hợp đồng trục, tỷ lệ và pivot (Blender → Engine)

- **Hệ đơn vị và hướng chuẩn:** làm việc trong Blender bằng **mét**, trục **Z-up**, mặt trước nhân vật/prop quay về **-Y**, giữ `scene.unit_settings.scale_length = 1.0`. Khi xuất glTF/GLB (`export_yup`), trục tự chuyển thành Y-up; trong Godot, mặt trước quy ước là **+Z** (`Vector3.MODEL_FRONT`).
- **Apply Scale trước khi xuất:** mọi mesh và armature phải có `scale = (1, 1, 1)` đã bake vào dữ liệu (`Transform > Apply Scale`), không để transform tỷ lệ nằm trên node vì khi vào engine rất dễ sai lệch 100× hoặc 0,01× hoặc lệch collision.
- **Đặt pivot tại tâm đáy (`Z = 0`):** prop, cây, nhân vật đứng đất phải có origin tại tâm đáy (`min_z = 0`, tâm X/Y ở 0) để đặt lên sàn không bị chìm nửa thân.
- **Cảnh giác model từ AI generator (Tripo, Meshy, Hitem3D):** file sinh tự động thường ở unit-box bất kỳ, pivot ở tâm khối, bật double-sided, `metallic = 1.0`, texture 4K (19,6 MB lossless → 2,8 MB S3TC khi hạ 2048), và 15k–1M tam giác. Bắt buộc chuẩn hóa qua **manifest** (chiều cao thực theo mét, đặt đáy về `Z = 0`, retopo về ngân sách tam giác đã chốt trước khi đưa vào game; 6k–10k cho một nhân vật là mức tham khảo).

## 2. Preset xuất theo stack nhẹ

| Đích | Định dạng & cài đặt bắt buộc | Lưu ý phía Engine |
|---|---|---|
| **Godot 4** (PC/Steam/Mobile/Web) | `.glb` tiêu chuẩn, giữ PBR maps, chỉ xuất xương deform (`export_def_bones = true`), không thêm leaf bone, không bật nén Draco hay meshopt | Bật Generate LODs khi import nếu cần; giữ toàn bộ map Base Color, Metallic, Roughness, Normal, Emission trong 1 file GLB |
| **Web / Three.js / WebGPU** | `.glb` + `meshopt` / WebP texture (giảm dung lượng tải) | Engine phía client bắt buộc gắn `MeshoptDecoder`; **không dùng preset này cho Godot** |

- **Luôn kiểm `extensions_required` của file `.glb`:** nếu file đòi extension (`EXT_meshopt_compression`, `KHR_draco_mesh_compression`...) mà loader không hỗ trợ, engine sẽ từ chối tải. Importer có sẵn của Godot 4 từ chối file đòi `KHR_draco_mesh_compression`.
- **Tên file theo quy ước engine:** mọi file trong `assets/` theo quy ước tên đã chốt trong `architecture.md` (Godot: `snake_case`, `common.md` S7). Xuất sang `.pck` của Godot phân biệt hoa/thường: sai chữ hoa có thể chạy trên Windows/macOS nhưng **lỗi không tìm thấy file khi build**.

## 3. Hợp đồng Rig, UV/Bake và Collision

- **Rig nhân vật nhẹ cho game:**
  - Tối đa **4 bone influences trên mỗi vertex**; dọn trọng số gần 0 trước khi xuất.
  - Chỉ **1 root bone** ở gốc hệ phân cấp deform; không thêm leaf bone để không sinh xương thừa làm hỏng retarget.
  - Bỏ các tính năng chỉ Blender hiểu (`Preserve Volume`, `Corrective Smooth`, `B-bone`): chúng không qua glTF/FBX.
  - Đặt tên Action rõ ràng (`idle`, `walk-loop`, `run-loop`, `attack_01`); thêm hậu tố `-loop` cho chu kỳ lặp khi xuất sang Godot (đây là hậu tố import của Godot, không thuộc quy ước tên). Nếu dùng một-shot clip, biết rằng glTF đệm tất cả xương vào mọi clip → phía engine phải dùng **bone filter** cho layer.
- **UV, Normal Map & Texture:**
  - Mọi **cạnh sắc (hard edge) phải là UV seam**, nếu không normal map sẽ bị đường nứt tối dọc cạnh.
  - Normal map chuẩn **OpenGL** (+Y) cho Blender, Godot và glTF.
  - Padding giữa các đảo UV: tối thiểu `res / 128` (16 px ở bản 2048×2048), lề biên ít nhất nửa khoảng đó.
  - Mật độ texel tham khảo theo góc máy: top-down `2,56 px/cm` · góc nhìn thứ ba `5,12 px/cm` · góc nhìn thứ nhất `10,24 px/cm`; tối ưu mobile/web ưu tiên texture ≤ 2048 px (prop nhỏ 512–1024 px).
- **Collision hậu tố Godot trong Blender:**
  - `-colonly`: trimesh collider — **chỉ dùng cho kiến trúc/màn chơi tĩnh**, không dùng cho vật thể động.
  - `-convcolonly`: convex hull (khuyến nghị giữ ≤ 64 đỉnh) hoặc box collider — dùng cho prop và vật va chạm đơn giản.
  - `-noimp`: lưới tham chiếu, bỏ qua khi import.

## 4. Cổng kiểm Asset Audit (chế độ `check`)

**Exporter báo `FINISHED` không phải là bằng chứng đã xong.** Một file `.glb` chỉ tính là đạt cổng khi vượt qua đủ 4 kiểm tra sau:

1. **Kiểm tra nhị phân `.glb` bằng máy (`scripts/check_glb.py`):**
   - Chạy `python <thư mục skill>/scripts/check_glb.py <file.glb> --target godot --max-tris <ngân sách> --max-bones <số xương>`.
   - Xác nhận: `ok` là true (script tự chặn extension nén không hợp đích, vượt ngân sách, ảnh tham chiếu ngoài, node có scale khác 1); `bbox_m` khớp chiều cao thật (ví dụ nhân vật ~1,7–1,8 m); `min_y` bằng 0 với vật đứng đất. Script không kiểm số influence mỗi vertex và cỡ texture: hai mục đó kiểm ở bước 2.
2. **Round-trip / Import kiểm trong engine:**
   - Mở thử trong scene kiểm hoặc log post-import: node nhập ở scale `(1, 1, 1)`, đáy đứng ở `y = 0`, đủ map PBR (không mất Metallic/Roughness), animation clip phát được.
3. **Kiểm tồn kho, mồ côi & thiếu file (CCGS `asset-audit`):**
   - **Tài sản thiếu (`Missing`):** code/scene trỏ tới đường dẫn nhưng file không tồn tại → **LỖI CHẶN (`NON-COMPLIANT`)**.
   - **Tài sản vượt ngân sách dung lượng/tam giác:** → **LỖI CHẶN (`NON-COMPLIANT`)**.
   - **Tài sản mồ côi (`Orphaned`)** hoặc sai chuẩn đặt tên: cảnh báo (`WARNINGS`), chỉ xóa sau khi người dùng xác nhận.
4. **Luật chống xanh giả (`NOT ASSESSED`):**
   - Nếu dự án chưa chốt ngân sách tam giác/texture hoặc chưa có asset thật trong `assets/`, mục kiểm đó ghi `NOT ASSESSED`, không ghi đạt hay "0 lỗi" (thứ tự chấm: `common.md` §4).
