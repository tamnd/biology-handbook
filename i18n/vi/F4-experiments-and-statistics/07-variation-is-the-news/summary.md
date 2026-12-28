---
title: Tóm tắt
source: content/F4-experiments-and-statistics/07-variation-is-the-news/summary.md
source_hash: 7bf1d7e7
translator: agent:f4-ch07
reviewed_by: ""
---

- Độ trải của một tập số đo là một sự thật đáng báo cáo, không phải một phiền toái để giấu (@sec:spread-is-the-point). Hai nhóm có cùng trung bình có thể khác nhau hoàn toàn về đa dạng đến đâu, và độ trải đặt thang để phán xét mọi khác biệt giữa các nhóm. Khoảng biến thiên, khoảng cách từ nhỏ nhất đến lớn nhất, là một thước đo yếu vì một giá trị xa đơn lẻ đặt nên nó.
- Độ lệch của một số đo là khoảng cách của nó tới trung bình, $x - \bar{x}$ (@sec:the-deviation-and-the-variance). Các độ lệch luôn cộng lại bằng không, nên chúng được bình phương trước khi cộng. Độ lệch bình phương trung bình, với tổng chia cho $n - 1$, là phương sai $s^2$ (@def:f4-07-variance), lớn với một nhóm đa dạng và không bao giờ âm.
- Độ lệch chuẩn $s$ là căn bậc hai của phương sai, trở lại đơn vị của dữ liệu (@def:f4-07-standard-deviation). Nó nói một số đo điển hình nằm xa trung bình bao nhiêu, và với một đống dữ liệu duy nhất khoảng hai phần ba số đo rơi vào trong một độ lệch chuẩn quanh trung bình và gần như tất cả trong hai.
- Độ lệch chuẩn của các cá thể không co lại khi mẫu lớn lên, vì nó thuộc về vật sống, không thuộc về mẫu (@sec:spread-does-not-shrink). Thứ co lại là sự bất định của trung bình, sai số chuẩn [[standard-error>]] của chương sau. Một báo cáo cho một trung bình cộng trừ một độ trải phải nói nó là thứ nào trong hai.
- Hệ số biến thiên, độ lệch chuẩn chia cho trung bình, là một số thuần so sánh độ trải giữa các nhóm kích thước hay đơn vị khác nhau (@def:f4-07-coefficient-of-variation). Nó cần một trung bình dương trên một thang với một số không thật, và nó lột bỏ thang để, ví dụ, chuột và voi có thể đặt cạnh nhau.

@fig:f4-07-summary đặt chương lên một bức tranh.

::: figure fig:f4-07-summary {fig=f4-07-summary width=0.85 alt="Một bức tranh duy nhất dựng độ lệch chuẩn trong ba bước rồi đưa nó vào việc. Bên trái, một tập chấm nhỏ tán xạ quanh một đường giữa được đánh dấu trung bình. Một mũi tên từ một chấm đến đường được ghi nhãn độ lệch, x trừ x ngang. Một ô giữa cho thấy các độ lệch được bình phương và lấy trung bình, ghi nhãn phương sai, s bình phương, ở đơn vị vuông. Một ô bên phải lấy căn bậc hai, ghi nhãn độ lệch chuẩn, s, ở đơn vị gốc, vẽ như một dấu ngoặc một bước mỗi phía của trung bình trên một đống nhỏ. Bên dưới, hai ghi chú: một đọc độ trải không co lại khi mẫu lớn lên, với hai biểu đồ tần suất bề rộng bằng nhau; ghi chú kia đọc chia cho trung bình để so sánh giữa các thang, hệ số biến thiên, với một con chuột và một con voi nhỏ mỗi con gắn cùng một phần trăm."}
Chương trong một bức tranh. Che các nhãn và nói, với mũi tên, một độ lệch là gì; với ô giữa, vì sao các độ lệch được bình phương và phương sai là gì; với ô bên phải, độ lệch chuẩn thêm điều gì; và với hai ghi chú, vì sao độ trải giữ vững và khi nào bạn chia cho trung bình.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| phương sai | @sec:the-deviation-and-the-variance |
| độ lệch chuẩn | @sec:the-standard-deviation |
| hệ số biến thiên | @sec:comparing-spreads |

## Kí hiệu

| Kí hiệu | Nghĩa | Mục |
| --- | --- | --- |
| $\bar{x}$ | trung bình của một mẫu | @sec:the-deviation-and-the-variance |
| $s^2$ | phương sai của một mẫu, độ lệch bình phương trung bình | @sec:the-deviation-and-the-variance |
| $s$ | độ lệch chuẩn của một mẫu, căn của phương sai | @sec:the-standard-deviation |
| $n$ | số số đo trong một mẫu | @sec:the-deviation-and-the-variance |

## Nhớ lại

Gấp sách lại và trả lời ra giấy. Hai câu cuối quay về trường và tiến tới trong tập này.

::: check chk:f4-07-recall
1. Vì sao độ trải của một nhóm là một sự thật đáng báo cáo, chứ không chỉ một phiền toái?
2. Một độ lệch là gì, và vì sao các độ lệch của một tập số đo luôn cộng lại bằng không?
3. Vì sao các độ lệch được bình phương trước khi cộng, và đơn vị của phương sai là gì?
4. Độ lệch chuẩn là gì, và phần nào của một đống dữ liệu duy nhất rơi vào trong một độ lệch chuẩn quanh trung bình?
5. Độ lệch chuẩn của các cá thể có co lại khi mẫu lớn lên không? Nói thứ gì co lại.
6. Khi nào bạn sẽ dùng hệ số biến thiên thay cho độ lệch chuẩn?
7. Tính độ lệch chuẩn của bốn số này: 2, 4, 6, 8. (Chương này, và Tập S25.)
8. Một hình cho thấy một trung bình với các thanh sai số nhưng không nói các thanh là gì. Vì sao bạn không đọc được nó, và quy tắc của chương sau nào sẽ chữa điều đó? (Chương này, và Chương 8.)
:::
