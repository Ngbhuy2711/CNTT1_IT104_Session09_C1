"""Bài N3 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "N3")
k.bo_khung(tieu_de="Cửa hàng đĩa than Vòng Quay")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.lien_ket_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s10()
k.nhom("Phần đầu trang")
k.hop_linh_hoat(".site-header", "Phần đầu trang là hộp linh hoạt: tên cửa hàng và điều hướng ở hai mép, cùng tâm dọc, hết chỗ thì xuống dòng",
                mong={"justify-content": "space-between", "align-items": "center"}, con=(".site-name", ".site-nav"), so_con=2)
k.hop_huong_dong(".site-header", "Phần đầu trang tự xuống dòng khi hết chỗ (flex-wrap: wrap)", huong="row", dong="wrap")
k.kiem_gap_s09(".site-header", "Khoảng cách trong phần đầu trang là 1rem (gap)", hang="1rem", cot="1rem")
k.hop_linh_hoat(".site-nav ul", "Danh sách điều hướng là hộp linh hoạt, có đúng ba mục, cách nhau 1rem", mong={"gap": "1rem"}, con="li", so_con=3)
k.danh_sach_dat_lai(".site-nav ul", "Danh sách điều hướng bỏ vùng đệm trái và dấu đầu dòng")
k.nhom("Ô tìm đĩa")
k.hop_linh_hoat(".search-form", "Biểu mẫu tìm đĩa là hộp linh hoạt: nhãn, ô nhập, nút cùng tâm dọc, cách nhau 0.5rem",
                mong={"align-items": "center", "gap": "0.5rem"}, con=("label", "input", "button"), so_con=3)
k.phan_tu_co_gian(".search-form input", "Ô nhập nhận hết chỗ thừa của dòng (flex: 1, hoặc flex-grow: 1)", gian_toi_thieu=1)
k.khong_dat_thuoc_tinh(".search-form input", ["width"], "Ô nhập không có bề rộng cố định", "Bề rộng của ô nhập do chỗ thừa của biểu mẫu quyết định.")
k.ket_luan()
