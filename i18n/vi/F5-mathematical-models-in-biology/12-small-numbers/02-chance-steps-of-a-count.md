---
title: Các bước ngẫu nhiên của một số đếm
source: content/F5-mathematical-models-in-biology/12-small-numbers/02-chance-steps-of-a-count.md
source_hash: "9c1e058f"
translator: agent:f5-ch12
reviewed_by: ""
---

Hãy đếm RNA thông tin của một gene trong một tế bào nấm men. Có bốn. Trong nửa phút không có gì xảy ra. Rồi có năm. Một phút sau lại có bốn. Bạn thấy sự chờ đợi, rồi một bước.

Tập F1 đã cho bạn hai sự thật về một số đếm nhỏ như thế: độ tản của nó gần bằng căn bậc hai của trung bình, và một số tế bào không chứa cái nào. Phần này dựng quy tắc nằm sau chúng.

## Từ dòng chảy đến xác suất

Chương 3, Tốc độ thay đổi, mô tả một thứ được tạo ra với tốc độ đều đặn và bị mất theo tỉ lệ với lượng đang có:

$$ \frac{dn}{dt} = k - g\,n . $$ {#eq:f5-12-smooth}

Ở đây $n$ là số lượng lúc này, $k$ là số lượng được tạo ra trong một đơn vị thời gian, và $g$ là tốc độ mất của mỗi cái. Con số ổn định ở nơi tạo ra và mất đi bằng nhau, tại $n = k/g$. Một [[rate-equation|phương trình tốc độ]] như thế cho phép $n$ nhận mọi giá trị, 3,7 cũng như 4.

Bây giờ cho $n$ là một số đếm. Với $k = 0.4$ trong một phút, gene không tạo ra 0,4 RNA thông tin mỗi phút, mà tạo ra khoảng 40 trong 100 phút. Vì thế ta đọc $k$ như một xác suất: trong một khoảng ngắn $dt$, một RNA thông tin được tạo ra với xác suất $k\,dt$. Trong 0,1 phút, xác suất ấy là 0,04.

Sự mất đi cũng vậy. Mỗi RNA thông tin có xác suất $g\,dt$ bị phá huỷ trong khoảng $dt$. Với $g = 0.1$ trong một phút, một RNA thông tin tồn tại trung bình 10 phút. Cái nào trong $n$ RNA thông tin cũng có thể là cái mất tiếp theo, nên xác suất để một trong số chúng mất đi là $g\,n\,dt$. @fig:f5-12-box-of-chances cho thấy cả hai cách vẽ.

::: figure fig:f5-12-box-of-chances {fig=f5-12-box-of-chances width=0.95 alt="Ô a, một dòng chảy: một ô ghi số RNA thông tin, với một mũi tên vào ghi k và một mũi tên ra ghi g n. Ô b, các bước ngẫu nhiên: năm hình tròn có các số từ 2 đến 6. Các mũi tên lên ghi k d t. Các mũi tên trở lại ghi từ 3 g d t đến 6 g d t."}
Cùng một quá trình được vẽ hai lần. (a) Như một dòng chảy: một ô có một mũi tên vào và một mũi tên ra. (b) Như các xác suất: số đếm nhảy giữa các số nguyên. Chỉ có xác suất nhảy xuống tăng theo số đếm.
:::

::: model mod:f5-12-birth-and-death (Tạo ra và mất đi một cách ngẫu nhiên) {lean="none: a list of assumptions about a count, not a statement of mathematics"}
*Giả định.* Số đếm $n$ là một số nguyên, từ 0 trở lên. Trong một khoảng ngắn $dt$, nó tăng một với xác suất $k\,dt$, và giảm một với xác suất $g\,n\,dt$. Không bao giờ có hai bước rơi vào cùng một khoảng ngắn. Chỉ số đếm đang có lúc này quyết định các xác suất. Các số $k$ và $g$ giữ nguyên.

*Mô hình bỏ qua điều gì.* Tế bào không lớn lên và không phân chia. Gene không ngủ rồi thức, và RNA thông tin không già đi.

*Điều gì sẽ cho thấy mô hình sai.* RNA thông tin đến theo chùm.
:::

Mỗi bước trong tế bào đều có nguyên nhân. Ta bỏ qua các nguyên nhân và chỉ giữ lại việc bước ấy xảy ra thường đến mức nào.

## Một bảng tính tay

Lấy $k = 0.4$ và $g = 0.1$ trong một phút, và một khoảng ngắn $dt = 0.1$ phút. Bạn hãy tự tính hai hàng đầu.

| Số RNA thông tin lúc này | Xác suất bước lên | Xác suất bước xuống | Xác suất không có gì xảy ra |
| --- | --- | --- | --- |
| 0 | 0,04 | 0 | 0,96 |
| 2 | 0,04 | 0,02 | 0,94 |
| 4 | 0,04 | 0,04 | 0,92 |
| 8 | 0,04 | 0,08 | 0,88 |

Với 0 RNA thông tin thì không có gì để mất, nên số đếm không bao giờ xuống dưới không. Với 4 RNA thông tin, tức mức ổn định $k/g$, bước lên và bước xuống dễ xảy ra như nhau. Với 8 RNA thông tin, bước xuống dễ xảy ra gấp đôi bước lên. Không có lực nào kéo số đếm về 4. Trên 4, nó đi xuống nhiều hơn đi lên, và chỉ có thế.

Ở mức ổn định, phương trình trơn nói rằng không có gì thay đổi. Trong mô hình có may rủi, số đếm đang ở 4 vẫn có xác suất 0,08 để dịch chuyển trong mỗi 0,1 phút.

::: definition def:f5-12-demographic-stochasticity (Biến động ngẫu nhiên sinh tử) {lean="none: a term of biology, not a statement of mathematics"}
**Biến động ngẫu nhiên sinh tử** là sự thay đổi của một con số do may rủi của từng lần sinh và từng lần chết, khi mọi cá thể có cùng các xác suất và gặp cùng điều kiện. Đó có thể là con vật, tế bào hoặc phân tử.
:::

Với phân tử, người ta thường nói "độ nhiễu nội tại", tức phần riêng trong @sec:two-colours-in-one-cell. Một năm khô hạn tác động đến mọi con vật cùng lúc là chuyện khác.

## Trung bình làm gì

Các xác suất có còn cho phương trình cũ không? Hãy lấy một đám đông tế bào, tất cả có cùng $k$ và $g$, và hỏi số đếm trung bình trên cả đám. Viết $\langle n \rangle$ cho trung bình này.

::: derivation der:f5-12-mean (Trung bình trên nhiều tế bào tuân theo phương trình trơn) {lean="none: a mean over many cells, written out here"}
Trong khoảng ngắn $dt$, thay đổi kì vọng của một tế bào có $n$ RNA thông tin là mỗi bước nhân với xác suất của nó, $(+1)\,k\,dt + (-1)\,g\,n\,dt = (k - g\,n)\,dt$. Bây giờ lấy trung bình trên mọi tế bào của đám đông. Số $k$ như nhau ở mọi tế bào, và trung bình của $g\,n$ bằng $g$ nhân với trung bình của $n$. Vậy trung bình thay đổi một lượng $(k - g\,\langle n \rangle)\,dt$. Chia cho $dt$:

$$ \frac{d\langle n \rangle}{dt} = k - g\,\langle n \rangle . $$ {#eq:f5-12-mean}
:::

Đây là @eq:f5-12-smooth với trung bình đứng ở chỗ của con số. Vậy phương trình trơn không sai. Nó nói về trung bình của nhiều tế bào, và không tế bào nào phải đi theo nó.

::: pitfall
Điều này đúng vì sự mất đi là một đường thẳng theo $n$. Với một sự mất đi như $g\,n^2$ thì không đúng, vì trung bình của bình phương không phải là bình phương của trung bình.
:::

::: check chk:f5-12-chance-of-a-minute
Một gene có $k = 0.4$ trong một phút. Một người bạn nói rằng xác suất tạo ra một RNA thông tin trong 5 phút là $0.4 \times 5 = 2$. Sai ở đâu?
:::

::: check chk:f5-12-at-rest-but-moving
Một tế bào đã đạt tới mức ổn định, và nó chứa 4 RNA thông tin. Một giờ nữa nó có chứa 4 RNA thông tin không? Trong mô hình có may rủi, "ổn định" nghĩa là gì?
:::
