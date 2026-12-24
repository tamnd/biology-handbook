---
title: Tóm tắt
source: content/F1-biology-by-the-numbers/12-growth/summary.md
source_hash: 636afa1f
translator: agent:f1-ch12
reviewed_by: ""
---

- Tăng trưởng bằng nhân đôi có một quy tắc ngắn: sau $n$ lần nhân đôi một số ban đầu $N_0$ thành $N = N_0 \, 2^n$ (@sec:what-doubling-means). [[doubling-time]] là thời gian một lần nhân đôi mất, khoảng 20 phút cho *E. coli* trong thức ăn dồi dào, tức là ba lần nhân đôi một giờ và 72 trong một ngày.
- Nhân đôi nhanh hơn nhiều so với cảm giác, vì mỗi bước thêm nhiều bằng tất cả những bước trước nó. Một sự thật bắc cầu giữa lần nhân đôi và lũy thừa của mười: $2^{10} \approx 10^3$, nên mỗi mười lần nhân đôi nhân một con số lên khoảng một nghìn (@sec:what-doubling-means).
- Một con vi khuẩn đơn độc nhân đôi không bị chặn sẽ đạt khối lượng Trái Đất trong khoảng 132 lần nhân đôi, vì $\qty{6e24}{kg} / \qty{1e-15}{kg} = 6 \times 10^{39} \approx 2^{132}$ (@est:f1-12-earth-doublings). Ở 20 phút một lần nhân đôi đó là khoảng 44 giờ, chưa đầy hai ngày (@est:f1-12-earth-time).
- Nó không bao giờ xảy ra, vì thức ăn, chất thải và chỗ đặt ra một trần. Một bình một lít thức ăn dồi dào giữ khoảng $10^{12} \approx 2^{40}$ tế bào, nên một tế bào đơn độc cạn kiệt sau khoảng 40 lần nhân đôi, chứ không phải 132 (@est:f1-12-flask). Tăng trưởng thật theo đường cong logistic hình chữ S: một cú lên tự do, một cú bẻ, và một đỉnh bằng ở sức chứa (@sec:why-it-never-happens).
- Thời gian nhân đôi và tốc độ tăng trưởng là hai tên cho một thứ, nối bởi $t_d = \ln 2 / r$ với $\ln 2 \approx 0.69$ (@sec:doubling-time-and-rate). *E. coli* ở thời gian nhân đôi 20 phút có một tốc độ khoảng 2,1 trên giờ, lớn thêm khoảng gấp đôi chính nó mỗi giờ.
- Nhân đôi gài bẫy trí óc theo những lối đều đặn (@sec:growth-wrong-ideas): nó cảm thấy chậm nhưng nhanh, nó không bao giờ kéo dài, nó là một hình dáng chứ không phải một tốc độ, nó ít bận tâm nơi nó khởi, và nó ẩn đi cho đến cuối, như cái ao nửa đầy cho thấy vào ngày thứ hai mươi chín của nó.

@fig:f1-12-summary đặt chương lên một bức tranh.

::: figure fig:f1-12-summary {fig=f1-12-summary width=0.8 alt="Bốn khung thành một hàng nối bởi mũi tên, mỗi khung một bước đã tính từ chương. Khung thứ nhất, quy tắc, ghi số bằng khởi đầu nhân hai mũ n. Khung thứ hai, câu hỏi, cho thấy một con vi khuẩn và một quả cầu và ghi một tế bào lên khối lượng Trái Đất. Khung thứ ba, phép tính, ghi 132 lần nhân đôi, khoảng 44 giờ. Khung thứ tư, giới hạn, cho thấy một đường cong hình chữ S bằng phẳng lại ở một đường nét đứt và ghi một cái bình dừng ở khoảng 40 lần nhân đôi, sức chứa. Bức tranh cho thấy một quy tắc, nhân đôi, mang từ một câu hỏi qua một phép tính mất kiểm soát tới giới hạn luôn chặn nó lại."}
Chương trong một bức tranh. Một quy tắc, một con số nhân với $2^n$ sau $n$ lần nhân đôi, mang qua bốn bước: câu hỏi một tế bào lên khối lượng Trái Đất; phép tính, 132 lần nhân đôi hay khoảng 44 giờ; và giới hạn, nơi một cái bình thật dừng ở khoảng 40 lần nhân đôi và đường cong bằng phẳng lại ở sức chứa của nó. Che các câu trả lời và làm mỗi bước từ bước trước.
:::

## Thuật ngữ mới

Chương này cho khái niệm doubling-time cái nhà của nó, ở @sec:what-doubling-means: thời gian một lượng đang tăng cần để nhân đôi. Nó nối exponential-growth bằng một dấu chỉ tới của khái niệm tới nhà của nó ở Tập L2, chỗ tới sau trong thứ tự đọc, và gọi tên logistic-growth ở đó nữa, nên nó chỉ cho nhà một thuật ngữ của riêng nó. Các kết quả cần mang theo là quy tắc $N = N_0 \, 2^n$, 132 lần nhân đôi từ một tế bào tới Trái Đất, và giới hạn luôn chặn cú lên lại.

## Kí hiệu

| Kí hiệu | Nghĩa | Đơn vị | Mục |
| --- | --- | --- | --- |
| $N$ | một số hay lượng của một thứ đang tăng | không | @sec:what-doubling-means |
| $N_0$ | số ban đầu | không | @sec:what-doubling-means |
| $n$ | một số lần nhân đôi | không | @sec:what-doubling-means |
| $t_d$ | một thời gian nhân đôi | s | @sec:what-doubling-means |
| $r$ | một tốc độ tăng trưởng | s^{-1} | @sec:doubling-time-and-rate |

## Nhớ lại

Gấp sách lại và trả lời ra giấy. Câu cuối trở lại cái ao nửa đầy.

::: check chk:f1-12-recall
1. Sau $n$ lần nhân đôi, một số ban đầu được nhân với hệ số nào?
2. Thời gian nhân đôi của *E. coli* trong thức ăn dồi dào là bao nhiêu, tính bằng phút, lần nhân đôi một giờ và lần nhân đôi một ngày?
3. Khoảng bao nhiêu lần nhân đôi đưa một con vi khuẩn đơn độc tới khối lượng Trái Đất, và bạn được con số từ hai khối lượng nào?
4. Đó là bao lâu ở thời gian nhân đôi 20 phút?
5. Gọi tên ba giới hạn chặn một tăng trưởng như thế trong thế giới thật.
6. Khoảng bao nhiêu lần nhân đôi một bình một lít thức ăn dồi dào đưa một tế bào đơn độc, và vì sao?
7. Viết công thức nối thời gian nhân đôi và tốc độ tăng trưởng.
8. Tốc độ tăng trưởng của *E. coli* trong thức ăn dồi dào là bao nhiêu, theo trên giờ?
9. Trong một dòng mỗi cái, nói tăng trưởng mũ và tăng trưởng logistic khác nhau thế nào.
10. Một cây cỏ ao nhân đôi độ phủ của nó mỗi ngày và lấp đầy cái ao vào ngày 30. Vào ngày nào nó được phủ một nửa, và vì sao?
:::
