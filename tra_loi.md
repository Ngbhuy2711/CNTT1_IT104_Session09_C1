 # Bề rộng ô nhập trong biểu mẫu tìm kiếm

## 1. Kết quả đo trong DevTools

| Viewport | Bề rộng vùng nội dung `.search-form` (xanh lam) | Bề rộng ô nhập (`input`) | Đối chiếu mép phải nút "Tìm" |
| :--- | :--- | :--- | :--- |
| **390 px** | `332 px` | `___ px` *(điền số đo trong DevTools)* | Trùng khít mép phải vùng xanh lam, không còn khoảng trống cuối dòng |
| **1280 px** | `1222 px` | `___ px` *(điền số đo trong DevTools)* | Trùng khít mép phải vùng xanh lam, không còn khoảng trống cuối dòng |

## 2. Giải thích cách hoạt động và đối chiếu

- Đã sửa `- { box-sizing: border-box; }` thành `* { box-sizing: border-box; }` để `padding` và `border` được tính vào tổng kích thước của mọi phần tử.
- `.search-form` dùng `display: flex; align-items: center; column-gap: 0.5rem;`, còn `.search-form input` dùng `flex: 1 1 auto; min-width: 0;` để tự động giãn lấp đầy toàn bộ phần không gian còn lại giữa `<label>` và `<button>` (cũng như tự co lại ở 390 px mà không gây tràn).
