---
title: Tóm tắt
source: content/F4-experiments-and-statistics/13-many-groups/summary.md
source_hash: 9d86d1f4
translator: agent:f4-ch13
reviewed_by: ""
---

- Đừng chạy một phép thử t trên mọi cặp nhóm. Mỗi phép thử có cơ hội báo động giả riêng, và qua nhiều phép thử cơ hội ít nhất một cái kêu khác biệt tăng nhanh: sáu phép thử trên bốn nhóm giống nhau mang khoảng một rủi ro một phần tư, không phải một phần hai mươi (@sec:why-not-many-t-tests). Đây là vấn đề của so sánh bội.
- Hãy hỏi một câu hỏi của tất cả các nhóm cùng lúc: chúng có khác nhau chút nào không? Phân tích phương sai trả lời nó bằng cách tách tổng độ trải của dữ liệu gộp thành một phần giữa nhóm, độ tản của các trung bình nhóm quanh trung bình chung, và một phần trong nhóm, độ tản của các số đo quanh trung bình nhóm của chính chúng (@def:f4-13-anova).
- Thống kê F là tỉ số của trung bình bình phương giữa nhóm trên trung bình bình phương trong nhóm (@def:f4-13-f-statistic). Một giá trị gần một nói các nhóm trông không tản hơn mức biến thiên trong nhóm sẽ làm; một giá trị lớn nói các nhóm cách xa nhau hơn biến thiên trong nhóm giải thích nổi. Ví dụ xuyên suốt cho ra một F bằng 23.
- Hai bậc tự do biến F thành một giá trị p: $k - 1$ cho phần giữa nhóm và $n - k$ cho phần trong nhóm, trong đó $k$ là số nhóm và $n$ tổng số số đo (@sec:degrees-of-freedom). Giá trị p là diện tích của đuôi phải của phân bố F vượt quá F của bạn.
- Một F có ý nghĩa nói các nhóm không đều giống nhau, không phải nhóm nào khác nhóm nào (@sec:after-a-significant-result). Hãy tiếp nó bằng các so sánh bạn đã định trước dữ liệu, và khi bạn làm vài cái, hãy làm mỗi cái khắt khe hơn với một hiệu chỉnh như chia mức cho số so sánh.

@fig:f4-13-summary đặt chương lên một bức tranh.

::: figure fig:f4-13-summary {fig=f4-13-summary width=0.9 alt="Một bức tranh duy nhất của phương pháp. Bên trái một mạng sáu đoạn thẳng nối bốn điểm, ghi nhiều phép thử t, bị gạch chéo, với một ghi chú rằng cơ hội báo động giả leo lên. Một mũi tên chỉ sang phải tới một hộp ghi phân tích phương sai. Trong hộp là hai chùm điểm chặt, mỗi chùm có một đoạn ngang ở trung bình. Một dấu ngoặc ghi khoảng cách rộng giữa hai trung bình là giữa, một dấu ngoặc nhỏ hơn ghi độ trải của một nhóm là trong, và bên cạnh là phân số F bằng giữa trên trong. Dưới hộp một đường ngắn đọc F, rồi bậc tự do, rồi một giá trị p. Một dòng tiêu đề ngang trên cùng đọc một phép thử cho một câu hỏi."}
Chương trong một bức tranh. Che các nhãn và nói vì sao mạng nhiều phép thử t bị gạch bỏ, hộp duy nhất đo cái gì chọi cái gì, và thống kê F trở thành gì một khi bạn thêm bậc tự do.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| so sánh bội | @sec:why-not-many-t-tests |
| biến thiên giữa nhóm | @sec:between-and-within |
| biến thiên trong nhóm | @sec:between-and-within |
| trung bình chung | @sec:between-and-within |
| trung bình bình phương | @sec:between-and-within |
| phân tích phương sai | @sec:between-and-within |
| thống kê F | @sec:the-f-statistic |
| bậc tự do | @sec:degrees-of-freedom |
| phân bố F | @sec:degrees-of-freedom |
| so sánh định trước | @sec:after-a-significant-result |
| hiệu chỉnh Bonferroni | @sec:after-a-significant-result |

## Kí hiệu

| Kí hiệu | Nghĩa | Ở đâu |
| --- | --- | --- |
| $F$ | thống kê F, tỉ số của trung bình bình phương giữa nhóm trên trong nhóm | @def:f4-13-f-statistic |
| $k$ | số nhóm trong một so sánh | @sec:degrees-of-freedom |
| $n$ | tổng số số đo qua tất cả các nhóm | @sec:degrees-of-freedom |
| $\bar{x}$ | trung bình của một nhóm | @sec:between-and-within |
| $s^2$ | phương sai, dùng cho trung bình bình phương giữa nhóm và trong nhóm | @def:f4-13-f-statistic |

## Nhớ lại

Gập sách lại và trả lời trên giấy. Câu cuối đi tiếp trong tập này.

::: check chk:f4-13-recall
1. Vì sao thử mọi cặp của vài nhóm nâng cơ hội một báo động giả?
2. Phân tích phương sai tách dữ liệu thành hai loại độ trải nào, và mỗi cái đo gì?
3. Thống kê F là gì, và một giá trị gần một nghĩa là gì bên cạnh một giá trị trên hẳn một?
4. Bạn đếm hai bậc tự do của một thống kê F từ số nhóm và số số đo thế nào?
5. Một F có ý nghĩa bảo bạn gì, và nó không bảo bạn gì?
6. Sau một F có ý nghĩa, một so sánh định trước là gì, và vì sao thử vài so sánh định trước thay vì mọi cặp? (Chương này, nhìn tới trước các kế hoạch nghiên cứu của Chương 15.)
:::
