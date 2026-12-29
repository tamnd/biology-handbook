---
title: Tóm tắt
source: content/F6-programming-for-biologists/14-reading-python/summary.md
source_hash: "bcf5c1ac"
translator: agent:f6-ch14
reviewed_by: ""
---

- Một cuốn sổ giữ chữ, các ô chương trình và kết quả của chúng. Trang sổ là một tệp, còn các giá trị sống trong bộ nhớ của Python đang chạy. Số lượt chạy trong ngoặc vuông cho biết một ô chạy lần cuối vào lúc nào (@sec:a-notebook-from-a-stranger).
- Python đánh dấu phần thân của một hàm hay một vòng lặp bằng khoảng trống bên trái. Một `return` thừa bốn dấu cách đã cho `0.0` thay cho `0.67`. Hãy đọc traceback từ dòng cuối đi lên (@sec:python-beside-go).
- Một phép toán trên cả mảng làm cùng một phép tính với từng giá trị. Danh sách và mảng trả lời khác nhau với `* 2`, còn `numpy` và `pandas` trả lời khác nhau với `std` và với một lỗ hổng (@sec:a-whole-column-at-once).
- Khung dữ liệu là một bảng có các cột mang tên. `read_csv`, `dropna`, `groupby` và `polyfit` làm các bước của chương trình Go của bạn và cho cùng những số trung bình. Theo mặc định, `read_csv` biến dòng chữ NA thành lỗ hổng, và cả một nước có thể biến mất (@sec:the-penguin-table-in-pandas).
- Một ô chạy hai lần đã cho 3 450 g thay cho 3 600 g. Một ô bị sửa mà không chạy lại không để dấu vết nào trong số lượt chạy. Trong 100 cuốn sổ của một nghiên cứu lớn, 4 cuốn cho lại đúng kết quả trên trang của chúng (@sec:cells-run-out-of-order).
- Hãy cho mỗi thứ mới một cái tên mới, khởi động lại và chạy tất cả các ô, và đặt một ca làm bằng tay vào một câu `assert`. Khi cần thay đổi: một bài kiểm thử cho trường hợp cũ, một bài cho trường hợp mới, một thay đổi (@sec:trust-a-notebook-after-a-test).

Bây giờ bạn có thể lấy chương trình Python hay cuốn sổ của một người khác, chạy nó từ một lần khởi động mới, và dùng nó để kiểm tra chương trình Go của chính bạn.

@fig:f6-14-summary đặt cả chương lên một hình.

::: figure fig:f6-14-summary {fig=f6-14-summary width=1 alt="Năm hình vẽ xếp hàng, nối bằng mũi tên. Trang sổ, có các ô 1, 3 và 4. Đọc, một kính lúp trên các dòng chữ. Chạy tất cả, một trang có các ô 1, 2 và 3. Kiểm thử, ba hộp dẫn đến một hộp có dấu tích. Dùng, một con chim cánh cụt với con số 3600.0 g."}
Cả chương trong một hình. Hãy che các chữ lại và kể câu chuyện: lề trang cho thấy gì, bạn làm gì trước khi tin con số, và khi đó con số nói gì về một con chim.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| sổ tay tính toán | @sec:a-notebook-from-a-stranger |
| phép toán trên cả mảng | @sec:a-whole-column-at-once |
| khung dữ liệu | @sec:the-penguin-table-in-pandas |

## Nhớ lại

Hãy gấp sách lại và trả lời trên giấy. Những câu hỏi này quay về các chương trước và về Tập F4.

::: check chk:f6-14-recall
1. Vì sao một cái tên như `massGrams` giúp người đọc chương trình? (Chương 2, Tên và số.)
2. Bạn hỏi một *map* của Go một cái tên không có trong nó. Làm sao bạn biết được là nó không có ở đó? (Chương 5, Nhiều thứ cùng lúc.)
3. Khi kiểm thử một chương trình, một lỗi cố ý gài vào thì có ích gì? (Chương 6, Kiểm thử.)
4. Vì sao chương trình làm sạch một bảng không bao giờ ghi vào tệp gốc? (Chương 7, Tệp và bảng.)
5. Một chữ cái của một đoạn đọc có điểm Phred 20. Khả năng nó sai là bao nhiêu? (Chương 9, Chất lượng.)
6. Hạt giống của một chương trình ngẫu nhiên cho phép bạn làm gì? (Chương 11, Xúc xắc.)
7. Độ dốc của một đường hồi quy là 49,7 g cho mỗi mm. Hãy nói bằng lời điều này nghĩa là gì với hai con chim cánh cụt có cánh chèo hơn kém nhau 10 mm. (Tập F4, Chương 14.)
:::
