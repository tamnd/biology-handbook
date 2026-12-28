---
title: Tóm tắt
source: content/F4-experiments-and-statistics/12-counts/summary.md
source_hash: d576c97d
translator: agent:f4-ch12
reviewed_by: ""
---

- Dữ liệu số đếm xếp các cá thể vào các nhóm, nên tóm tắt là một số đếm hoặc một tỉ lệ, không phải một trung bình với độ tản (@sec:a-count-is-not-a-measurement). Một tỉ lệ là một số đếm chia cho tổng của nó (@def:f4-12-proportion), và nó mang độ bất định như bất kì kết quả mẫu nào. Sai số chuẩn của nó là $\sqrt{\hat{p}(1 - \hat{p}) / n}$ (@def:f4-12-proportion-se), lớn nhất gần một nửa và giảm khi mẫu lớn lên, nên báo cáo một tỉ lệ cùng một khoảng thô hai sai số chuẩn mỗi phía.
- Để kiểm định các số đếm so với một tỉ lệ ấn định trước, đo khoảng chênh bằng thống kê khi bình phương, $\chi^2 = \sum (O - E)^2 / E$ (@def:f4-12-chi-square). Mỗi số hạng bình phương khoảng chênh giữa một số đếm quan sát và một số đếm kì vọng và chia cho số đếm kì vọng, nên khoảng chênh lớn và kì vọng nhỏ đều cân nặng hơn. Đây là kiểm định mức độ phù hợp (@def:f4-12-goodness-of-fit), và bậc tự do của nó là số nhóm trừ một.
- Một bảng liên hợp xếp cùng các cá thể theo hai cách phân nhóm, hàng so với cột, với các tổng lề và một tổng chung (@def:f4-12-contingency-table). Theo không liên kết, số đếm kì vọng trong một ô là tổng hàng của nó nhân tổng cột của nó, chia cho tổng chung (@def:f4-12-expected-count). Các số đếm kì vọng này giữ cả hai lề và không nhất thiết là số nguyên.
- Kiểm định khi bình phương cho một bảng chạy cùng thống kê từng ô một và đọc nó thành một giá trị p (@sec:the-chi-square-test-of-a-table). Bậc tự do là số hàng trừ một nhân số cột trừ một (@def:f4-12-table-df), nên một bảng hai nhân hai có một. Một giá trị p nhỏ nói hai cách phân nhóm liên kết, không phải cái này gây ra cái kia và không phải hiệu ứng lớn thế nào; báo cáo các tỉ lệ bên cạnh.
- Đường cong khi bình phương là một xấp xỉ đúng khi các số đếm lớn. Khi bất kì số đếm kì vọng nào rơi dưới 5, giá trị p của nó không đáng tin (@def:f4-12-small-counts), và kiểm định chính xác, cái đếm các xác suất trực tiếp thay vì đọc một đường cong, thay chỗ nó (@def:f4-12-exact-test).

@fig:f4-12-summary đặt chương lên một bức tranh.

::: figure fig:f4-12-summary {fig=f4-12-summary width=0.9 alt="Một bức tranh duy nhất về phương pháp cho số đếm. Bên trái, một số đếm thành một tỉ lệ với một thanh sai số chuẩn. Ở giữa, hai cột ghép cặp quan sát so với kì vọng đi vào tổng khi bình phương, viết là tổng các khoảng chênh bình phương trên kì vọng. Bên phải, một bảng hai nhân hai có các lề được tô bóng đi vào cùng tổng khi bình phương, vì các số đếm kì vọng đến từ các lề. Một mũi tên từ tổng khi bình phương chỉ tới một đường cong khi bình phương với đuôi tô bóng, ghi giá trị p. Một ghi chú ở dưới đọc nếu bất kì số đếm kì vọng nào dưới năm, dùng kiểm định chính xác. Một dòng tiêu đề ngang phía trên đọc so điều bạn thấy với điều không hiệu ứng sẽ cho."}
Chương trong một bức tranh. Che các nhãn và nói một số đếm thành một tỉ lệ thế nào, các số đếm quan sát và kì vọng làm thống kê khi bình phương thế nào, các số đếm kì vọng đến từ đâu trong một bảng, và khi nào thay vào kiểm định chính xác.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| tỉ lệ | @sec:a-count-is-not-a-measurement |
| thống kê khi bình phương | @sec:against-an-expected-share |
| kiểm định mức độ phù hợp | @sec:against-an-expected-share |
| bậc tự do | @sec:against-an-expected-share |
| bảng liên hợp | @sec:the-contingency-table |
| kiểm định khi bình phương | @sec:the-chi-square-test-of-a-table |
| kiểm định chính xác | @sec:when-the-counts-are-small |

## Kí hiệu

| Kí hiệu | Nghĩa | Mục |
| --- | --- | --- |
| $\hat{p}$ | một tỉ lệ mẫu, một số đếm chia cho tổng của nó | @sec:a-count-is-not-a-measurement |
| $n$ | số đơn vị trong mẫu | @sec:a-count-is-not-a-measurement |
| $\mathrm{SE}$ | sai số chuẩn, khoảng cách có khả năng khỏi sự thật | @sec:a-count-is-not-a-measurement |
| $O$ | một số đếm quan sát trong một nhóm hoặc một ô | @sec:against-an-expected-share |
| $E$ | số đếm kì vọng ở đó theo quy tắc đang được kiểm định | @sec:against-an-expected-share |
| $\chi^2$ | thống kê khi bình phương, các khoảng chênh bình phương chia tỉ lệ đã cộng | @sec:against-an-expected-share |

## Nhớ lại

Gấp sách lại và trả lời trên giấy. Câu cuối đi tiếp trong tập này.

::: check chk:f4-12-recall
1. Tại sao một số đếm cần một tỉ lệ và một sai số chuẩn thay vì một trung bình và một độ lệch chuẩn?
2. Viết thống kê khi bình phương bằng lời, và nói mỗi số hạng đo gì.
3. Trong một bảng liên hợp, làm sao bạn tính số đếm kì vọng trong một ô nếu hai cách phân nhóm không liên kết?
4. Một kiểm định mức độ phù hợp với bốn nhóm có bao nhiêu bậc tự do, và một bảng ba nhân hai có bao nhiêu?
5. Một giá trị p nhỏ từ một kiểm định khi bình phương cho một bảng nói gì, và nó không nói gì?
6. Khi nào bạn nên bỏ kiểm định khi bình phương và dùng kiểm định chính xác thay vào? (Chương này, hướng tới các mẫu nhỏ của việc sau.)
:::
