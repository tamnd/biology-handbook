---
title: Tóm tắt
source: content/F4-experiments-and-statistics/10-the-p-value/summary.md
source_hash: b6b788c7
translator: agent:f4-ch10
reviewed_by: ""
---

- Giá trị p là cơ hội, tính dựa trên giả định phép điều trị chẳng làm gì, của một kết quả xa cái không-hiệu-ứng ít nhất bằng cái bạn thấy (@def:f4-10-p-value). Trong phép xáo của Chương 9 nó là tỉ lệ các khoảng cách đã xáo vươn xa số không ít nhất bằng khoảng cách thật, cái đuôi của phân phối không (@sec:what-the-p-value-is). Một giá trị p nhỏ nói dữ liệu khớp kém với không có hiệu ứng; một cái lớn không cho lí do nào để loại bỏ không có hiệu ứng.
- Một giá trị p không phải cơ hội phép điều trị chẳng làm gì, không phải cơ hội kết quả là may rủi, và không phải một thước đo hiệu ứng lớn bao nhiêu (@sec:what-it-is-not). Hai lỗi đầu tráo cơ hội của dữ liệu với điều kiện không có hiệu ứng lấy cơ hội không có hiệu ứng với điều kiện dữ liệu, một xác suất có điều kiện đọc ngược. Nên bạn báo cáo cỡ hiệu ứng và khoảng của nó bên cạnh giá trị p, không bao giờ chỉ mình giá trị p.
- Mức ý nghĩa, viết $\alpha$, là giá trị p lớn nhất bạn đồng ý gọi là đáng ngạc nhiên, đặt trước khi bạn nhìn dữ liệu (@def:f4-10-significance-level). Một kết quả có ý nghĩa thống kê khi $p \le \alpha$, điều này chỉ nghĩa là nó đã vượt vạch, không phải hiệu ứng lớn, quan trọng hay đã được chứng minh. Vạch 0,05 là một quy ước của Fisher, không phải một định luật của tự nhiên, và phải được cố định từ trước để dữ liệu không thể chọn vạch hợp với chúng (@sec:the-line-you-draw).
- Một phép thử có thể mắc hai sai lầm. Một sai lầm loại I là một báo động giả, gọi một phép điều trị đã chết là có ý nghĩa, và tỉ lệ của nó nhiều nhất bằng $\alpha$ (@def:f4-10-type-i-error, @prop:f4-10-false-alarms). Một sai lầm loại II là một hiệu ứng bị bỏ sót, gọi một phép điều trị còn sống là không có ý nghĩa, và tỉ lệ của nó tùy hiệu ứng, độ trải và cỡ mẫu (@def:f4-10-type-ii-error). Dời vạch đánh đổi cái này lấy cái kia; chỉ thêm dữ liệu mới hạ cả hai cùng lúc (@sec:two-kinds-of-mistake).
- Khi ý tưởng được thử hiếm khi là thật, một phần đáng ngạc nhiên trong các kết quả có ý nghĩa là sai, ngay cả với vạch giữ ở 0,05, bởi nhiều ý tưởng đã chết cho nhiều báo động giả hơn số phát trúng thật mà vài ý tưởng thật cho (@sec:the-base-rate). Tỉ lệ nền này là cái giá trị p không thể thấy, nên một kết quả có ý nghĩa đơn lẻ từ một tỉ lệ nền thấp cần một lần lặp trước khi bạn tin nó.

@fig:f4-10-summary đặt cả chương lên một bức tranh.

::: figure fig:f4-10-summary {fig=f4-10-summary width=0.9 alt="Một bức tranh duy nhất của cả chương. Ở giữa một phân phối không hình gò với cả hai đuôi tô bóng, mang nhãn giá trị p là tỉ lệ đuôi nếu phép điều trị chẳng làm gì. Một đường thẳng đứng cắt mỗi đuôi, mang nhãn vạch alpha bạn vẽ trước khi nhìn. Về một bên một lưới hai nhân hai nhỏ đánh dấu hai sai lầm, một báo động giả và một hiệu ứng bị bỏ sót. Phía dưới, một cái cây ngắn tách một hộp phép thử thành các phát trúng thật và báo động giả, mang nhãn một hiệu ứng hiếm nghĩa là nhiều kết quả có ý nghĩa là sai. Một dải băng chạy ngang trên đỉnh đọc giá trị p là gì, và không là gì."}
Cả chương trên một bức tranh. Hãy che các nhãn và nói cái đuôi tô bóng là gì, đường thẳng đứng là gì và bạn vẽ nó khi nào, ô nào của lưới là một báo động giả và ô nào là một hiệu ứng bị bỏ sót, và vì sao cái cây có thể kết thúc với nhiều báo động giả hơn phát trúng thật.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| giá trị p | @sec:what-the-p-value-is |
| mức ý nghĩa | @sec:the-line-you-draw |
| sai lầm loại I | @sec:two-kinds-of-mistake |
| sai lầm loại II | @sec:two-kinds-of-mistake |

## Kí hiệu

| Kí hiệu | Nghĩa | Mục |
| --- | --- | --- |
| $p$ | giá trị p, tỉ lệ đuôi của phân phối không | @sec:what-the-p-value-is |
| $\alpha$ | mức ý nghĩa, vạch bạn vẽ trước khi nhìn | @sec:the-line-you-draw |

## Nhớ lại

Hãy gấp sách và trả lời ra giấy. Câu cuối đi tiếp trong tập này.

::: check chk:f4-10-recall
1. Hãy nêu trong một câu giá trị p là gì, gọi tên giả định nó được tính dưới đó.
2. Hãy kể ba điều một giá trị p không phải.
3. Mức ý nghĩa là gì, và vì sao bạn phải đặt nó trước khi nhìn dữ liệu?
4. Hãy gọi tên hai kiểu sai lầm một phép thử có thể mắc, và nói mỗi cái xảy ra trong trạng thái nào của thế giới.
5. Vì sao một kết quả có ý nghĩa có thể sai ngay cả khi vạch được giữ ở 0,05?
6. Vì sao bạn báo cáo cỡ hiệu ứng và khoảng của nó bên cạnh giá trị p? (Chương này, nhìn tới phép thử hai nhóm của Chương 11.)
:::
