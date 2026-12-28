---
title: Bài tập
source: content/E1-evolution/04-where-variation-comes-from/exercises.md
source_hash: e88db3bb
translator: agent:e1-ch04
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Mọi bài đều làm bằng giấy, máy tính bỏ túi hoặc máy tính. Khi một bài cho các số đếm, hãy tính trung bình và phương sai trước khi bạn có ý kiến. Khi một bài cho một câu chuyện, hãy hỏi trước xem mỗi thuyết tiên đoán gì.

::: exercise exr:e1-04-which-account {level=1 kind=context}
Với mỗi phát biểu, hãy nói nó thuộc về thuyết tiếp xúc, thuyết sinh trưởng, hay cả hai.

1. Các tế bào con của một tế bào đề kháng cũng đề kháng.
2. Một số tế bào đề kháng trước khi có phage nào được cho vào.
3. Nếu bạn không bao giờ cho phage vào, không tế bào nào trở nên đề kháng.
4. Ít tế bào của một mẻ cấy lớn sống sót qua phage.
5. Số kẻ sống sót trong một mẻ cấy phụ thuộc vào thời điểm đột biến đến.
:::

::: exercise exr:e1-04-two-sets {level=1 kind=computation}
Đây là hai bộ, mỗi bộ năm số đếm, tự đặt ra để luyện tập. Bộ A: 2, 5, 3, 4, 6. Bộ B: 0, 0, 19, 1, 0.

1. Tính trung bình và phương sai của mỗi bộ. Chia cho số các số đếm bớt đi một.
2. Tính tỉ số phương sai trên trung bình của mỗi bộ.
3. Bộ nào có thể là các mẫu của một mẻ cấy, và bộ nào trông giống các mẻ cấy riêng?
:::

::: exercise exr:e1-04-family-size {level=1 kind=computation}
Một mẻ cấy lớn lên từ một tế bào qua mười vòng phân chia, thành 1024 tế bào. Mọi tế bào phân chia trong mỗi vòng.

1. Lúc cuối có bao nhiêu tế bào đột biến nếu một tế bào đột biến ra đời ở vòng 4 và không có đột biến nào khác?
2. Có bao nhiêu nếu nó ra đời ở vòng 10?
3. Một mẻ cấy có 256 tế bào đột biến là hậu duệ của một tế bào. Tế bào đầu tiên trong số đó ra đời ở vòng nào?
:::

::: exercise exr:e1-04-zeros-to-rate {level=1 kind=computation}
Trong một thí nghiệm tự đặt ra, 11 trong 50 mẻ cấy không có tế bào đột biến nào. Mỗi mẻ cấy có $3 \times 10^8$ tế bào.

1. Tỉ lệ mẻ cấy không có gì là bao nhiêu?
2. Tìm số đột biến trung bình trong một mẻ cấy.
3. Tìm tần số đột biến trên mỗi lần phân chia.
:::

::: exercise exr:e1-04-nineteen-cultures {level=2 kind=data}
Một thí nghiệm khác của bài báo năm 1943 có 19 mẻ cấy riêng. Số khuẩn lạc đề kháng đếm được là 0, 0, 0, 0, 8, 1, 0, 1, 0, 15, 0, 0, 19, 0, 0, 17, 11, 0, 0 [@luria1943].

1. Tính trung bình. Bình phương của các số đếm cộng lại được 1062; hãy dùng số này để tìm phương sai.
2. Tính tỉ số phương sai trên trung bình. Nó khớp với thuyết nào?
3. Mười mẫu của một mẻ cấy có trung bình 3,3 và tỉ số 1,0 trong cùng bài báo. Vì sao đây là phép so sánh đúng?
:::

::: exercise exr:e1-04-contact-none {level=2 kind=computation}
Trong thí nghiệm với 87 mẻ cấy, số tế bào đề kháng trung bình là 28,6 và 29 mẻ cấy không có tế bào nào.

