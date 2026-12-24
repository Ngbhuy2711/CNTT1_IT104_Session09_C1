Cách đạt đúng yêu cầu đối chiếu

Yêu cầu: Mép phải của nút "Tìm" trùng với mép phải của vùng nội dung biểu mẫu (phần màu xanh lam trong DevTools), cuối dòng không còn khoảng trống.

Cho biểu mẫu (form) thành flex container và cho ô nhập (input) co giãn lấp đầy phần còn lại bằng flex: 1 1 auto; min-width: 0;, đồng thời giữ box-sizing: border-box cho cả input và button (lưu ý sửa - { thành *, *::before, *::after {).

Cách tự tính nhanh bề rộng ô nhập trong DevTools (với giả định 1rem = 16px và không có padding/margin ẩn trên form):

Viewport

Bề rộng vùng nội dung form (ước tính)

Công thức bề rộng input

390 px

390 - padding_cha - padding_form

content_width(form) - width(button) - gap

1280 px

1280 - padding_cha - padding_form

content_width(form) - width(button) - gap