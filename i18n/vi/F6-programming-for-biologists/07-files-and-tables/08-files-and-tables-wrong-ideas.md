---
title: Tệp và bảng, những ý hiểu sai
source: content/F6-programming-for-biologists/07-files-and-tables/08-files-and-tables-wrong-ideas.md
source_hash: "db67a918"
translator: agent:f6-ch07
reviewed_by: ""
---

Mỗi ý dưới đây đều có một lí do hợp lí đằng sau. Hãy nói nó sai ở đâu trước khi đọc tiếp.

::: misconception mis:f6-07-csv-is-a-spreadsheet (Tệp CSV là một tệp bảng tính)
Nhấp đúp vào nó thì bảng tính mở ra, nên trông nó giống một tệp bảng tính. Bản thân tệp là một hàng chữ cái với các dấu phẩy và các chỗ hết dòng (@sec:what-is-inside-a-data-file). Phần mềm bảng tính mở tệp thì đọc các ô theo cách của nó, và khi bạn lưu, nó ghi lại những gì nó đã hiểu. Chương 1 đã cho thấy điều này làm gì với tên của các gen. Hãy xem tệp bằng một chương trình hiện văn bản thuần.
:::

::: misconception mis:f6-07-cut-at-commas (Muốn đọc tệp CSV thì cắt mỗi dòng ở các dấu phẩy)
Cách này chạy đúng với nhiều tệp, và chính vì thế mà nó nguy hiểm. Một dấu phẩy bên trong dấu ngoặc kép dời mọi ô phía sau đi một chỗ, và chương trình cứ thế làm tiếp với cột sai (@sec:commas-quotes-and-columns). Hãy dùng một bộ đọc tôn trọng dấu ngoặc kép, và tìm cột theo tên.
:::

::: misconception mis:f6-07-empty-is-zero (Ô trống là số không)
Trong một danh sách chi tiêu, không ghi gì thường nghĩa là không trả gì. Trong một bảng số đo, lỗ hổng nghĩa là không ai biết. Con chim ở tổ số 2 đã có một khối lượng (@sec:the-empty-cell-of-a-table). Chỉ viết 0 khi bạn đã nhìn và không thấy gì.
:::

::: misconception mis:f6-07-dropping-is-harmless (Bỏ các hàng có lỗ hổng ra thì luôn an toàn)
Việc đó an toàn khi lí do của lỗ hổng không dính gì đến giá trị. Khi những con chim nặng nhất vắng mặt vì chiếc cân quá nhỏ, trung bình của những con còn lại quá thấp (@sec:the-empty-cell-of-a-table). Hãy đếm những gì bạn bỏ ra, và hỏi vì sao chúng bị khuyết.
:::
