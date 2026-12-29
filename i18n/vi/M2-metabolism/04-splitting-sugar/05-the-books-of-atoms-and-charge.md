---
title: Sổ sách của nguyên tử và điện tích
source: content/M2-metabolism/04-splitting-sugar/05-the-books-of-atoms-and-charge.md
source_hash: "07fa4409"
translator: agent:m2-ch04
reviewed_by: ""
---

Một cửa hàng có một cuốn sổ, mỗi loại hàng một dòng. Tối nào chủ cửa hàng cũng ghi những gì đã vào bằng dấu cộng và những gì đã ra bằng dấu trừ. Nếu cuốn sổ không khớp với kệ hàng thì có một chỗ sai. Một con đường chuyển hoá cũng có thể có một cuốn sổ như thế. Nó tìm ra những lỗi mà mắt không thấy. Và nó cho biết tế bào không bao giờ thay đổi được điều gì bằng cách cho các phản ứng chạy nhanh hơn hay chậm hơn.

## Một bảng cho ba bước

Hãy lấy ba bước đầu. Cho mỗi chất một hàng và mỗi bước một cột. Viết $-1$ khi một bước dùng một phân tử của chất ấy, $+1$ khi nó làm ra một phân tử, và 0 khi nó không đụng tới chất ấy.

| Chất | Bước 1 | Bước 2 | Bước 3 |
| --- | --- | --- | --- |
| glucose | −1 | 0 | 0 |
| glucose 6-phosphate | +1 | −1 | 0 |
| fructose 6-phosphate | 0 | +1 | −1 |
| fructose 1,6-bisphosphate | 0 | 0 | +1 |
| ATP | −1 | 0 | −1 |
| ADP | +1 | 0 | +1 |
| $\mathrm{H^+}$ | +1 | 0 | +1 |

Một cột là một phản ứng. Một hàng là cuộc đời của một chất: glucose 6-phosphate được làm ra ở bước 1 và bị dùng ở bước 2.

::: definition def:m2-04-matrix (Ma trận tỉ lượng) {lean="none: the name of a table; the statement that uses it stands below"}
**Ma trận tỉ lượng** là một bảng có một hàng cho mỗi chất và một cột cho mỗi phản ứng. Con số $N_{ij}$ ở hàng $i$ và cột $j$ cho biết bao nhiêu phân tử của chất $i$ được làm ra khi phản ứng $j$ chạy một lần. Nó âm khi các phân tử ấy bị dùng đi.
:::

## Phép thử

Bây giờ hãy kiểm tra phosphorus ở bước 1. Glucose 6-phosphate có một nguyên tử phosphorus, ATP có ba và ADP có hai. Nhân mỗi con số của cột với số nguyên tử, rồi cộng lại:

$$(-1) \times 0 + (+1) \times 1 + (-1) \times 3 + (+1) \times 2 + (+1) \times 0 = 0.$$

Tổng bằng không, nên không có phosphorus nào được tạo ra hay mất đi. Bạn có thể làm y như thế với carbon, với hydrogen và với điện tích. Ở đây các số nguyên tử ấy được gọi là *trọng số*.

*Điện tích của bước 1.* Các điện tích là 0, $-2$, $-4$, $-3$ và $+1$ cho glucose, glucose 6-phosphate, ATP, ADP và một proton. Tổng là $-2 + 4 - 3 + 1 = 0$. Bỏ proton đi thì tổng là $-1$: cuốn sổ đã tìm ra một lỗi. Nhiều cuốn sách cố ý bỏ proton đi. Trong chương này chúng ta viết nó ra.

## Cái gì ở lại, dù các enzyme làm gì

Trọng số không nhất thiết phải là số nguyên tử. Hãy lấy trọng số 1 cho ATP và 1 cho ADP, và 0 cho mọi thứ khác. Ở bước 1 tổng là $-1 + 1 = 0$. Ở bước 2 nó là 0, và ở bước 3 lại là $-1 + 1 = 0$. Mệnh đề tiếp theo nói rằng chừng ấy là đủ để tổng ấy ở lại nguyên vẹn.

::: proposition prop:m2-04-totals-that-stay (Những tổng ở lại)
Cho các chất $i = 1, \dots, m$ có lượng $n_i(t)$, và cho các lượng ấy chỉ thay đổi bởi các phản ứng $j = 1, \dots, r$ của một ma trận tỉ lượng có các phần tử $N_{ij}$. Cho $w_1, \dots, w_m$ là các trọng số với
$$\sum_{i} w_i N_{ij} = 0 \quad \text{for each reaction } j.$$
Khi ấy tổng $W(t) = \sum_i w_i\, n_i(t)$ là như nhau ở mọi thời điểm, dù tốc độ của các phản ứng là bao nhiêu.
:::

