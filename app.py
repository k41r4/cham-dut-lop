import streamlit as st
import io
from pypdf import PdfReader, PdfWriter
from datetime import datetime

# --- Cấu hình giao diện ứng dụng ---
st.set_page_config(layout="wide", page_title="Điền Biên Bản Chấm Dứt Lớp Gia Sư")
st.title("Ứng Dụng Hỗ Trợ Điền Biên Bản Chấm Dứt Lớp Gia Sư")
st.write("Nhập thông tin vào các trường bên dưới để tự động điền vào biên bản.")

# --- Template PDF ---
# Đảm bảo bạn có tệp PDF gốc và đặt tên là 'template.pdf' trong cùng thư mục
TEMPLATE_PDF_PATH = "template.pdf" 

# --- Hàm tạo PDF ---
def create_pdf(input_data):
    """
    Điền dữ liệu từ input_data vào tệp PDF gốc và trả về đối tượng PDF đã điền.
    """
    try:
        reader = PdfReader(TEMPLATE_PDF_PATH)
        writer = PdfWriter()

        # Lấy trang đầu tiên của template
        page = reader.pages[0]

        # Tạo một dictionary chứa các trường cần điền
        # Key là tên trường trong PDF, Value là dữ liệu người dùng nhập
        # Lưu ý: Tên các trường ('MaLop', 'MaHV',...) cần phải được định nghĩa chính xác
        # khi tạo file PDF gốc để có thể fill tự động.
        # Ở đây, chúng ta sẽ "vẽ" text lên file PDF vì file PDF bạn cung cấp không có form fields.
        
        # Tạo một đối tượng tệp trong bộ nhớ
        packet = io.BytesIO()

        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import letter
        from reportlab.pdfbase.ttfonts import TTFont
        from reportlab.pdfbase import pdfmetrics

        # Đăng ký font hỗ trợ Unicode (cần có file font .ttf)
        # Bạn có thể tải font "Roboto-Regular.ttf" hoặc thay bằng font khác
        try:
            pdfmetrics.registerFont(TTFont('Roboto', 'Roboto-Regular.ttf'))
            c = canvas.Canvas(packet, pagesize=letter)
            c.setFont('Roboto', 10) # Set font
        except:
            st.warning("Không tìm thấy font 'Roboto-Regular.ttf'. Sử dụng font mặc định. Tiếng Việt có thể không hiển thị đúng.")
            c = canvas.Canvas(packet, pagesize=letter)
            c.setFont('Helvetica', 10)


        # --- Tọa độ (x, y) để điền thông tin trên trang 1 ---
        # Tọa độ được ước tính, bạn có thể cần điều chỉnh lại cho chính xác
        # Gốc tọa độ (0,0) là ở góc dưới cùng bên trái của trang
        
        # Header
        current_date = datetime.now()
        c.drawString(410, 755, f"Hồ Chí Minh, ngày {current_date.day} tháng {current_date.month} năm {current_date.year}")

        # Thông tin chung
        c.drawString(95, 688, input_data.get("ma_lop", ""))
        c.drawString(110, 663, input_data.get("ma_hv", ""))
        c.drawString(225, 638, input_data.get("ngay_bat_dau", ""))
        c.drawString(350, 638, input_data.get("ngay_ket_thuc_cong_tac", ""))
        
        # A. THÔNG TIN LỚP HỌC
        c.drawString(170, 580, input_data.get("ten_hv", ""))
        c.drawString(350, 580, input_data.get("ten_gs", ""))
        c.drawString(500, 580, input_data.get("truong_dh", ""))
        c.drawString(100, 528, input_data.get("ma_gs", ""))
        c.drawString(290, 528, input_data.get("mon_lop", ""))
        c.drawString(470, 528, input_data.get("so_lop", ""))
        c.drawString(500, 475, input_data.get("quan_ly_lop", ""))
        
        # Checkbox chương trình dạy
        chuong_trinh_map = {
            "Bộ giáo dục": (148, 475), "Song ngữ": (148, 450),
            "Đơn ngữ": (230, 475), "Chứng chỉ": (230, 450),
            "Nâng cao": (230, 425), "Tích hợp": (318, 475),
            "Năng khiếu": (318, 450)
        }
        if input_data.get("chuong_trinh") in chuong_trinh_map:
            x, y = chuong_trinh_map[input_data.get("chuong_trinh")]
            c.setFont('Helvetica', 14)
            c.drawString(x-2, y-2, "✓") # Dùng ký tự checkmark
            c.setFont('Roboto', 10) if 'Roboto' in pdfmetrics.getRegisteredFontNames() else c.setFont('Helvetica', 10)


        # B. THÔNG TIN KẾT THÚC LỚP
        c.drawString(210, 370, input_data.get("ql_gs", ""))
        c.drawString(450, 370, input_data.get("cv_cm", ""))
        c.drawString(160, 318, input_data.get("ly_do", ""))
        c.drawString(410, 318, input_data.get("ngay_ket_thuc_lop", ""))
        c.drawString(220, 265, input_data.get("tinh_hinh", ""))

        c.save() # Lưu canvas

        # Di chuyển đến đầu của stream
        packet.seek(0)
        
        # Đọc file PDF vừa tạo trong bộ nhớ
        overlay_pdf = PdfReader(packet)
        overlay_page = overlay_pdf.pages[0]

        # "Merge" lớp overlay chứa text vào trang PDF gốc
        page.merge_page(overlay_page)
        writer.add_page(page)

        # Thêm các trang còn lại (nếu có)
        for i in range(1, len(reader.pages)):
            writer.add_page(reader.pages[i])

        # Ghi kết quả vào một stream trong bộ nhớ
        output_stream = io.BytesIO()
        writer.write(output_stream)
        output_stream.seek(0)
        return output_stream

    except FileNotFoundError:
        st.error(f"Lỗi: Không tìm thấy tệp '{TEMPLATE_PDF_PATH}'. Vui lòng đảm bảo tệp này tồn tại trong cùng thư mục với ứng dụng.")
        return None
    except Exception as e:
        st.error(f"Đã xảy ra lỗi khi tạo PDF: {e}")
        return None