1. Theo thuyết tiếp xúc, mỗi tế bào đề kháng là một sự kiện riêng. Tỉ lệ mẻ cấy không có tế bào nào sẽ là bao nhiêu?
2. Trong 87 mẻ, bạn trông đợi bao nhiêu mẻ không có tế bào nào?
3. Một người bạn nói rằng 29 số không ấy là do rủi ro khi đếm. Bạn trả lời thế nào?
:::

::: exercise exr:e1-04-prints {level=2 kind=data}
Ba bản in bằng nhung của một đĩa, tự đặt ra để luyện tập, cho thấy các khuẩn lạc đề kháng ở những vị trí sau, ghi bằng ô trên một lưới. Bản in 1: B3, C7, E2, F6, H4. Bản in 2: B3, C7, F6, H4. Bản in 3: A5, B3, C7, E2, H4.

1. Những vị trí nào khớp trên cả ba bản in, và những vị trí nào trên hai bản?
2. Các vị trí khớp nhau nói gì về đĩa đầu tiên?
3. Hãy cho hai cách hiểu về khuẩn lạc ở A5.
4. Bạn sẽ lấy tế bào từ vị trí nào của đĩa đầu tiên để tìm một chủng đề kháng?
:::

::: exercise exr:e1-04-loaded-spectrum {level=2 kind=data}
Bảng dưới đây cho 233 thay đổi cặp base của @fig:e1-04-spectrum [@lee2012].

| Thay đổi | Số trường hợp |
| --- | --- |
| G:C sang A:T | 82 |
| A:T sang G:C | 49 |
| A:T sang C:G | 38 |
| G:C sang T:A | 30 |
| A:T sang T:A | 17 |
| G:C sang C:G | 17 |

1. Mỗi loại sẽ có bao nhiêu trường hợp nếu sáu loại thường gặp như nhau?
2. Tính $\chi^2$ cho giả thuyết các loại bằng nhau. Với 5 bậc tự do, một giá trị trên 11,1 xảy ra do tình cờ trong chưa đến 5 phần trăm trường hợp.
3. Kết quả của bạn có nói rằng đột biến đáp ứng nhu cầu không? Hãy giải thích.
:::

::: exercise exr:e1-04-ages {level=2 kind=estimation}
Trong nghiên cứu Iceland, một người con có khoảng 70 đột biến mới [@jonsson2017]. Mỗi năm tuổi thêm của người cha cộng thêm 1,51, và mỗi năm tuổi thêm của người mẹ cộng thêm 0,37.

1. Hãy ước lượng chênh lệch về số đột biến mới giữa hai người con có cha 20 tuổi và 40 tuổi lúc thụ thai, với hai người mẹ cùng tuổi.
2. Hãy ước lượng chênh lệch khi mẹ 20 tuổi và 40 tuổi, với hai người cha cùng tuổi.
3. Hệ gene người mà một đứa con nhận được có khoảng $6.4 \times 10^9$ chữ cái trong hai bộ của nó. Tỉ lệ chữ cái mới trong đó là bao nhiêu?
:::

::: exercise exr:e1-04-small-tube {level=2 kind=estimation}
Một ống chứa $5 \times 10^8$ vi khuẩn sinh ra từ vài tế bào. Một thay đổi nhất định ở một chữ cái cho tính đề kháng với một phage. Xác suất của một thay đổi bất kì ở một chữ cái là $2.2 \times 10^{-10}$ mỗi lần phân chia, và một trong ba thay đổi ở chữ cái ấy là thay đổi đúng.

1. Hãy ước lượng số lần trung bình mà thay đổi đúng đã xảy ra trong ống.
2. Trong tỉ lệ bao nhiêu ống như vậy nó chưa từng xảy ra?
3. Nhiều thay đổi khác nhau có thể cho tính đề kháng với một phage. Điều này làm câu trả lời của bạn thay đổi thế nào?
:::

::: exercise exr:e1-04-wolf-numbers {level=2 kind=data}
Hãy dùng các con số của @ev:e1-04-one-wolf.

