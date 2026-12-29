---
title: Đọc Python, những ý hiểu sai
source: content/F6-programming-for-biologists/14-reading-python/08-reading-python-wrong-ideas.md
source_hash: "871e47bd"
translator: agent:f6-ch14
reviewed_by: ""
---

Mỗi ý dưới đây đều có một lí do hợp lí đằng sau. Hãy nói nó sai ở đâu trước khi đọc tiếp.

::: misconception mis:f6-14-page-is-the-program (Thứ nằm trên trang chính là thứ đã chạy)
Trang in của một quyển sách không đổi sau lưng bạn. Trang của một cuốn sổ tay tính toán giữ chữ và kết quả của những lúc khác nhau. Một ô có thể đã bị sửa sau khi chạy, có thể đã chạy hai lần, hoặc có thể không còn nữa (@sec:cells-run-out-of-order). Hãy khởi động lại và chạy tất cả các ô: khi đó trang sổ và bộ nhớ khớp nhau.
:::

::: misconception mis:f6-14-numbers-in-order (Số lượt chạy theo đúng thứ tự chứng tỏ trang sổ đúng)
Một khoảng nhảy trong các số là lời cảnh báo, nên một thứ tự không có khoảng nhảy nghe như giấy chứng nhận sức khoẻ. Trang sổ có chiếc túi 250 g mang các số 1, 2, 3 và một số trung bình không thuộc về chữ của nó (@sec:cells-run-out-of-order). Các số đẹp ở lề là điều cần cho một trang tốt, và chúng chưa đủ.
:::

::: misconception mis:f6-14-spaces-for-the-eye (Khoảng trống bên trái là để cho đẹp)
Trong Go thì đúng thế, và `gofmt` đặt chúng vào. Trong Python, chúng cho biết những dòng nào thuộc về nhau. Một từ `return`, dời sang phải bốn dấu cách, đã biến 0,67 thành 0,0 mà không có lỗi nào (@sec:python-beside-go).
:::

::: misconception mis:f6-14-library-knows (Một thư viện nổi tiếng tự chọn đúng thay cho tôi)
Nhiều người kiểm thử các thư viện lớn, và phép tính của chúng hiếm khi là vấn đề. Nhưng một thư viện làm theo quy tắc, và nó không nhìn thấy những con chim của bạn. `read_csv` coi nước Namibia là một lỗ hổng, và hai thư viện cho hai độ lệch chuẩn với cùng ba con chim cánh cụt (@sec:the-penguin-table-in-pandas, @sec:a-whole-column-at-once). Hãy tra quy tắc, và đếm các hàng.
:::

::: misconception mis:f6-14-runs-so-right (Chạy lại vẫn ra con số ấy, vậy là nó đúng)
Điều này cho thấy chương trình trên trang làm ra con số trên trang. Một chương trình biến mỗi lỗ hổng thành số không cũng làm được thế, lần nào cũng vậy, với cùng một số trung bình sai (@sec:trust-a-notebook-after-a-test). Chương trình có đúng không, chỉ một ca đã biết trước đáp số mới cho bạn biết.
:::
