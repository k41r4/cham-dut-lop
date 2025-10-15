# Ứng Dụng Hỗ Trợ Điền Biên Bản Chấm Dứt Lớp Gia Sư

Đây là ứng dụng Streamlit giúp tự động điền thông tin vào biên bản chấm dứt lớp gia sư và xuất ra file PDF hoàn chỉnh.

## Tính năng

- Giao diện web thân thiện để nhập thông tin
- Tự động điền dữ liệu vào template PDF
- Xuất file PDF hoàn chỉnh với tên file động
- Hỗ trợ tiếng Việt với font Unicode

## Cài đặt

1. Cài đặt Python (phiên bản 3.7 trở lên)
2. Cài đặt các thư viện cần thiết:

```bash
pip install -r requirements.txt
```

3. Đặt file template PDF với tên `template.pdf` vào cùng thư mục với `app.py`

## Sử dụng

1. Chạy ứng dụng:

```bash
streamlit run app.py
```

2. Mở trình duyệt và truy cập `http://localhost:8501`

3. Điền thông tin vào form:
   - **Thông tin chung**: Mã lớp, mã học viên, thời gian cộng tác
   - **Thông tin lớp học**: Tên học viên, gia sư, trường đại học, môn học, v.v.
   - **Thông tin kết thúc lớp**: Lý do kết thúc, tình hình học viên

4. Nhấn nút "Tạo PDF" để tạo file PDF hoàn chỉnh

5. Tải xuống file PDF đã được điền thông tin

## Lưu ý

- Đảm bảo file `template.pdf` tồn tại trong cùng thư mục
- File PDF sẽ được đặt tên theo định dạng: `CDL_[Tên_Gia_Sư]_[Tên_Học_Viên].pdf`
- Để hiển thị tiếng Việt đúng, có thể tải font `Roboto-Regular.ttf` và đặt trong cùng thư mục

## Cấu trúc file

```
├── app.py                 # File chính của ứng dụng
├── requirements.txt       # Danh sách thư viện cần thiết
├── template.pdf          # Template PDF gốc (cần đặt thủ công)
├── README.md             # Hướng dẫn sử dụng
└── Roboto-Regular.ttf    # Font hỗ trợ tiếng Việt (tùy chọn)
```

## Troubleshooting

- **Lỗi "Không tìm thấy template.pdf"**: Đảm bảo file template PDF có tên chính xác và nằm trong cùng thư mục
- **Tiếng Việt không hiển thị đúng**: Tải font `Roboto-Regular.ttf` và đặt trong cùng thư mục
- **Lỗi khi tạo PDF**: Kiểm tra định dạng dữ liệu nhập vào và đảm bảo template PDF hợp lệ