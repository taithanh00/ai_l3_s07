# Checklist test case

Với mỗi hàm public, xét lần lượt:

- [ ] Đường đi đúng: mỗi nhánh và mỗi giá trị hợp lệ có ít nhất một test.
- [ ] Biên: ngay trước, đúng tại và ngay sau ngưỡng (`<`, `<=`, `>`, `>=`).
- [ ] Đầu vào sai: giá trị ngoài tập cho phép, chuỗi rỗng, sai hoa thường.
- [ ] Lỗi: dùng `pytest.raises` và kiểm tra cả nội dung thông báo.
- [ ] Qua mốc thời gian: sang ngày, sang tháng, sang năm (nếu hàm tính thời gian).
- [ ] Múi giờ (nếu hàm nhận `datetime`): thử giá trị có `tzinfo`; so sánh naive với aware phải được kiểm tra rõ.
- [ ] Mỗi test độc lập, không phụ thuộc giờ hiện tại, mạng hay database thật.
