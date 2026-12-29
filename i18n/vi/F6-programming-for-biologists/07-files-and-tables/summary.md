---
title: Tóm tắt
source: content/F6-programming-for-biologists/07-files-and-tables/summary.md
source_hash: "5bfd232e"
translator: agent:f6-ch07
reviewed_by: ""
---

- Tệp dữ liệu là một hàng chữ cái. Một bộ quét đọc tệp từng dòng, và `log.Fatal` dừng chương trình với một thông báo khi không có tệp (@sec:what-is-inside-a-data-file).
- Dấu phẩy bên trong dấu ngoặc kép thuộc về ô. Nhát cắt ở mọi dấu phẩy đã cho khối lượng trung bình 200,9 g mà không có lỗi nào. Bộ đọc của `encoding/csv` tôn trọng dấu ngoặc kép, và một cột được tìm theo tên vẫn đúng khi bảng lớn lên (@sec:commas-quotes-and-columns).
- Trong một bảng gọn, mỗi cột là một biến và mỗi hàng là một quan sát. Một vòng lặp nằm trong một vòng lặp xoay bảng có mỗi ngày một cột thành dạng này (@sec:one-row-one-observation).
- NA nói rằng không ai biết. Với `"NA"`, hàm `ParseFloat` cho 0 và một lỗi, và chỉ có lỗi là đáng kể. Một số không giả giữa bốn con chim đã kéo số trung bình đi 900 g (@sec:the-empty-cell-of-a-table).
- Hãy viết các quy tắc trước. Mỗi hàng được giữ lại hoặc nhận một ghi chú có số dòng và lí do. Tệp gốc được đọc và không bao giờ được ghi (@sec:a-program-that-notes-its-decisions).
- Với 342 con chim có đủ hai số đo, khối lượng trung bình là 3 700,7 g ở chim Adélie, 3 733,1 g ở chim quai mũ và 5 076,0 g ở chim Gentoo (@sec:penguins-in-three-groups).

@fig:f6-07-summary đặt cả chương lên một hình.

::: figure fig:f6-07-summary {fig=f6-07-summary width=1 alt="Một con chim cánh cụt dẫn đến bảng gốc có một ổ khoá nhỏ, rồi đến một tờ giấy có chương trình và các quy tắc của nó. Một mũi tên dẫn lên một bảng sạch và ba nhóm kí hiệu, một mũi tên khác dẫn xuống một danh sách các quyết định có hai dòng."}
Cả chương trong một hình. Hãy che các chữ lại và kể câu chuyện: cái gì giữ nguyên, ai quyết định, và cái gì đi ra ở mỗi cánh cửa.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| bảng gọn | @sec:one-row-one-observation |
| giá trị khuyết | @sec:the-empty-cell-of-a-table |

## Nhớ lại

Hãy gấp sách lại và trả lời trên giấy. Những câu hỏi này quay về các chương trước và về Tập F4.

::: check chk:f6-07-recall
1. Trình biên dịch tìm ra được gì, và không tìm ra được gì? (Chương 1.)
2. Một vòng lặp bắt đầu với `i := 0` và chạy khi còn `i < 4`. `i` nhận những giá trị nào, và có bao nhiêu giá trị? (Chương 3.)
3. Một hàm trả về một số và một lỗi khác `nil`. Con số ấy đáng giá bao nhiêu? (Chương 4.)
4. Trong một *slice* có năm giá trị, chỗ cuối cùng mang số mấy? Điều gì xảy ra khi bạn hỏi chỗ số 5? (Chương 5.)
5. Bạn so sánh cái gì với cái gì trong một bài kiểm thử của hàm `mean`? (Chương 6.)
6. Hai nhóm có cùng số trung bình và khác nhau ở độ lệch chuẩn. Đồ thị của chúng khác nhau ra sao? (Tập F4, Chương 7.)
7. Người ta đo bốn chiếc lá của một cây. Đơn vị của thí nghiệm là chiếc lá hay là cái cây? (Tập F4, Chương 4.)
:::