Nói bằng lời: những trọng số làm cho mỗi cột cộng lại bằng không thuộc về một thứ mà con đường không thay đổi được.

::: proof
Gọi $x_j(t)$ là số lần phản ứng $j$ đã chạy từ lúc đầu tới thời điểm $t$, lấy số lần chạy tới trừ số lần chạy lui, tính bằng mol. Mỗi lần chạy của phản ứng $j$ thay đổi lượng chất $i$ đi $N_{ij}$. Không có gì khác thay đổi nó, nên
$$n_i(t) = n_i(0) + \sum_j N_{ij}\, x_j(t).$$
Nhân với $w_i$ và cộng qua mọi chất:
$$W(t) = \sum_i w_i\, n_i(0) + \sum_i \sum_j w_i N_{ij}\, x_j(t) = W(0) + \sum_j \Big( \sum_i w_i N_{ij} \Big) x_j(t).$$
Ở bước thứ hai chỉ có thứ tự cộng là thay đổi. Theo giả thiết, mỗi dấu ngoặc bằng không. Vậy $W(t) = W(0)$, và mỗi phản ứng đã chạy nhanh bao nhiêu, theo chiều nào, đều không quan trọng.
:::

Mệnh đề này cần một cuốn sổ khép kín: không có gì đi qua màng, và không phản ứng nào khác đụng tới các chất ấy. Trong một tế bào sống, lần nào bạn cũng phải hỏi xem điều đó có đúng không.

## Cả mười bước

@fig:m2-04-matrix cho thấy toàn bộ cuốn sổ: 18 chất và mười bước. Các con số lấy từ hai cơ sở dữ liệu công cộng, Rhea cho các phản ứng [@bansal2022] và ChEBI cho công thức và điện tích [@malik2026]. Cả mười cột đều qua được phép thử với carbon, hydrogen, nitrogen, oxygen, phosphorus, sulfur và điện tích.

::: figure fig:m2-04-matrix {fig=m2-04-matrix width=0.95 alt="Một bảng 18 hàng là các chất, và mười cột là các bước. Chấm tròn đặc nghĩa là một bước làm ra một phân tử, chấm tròn rỗng nghĩa là nó dùng một phân tử. Từ glucose tới pyruvate, các chấm tạo thành một cầu thang từ góc trên bên trái xuống góc dưới bên phải. Phía dưới là ATP, ADP, phosphate, NAD, NADH, proton và nước. Hàng của ATP và hàng của ADP soi gương nhau, và hàng của NAD và NADH cũng vậy."}
Ma trận tỉ lượng của đường phân. Chấm tròn đặc là $+1$, chấm tròn rỗng là $-1$, và ô trống là 0. Cầu thang chính là con đường: bước này làm ra cái gì thì bước sau dùng cái ấy. Hãy nhìn các cặp hàng soi gương nhau.
:::

ATP tăng ở chỗ ADP giảm, và NAD giảm ở chỗ NADH tăng. Mỗi cặp là một tổng ở lại. Vậy tự một mình, con đường này chỉ biết dồn NAD sang NADH. Một tế bào có ít NAD sẽ cạn NAD, và điều này suy ra từ việc đếm, trước khi bạn biết bất cứ tốc độ nào.

::: example ex:m2-04-how-often (Mỗi bước phải chạy bao nhiêu lần?)
Ta muốn mọi chất nằm giữa glucose và pyruvate đều hoà: làm ra bao nhiêu thì dùng bấy nhiêu. Bước 1 chạy một lần.

*Từng hàng một.* Glucose 6-phosphate hoà khi bước 2 chạy một lần. Tương tự, bước 3 và 4 chạy một lần. Dihydroxyacetone phosphate được làm ra một lần ở bước 4, nên bước 5 chạy một lần. Glyceraldehyde 3-phosphate bây giờ được làm ra một lần ở bước 4 và một lần ở bước 5. Vậy bước 6 phải chạy $1 + 1 = 2$ lần, và rồi bước 7 đến 10 cũng chạy hai lần.

*ATP.* $-1 - 1 + 2 + 2 = 2$.

Không ai bảo cho ma trận biết rằng chuỗi bị cắt ở giữa. Hai chữ "hai lần" tự hiện ra từ các hàng.
:::