# --- Giao diện nhập liệu ---
with st.form("input_form"):
    st.header("Thông tin chung")
    col1, col2 = st.columns(2)
    with col1:
        ma_lop = st.text_input("Mã lớp", key="ma_lop")
        ngay_bat_dau = st.text_input("Thời gian cộng tác từ ngày", key="ngay_bat_dau", placeholder="dd/mm/yyyy")
    with col2:
        ma_hv = st.text_input("Mã học viên", key="ma_hv")
        ngay_ket_thuc_cong_tac = st.text_input("Đến ngày", key="ngay_ket_thuc_cong_tac", placeholder="dd/mm/yyyy")
    
    st.divider()
    
    st.header("A. Thông Tin Lớp Học")
    colA1, colA2, colA3 = st.columns(3)
    with colA1:
        ten_hv = st.text_input("1. Họ và tên Học viên (IN HOA)", key="ten_hv")
        ma_gs = st.text_input("4. Mã Gia sư", key="ma_gs")
    with colA2:
        ten_gs = st.text_input("2. Họ và tên Gia sư (IN HOA)", key="ten_gs")
        mon_lop = st.text_input("5. Môn & lớp", key="mon_lop")
    with colA3:
        truong_dh = st.text_input("3. Trường Đại học của Gia sư", key="truong_dh")
        so_lop = st.text_input("6. Số lớp đang dạy", key="so_lop")

    chuong_trinh = st.selectbox(
        "7. Chương trình dạy",
        ["", "Bộ giáo dục", "Song ngữ", "Đơn ngữ", "Chứng chỉ", "Nâng cao", "Tích hợp", "Năng khiếu"],
        key="chuong_trinh"
    )
    quan_ly_lop = st.text_input("8. Quản lý lớp học phụ trách lớp", key="quan_ly_lop")

    st.divider()

    st.header("B. Thông Tin Kết Thúc Lớp")
    colB1, colB2 = st.columns(2)
    with colB1:
        ql_gs = st.text_input("1. Chuyên viên Quản lý Gia Sư", key="ql_gs")
        ngay_ket_thuc_lop = st.text_input("4. Ngày kết thúc lớp", key="ngay_ket_thuc_lop", placeholder="dd/mm/yyyy")
    with colB2:
        cv_cm = st.text_input("2. Cố vấn chuyên môn phụ trách lớp", key="cv_cm")
    
    ly_do = st.text_area("3. Lý do kết thúc lớp", key="ly_do")
    tinh_hinh = st.text_area("5. Tình hình học hiện tại của học viên", key="tinh_hinh")

    submitted = st.form_submit_button("Tạo PDF")

# --- Xử lý khi người dùng nhấn nút ---
if submitted:
    # Thu thập dữ liệu từ form
    form_data = st.session_state
    
    # Tạo PDF
    pdf_file = create_pdf(form_data)
    
    if pdf_file:
        st.success("Đã tạo tệp PDF thành công!")
        
        # Tạo tên tệp động
        file_name = f"CDL_{form_data.get('ten_gs', 'GS')}_{form_data.get('ten_hv', 'HV')}.pdf".replace(" ", "_")
        
        # Tạo nút tải xuống
        st.download_button(
            label="Tải Xuống PDF Hoàn Chỉnh",
            data=pdf_file,
            file_name=file_name,
            mime="application/pdf"
        )
