## N3. Phần đầu trang và ô tìm đĩa của cửa hàng đĩa than

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: `justify-content`, `align-items`, `flex-wrap`, `gap`, `flex: 1` (Lesson 02, Lesson 03)

**Bối cảnh.** Cửa hàng đĩa than Vòng Quay muốn phần đầu trang gọn một hàng trên máy tính: tên cửa hàng bên trái, ba liên kết bên phải, thẳng giữa nhau; điện thoại hẹp thì điều hướng xuống dòng dưới tên cửa hàng. Ô tìm đĩa cần tận dụng hết bề ngang: nhãn đứng đầu, nút đứng cuối, ô nhập chiếm phần còn lại.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N3, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu N3, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Sửa `css/style.css`:

| Bộ chọn | Hiển thị cần có |
|---|---|
| `.site-header` | Hộp linh hoạt: hai khối ra hai mép, cùng tâm theo chiều dọc, tự xuống dòng khi hết chỗ; khoảng cách 1rem |
| Danh sách trong `.site-nav` | Ba liên kết theo hàng, cách nhau 1rem |
| `.search-form` | Hộp linh hoạt: nhãn, ô nhập, nút cùng tâm theo chiều dọc, cách nhau 0.5rem; ô nhập nhận chỗ thừa của dòng, không có bề rộng cố định |

Tệp phát: `N3.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa và `tra_loi.md` ghi bề rộng ô nhập ở 390 px và 1280 px. Đối chiếu: ở cả hai bề rộng, mép phải của nút "Tìm" trùng với mép phải của vùng nội dung biểu mẫu (phần màu xanh lam khi trỏ vào biểu mẫu trong DevTools), cuối dòng không còn khoảng trống.

**Tự kiểm.** Trong thư mục `N3`, chạy `python kiem_tra.py`.