::: simulation sim:m2-04-balance (Mười bước giữ nguyên các nguyên tử) {sim=balance}
Chương trình `balance` viết mười bước của đường phân thành một ma trận số nguyên, với 18 chất và 10 cột. Nó nhân ma trận với một bảng gồm các nguyên tố và điện tích, theo công thức của cơ sở dữ liệu Rhea ở pH 7,3. Cả mười bước đều cân bằng. Rồi nó hỏi mỗi bước phải chạy bao nhiêu lần để không chất nào ứ lại giữa glucose và pyruvate. Ma trận trả lời là 1 cho các bước từ 1 đến 5 và 2 cho các bước từ 6 đến 10, vì aldolase cắt phân tử đường làm đôi. Phương trình chung cũng hiện ra: một glucose, 2 ADP, 2 phosphate và 2 NAD trở thành 2 pyruvate, 2 ATP, 2 NADH, 2 H⁺ và 2 nước. Chương trình còn tìm những tổng mà không bước nào làm thay đổi, như ATP cộng ADP và NAD cộng NADH. Nó ghi các bảng vào `sims/M2/balance/out/`.

*Điều nó bỏ qua.* Ma trận nói điều gì có thể xảy ra chứ không nói nhanh chậm ra sao. Nó không có enzyme, không có năng lượng tự do và không có lượng chất. Các tổng chỉ giữ nguyên khi mười bước này là những phản ứng duy nhất, mà một tế bào sống còn nhiều phản ứng khác. Mỗi chất có một công thức, dù dung dịch thật chứa cả những dạng thừa hay thiếu một proton.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./M2/balance -forget 6`. Bây giờ bước 6 thiếu mất proton của nó. Chương trình thấy 32 nguyên tử hydrogen ở bên trái và 31 ở bên phải, điện tích $-5$ so với $-6$, và nó dừng lại. Sau đó hãy chạy với `-all`. Nó in ra tất cả 21 tổng không thể rút ngắn hơn. Hãy chọn một tổng dài và tự tay theo nó qua mười bước.
:::

## Tự kiểm tra cơ sở dữ liệu

::: lab lab:m2-04-ten-steps-in-rhea (Mười bước có cân bằng không?) {kind=data data=glycolysis-balance minutes=45}
*Câu hỏi.* Mỗi phản ứng trong mười phản ứng của đường phân có cân bằng về nguyên tử và điện tích không, khi viết như một cơ sở dữ liệu công cộng viết?

*Dự đoán của bạn.* Ở những bước nào bạn chờ đợi có một proton ở một bên?

*An toàn.* Bạn cần giấy, bút chì và một máy tính. Ở đây không có gì nguy hiểm.

*Bạn cần.* Bảng `steps.csv` của bộ dữ liệu cho số Rhea của từng bước, chẳng hạn RHEA:17825 cho bước 1. Bảng `compounds.csv` cho công thức và điện tích của từng chất ở pH 7,3.

*Các bước.*

1. Mở trang của Rhea và gõ số của bước 1. Chép phương trình ra.
2. Rhea không phải lúc nào cũng viết một phản ứng theo chiều của tế bào. Hãy đảo nó lại nếu cần.
3. Điền một bảng có một dòng cho mỗi chất: C, H, O, P, và điện tích. Cộng từng bên, rồi so sánh.
4. Làm tương tự với bước 6, 9 và 10.
5. Bây giờ hãy dùng tệp dữ liệu. Viết một công thức trong bảng tính, hoặc một chương trình ngắn, để tính tổng cho cả mười bước.

| Bước 6 | C | H | O | P | Điện tích |
| --- | --- | --- | --- | --- | --- |
| glyceraldehyde 3-phosphate | 3 | 5 | 6 | 1 | −2 |
| phosphate | 0 | 1 | 4 | 1 | −2 |
| 1,3-bisphosphoglycerate | 3 | 4 | 10 | 2 | −4 |

*Từ các số đếm tới một câu trả lời.* Ở bước 6, bên trái có nhiều hơn hai nguyên tử hydrogen, và điện tích hai bên bằng nhau. NAD lấy một hydrogen cùng hai electron, và một proton được thả tự do. Tính cả chúng thì hai bên khớp nhau.

*Điều gì có thể sai.* Công thức phụ thuộc vào pH. Cơ sở dữ liệu chọn một dạng cho mỗi chất rồi viết các proton cho khớp.

*Dọn dẹp.* Đóng tệp lại.

*Tiếp theo.* Hãy thử một bước của Chương 6, Chu trình Krebs, theo cùng cách.
:::

Cuốn sổ nói điều gì có thể xảy ra và điều gì không thể. Nó không nói một bước chạy theo chiều nào, hay nhanh đến đâu. Muốn biết điều đó, chúng ta cần các lượng có trong một tế bào thật.

::: check chk:m2-04-missing-row
Ai đó viết bước 9 là "2-phosphoglycerate cho phosphoenolpyruvate" và quên mất nước. Phép thử cho thấy thiếu những nguyên tử nào? Điện tích có cho thấy điều đó không?
:::