1. Tỉ lệ các vị trí có hai allele khác nhau đã giảm bao nhiêu phần trăm giữa năm 1983 và những con sói sinh từ 1985 đến 1990?
2. Phần nào của sự mất mát đã được lấy lại ở những con sói sinh từ 1991 đến 1995?
3. Tỉ lệ bao nhiêu trong 72 con sói sinh sau năm 1993 mang một allele của con sói nhập cư?
4. Vì sao phần đã lấy lại có thể giảm trở lại nếu không có kẻ nhập cư nào khác đến?
:::

::: exercise exr:e1-04-leaf-cross {level=2 kind=derivation}
Hai gene trên hai nhiễm sắc thể khác nhau cộng vào chiều dài của một chiếc lá. Mỗi allele làm tăng, $A$ hoặc $B$, cộng thêm 1 cm vào chiều dài 10 cm. Một dòng thuần là $AAbb$ và dòng kia là $aaBB$.

1. Hãy cho chiều dài lá của mỗi dòng và của cây lai giữa chúng.
2. Hãy cho chiếc lá dài nhất và ngắn nhất ở thế hệ cháu, và tỉ lệ của mỗi loại.
3. Tỉ lệ bao nhiêu trong thế hệ cháu nằm ngoài khoảng của hai dòng? Hiện tượng này gọi là gì?
:::

::: exercise exr:e1-04-equal-rounds {level=3 kind=derivation}
Một mẻ cấy lớn lên từ một tế bào qua $n$ vòng phân chia. Ở mỗi lần phân chia của một tế bào có cùng một xác suất nhỏ $u$ để một trong hai tế bào mới là tế bào đột biến.

1. Có bao nhiêu lần phân chia trong vòng $k$? Lúc cuối có bao nhiêu tế bào đột biến là hậu duệ của một tế bào đột biến ra đời ở vòng $k$?
2. Hãy chứng tỏ rằng số tế bào đột biến lúc cuối được trông đợi đến từ vòng $k$ là như nhau với mọi $k$.
3. Hãy dùng điều này để tìm số tế bào đột biến trung bình trong một mẻ cấy 27 vòng có trung bình một đột biến.
4. Từ đó hãy giải thích vì sao các đột biến sớm thì hiếm mà vẫn quan trọng đến vậy với độ phân tán.
:::

::: exercise exr:e1-04-change-the-sim {level=3 kind=computation}
Hãy làm việc với mô phỏng `luria-delbruck` trong `sims/E1/luria-delbruck/`, trên giấy hoặc trên máy tính.

1. Hãy tiên đoán tỉ lệ mẻ cấy không có tế bào đột biến với trung bình 0,3 đột biến và với trung bình 2. Nếu bạn có chương trình, hãy chạy nó với `-m 0.3` và `-m 2` rồi so sánh.
2. Hãy tiên đoán kích thước của gia đình lớn nhất có thể có với 10 vòng phân chia khi tế bào đột biến ra đời ở vòng 1. Vì sao tỉ số phương sai trên trung bình giảm khi các mẻ cấy nhỏ?
3. Hãy nêu một điều mà chương trình bỏ qua, và nói nó sẽ làm các số đếm thay đổi theo hướng nào.
:::

::: exercise exr:e1-04-news-claim {level=3 kind=context}
Một tờ báo viết: "Côn trùng trên các cánh đồng bông đã phản ứng với thuốc phun mới bằng cách thay đổi gene của chúng. Sau năm mùa hè, phần lớn chúng nay có thể phân giải được thuốc."

1. Hãy viết lại hai câu ấy sao cho chúng khớp với thuyết sinh trưởng và không khẳng định điều gì chưa được biết.
2. Hãy mô tả dữ liệu có thể phân xử giữa hai thuyết cho các côn trùng ấy. Hãy nghĩ tới những côn trùng được thu thập trước khi thuốc được dùng lần đầu và được giữ trong một bảo tàng.
3. Hãy nói mỗi thuyết tiên đoán kết quả nào cho dữ liệu của bạn.
:::
