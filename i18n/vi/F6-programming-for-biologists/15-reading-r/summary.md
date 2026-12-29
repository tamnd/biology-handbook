---
title: Tóm tắt
source: content/F6-programming-for-biologists/15-reading-r/summary.md
source_hash: "434a3421"
translator: agent:f6-ch15
reviewed_by: ""
---

- Vectơ là một hàng giá trị, và một dấu như `-` tác động lên mọi vị trí của nó cùng lúc. R đếm vị trí từ 1. Một trung bình có giá trị khuyết là NA cho đến khi bạn viết `na.rm = TRUE` (@sec:a-language-made-for-tables).
- Khung dữ liệu là một bộ các cột có tên. Đường ống `|>` đọc là "rồi". Hãy tìm `filter` trước: nó bỏ các hàng và không in ra gì (@sec:a-data-frame-and-a-pipe).
- Dấu ngã đọc là "được mô hình hoá theo". `lm(mass ~ flipper, data = birds)` khớp một đường thẳng có 49,69 g cho 1 mm. Đổi hai vế cho nhau thì nó là một đường khác (@sec:what-the-tilde-means).
- `+ species` cho mỗi loài một tung độ gốc riêng, và `* species` cho mỗi loài một tung độ gốc và một độ dốc riêng. Phần lớn các hàng của kết quả là chênh lệch so với một nhóm gốc. Các độ dốc là 32,8, 34,6 và 54,6 g cho 1 mm, và độ dốc chung 49,7 trộn chúng với khoảng cách giữa các loài (@sec:one-slope-or-three).
- Một hình vẽ trong `ggplot2` gồm một bảng, một quy tắc buộc các cột vào trục và màu, và các lớp được nối bằng `+`. Vị trí của `colour = species` quyết định có một đường hay ba (@sec:a-plot-built-in-layers).
- Go, Python và R cho cùng con số 49,69. Sự trùng khớp kiểm tra các chương trình, và nó không kiểm tra bảng hay câu hỏi (@sec:one-analysis-three-languages).

@fig:f6-15-summary đặt cả chương lên một hình.

::: figure fig:f6-15-summary {fig=f6-15-summary width=1 alt="Từ một bảng nhỏ, một mũi tên dẫn đến chiếc hộp có công thức mass dấu ngã flipper nhân species. Dưới dấu ngã là dòng chữ được mô hình hoá theo. Hai mũi tên rời chiếc hộp: một dẫn đến bảng có nhóm gốc và các chênh lệch, một dẫn đến hình vẽ có ba đường."}
Cả chương trong một hình.
:::

Giờ bạn có thể kiểm tra con số chính của chương trình mình bằng một chương trình thứ hai trong một ngôn ngữ khác.

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| công thức mô hình | @sec:what-the-tilde-means |
| ngữ pháp đồ hoạ | @sec:a-plot-built-in-layers |

## Nhớ lại

Gập sách lại và trả lời trên giấy. Những câu hỏi này quay về các chương trước và về Tập F4.

::: check chk:f6-15-recall
1. Vì sao `0.1 + 0.2 == 0.3` có thể sai trong một chương trình, và bạn nên hỏi gì thay vào đó? (Chương 2.)
2. Hai *slice* dùng chung một mảng. Bạn đổi một giá trị qua *slice* thứ nhất. Chuyện gì xảy ra với *slice* thứ hai? (Chương 5.)
3. Điều gì làm nên một đáp án biết trước tốt cho một kiểm thử? (Chương 6.)
4. Trong một bảng gọn, một hàng, một cột và một ô là gì? (Chương 7.)
5. Bạn tìm chỗ của một giá trị giữa vạch đầu và vạch cuối của một trục như thế nào? (Chương 10.)
6. Một khoảng tin cậy 95 phần trăm hứa điều gì? (Tập F4, Chương 8.)
7. Thị trấn nào bán nhiều kem hơn thì có nhiều tai nạn dưới nước hơn. Hãy nêu tên biến ẩn. (Tập F4, Chương 14.)
:::
