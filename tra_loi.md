 Tổng hợp kích thước 3 thẻ .stat-card (390 px và 1280 px)

1. Bảng ghi nhận bề rộng và chiều cao của 3 thẻ .stat-card

Viewport

Vị trí thẻ

Bề rộng (Width)

Chiều cao (Height)

Bố cục dòng

390 px

Thẻ 1

171 px

109.2 px

Cùng hàng 1

390 px

Thẻ 2

171 px

109.2 px

Cùng hàng 1

390 px

Thẻ 3

358 px

86.8 px

Xuống hàng 2 (chiếm trọn dòng)

1280 px

Thẻ 1

405.3 px

86.8 px

Cùng hàng 1

1280 px

Thẻ 2

405.3 px

86.8 px

Cùng hàng 1

1280 px

Thẻ 3

405.3 px

86.8 px

Cùng hàng 1

Đối chiếu số học nhanh (với main có padding: 1rem = 16 px mỗi bên, column-gap: 1rem = 16 px):

Ở 390 px: Vùng nội dung của main rộng 390 - 32 = 358 px.

Hàng 1 có 2 thẻ: (358 - 16) / 2 = 171 px mỗi thẻ.

Hàng 2 có 1 thẻ (do flex-wrap: wrap và flex: 1 1 10rem): thẻ thứ 3 giãn ra chiếm toàn bộ 358 px.

Ở 1280 px: Vùng nội dung của main rộng 1280 - 32 = 1248 px.

Hàng 1 có đủ 3 thẻ: (1248 - 16 × 2) / 3 = 1216 / 3 ≈ 405.3 px mỗi thẻ.

2. Vì sao hai thẻ cùng hàng cao bằng nhau mà không cần đặt height?

Trong Flexbox (.stats có display: flex), giá trị mặc định của thuộc tính align-items là stretch. Do đó, mọi thẻ (flex item) nằm trên cùng một hàng (flex line) sẽ tự động giãn chiều cao bằng với thẻ cao nhất trên hàng đó.

Ở 390 px, do bề rộng thẻ hẹp (171 px) nên nội dung của một trong hai thẻ đầu có thể bị xuống dòng khiến chiều cao hàng 1 lên tới 109.2 px, và thẻ còn lại tự động giãn theo cho bằng 109.2 px. Thẻ thứ 3 nằm riêng ở hàng 2 với bề rộng 358 px nên không bị kéo giãn theo hàng 1 mà chỉ cao đúng theo nội dung của nó (86.8 px).

Ở 1280 px, cả 3 thẻ đủ rộng (405.3 px) để nằm chung một hàng và nội dung không bị xuống dòng thêm, nên cả 3 đều cao bằng nhau ở mức 86.8 px.

Lưu ý nhỏ trong CSS của bạn: ở dòng đầu bạn đang viết - { box-sizing: border-box; } (dấu gạch ngang). Hãy đổi thành * { box-sizing: border-box; } để trình duyệt áp dụng đúng cho toàn bộ phần tử.
