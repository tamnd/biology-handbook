---
title: Những chất ức chế không cạnh tranh
source: content/M1-proteins-and-enzymes/14-blocking-an-enzyme/04-inhibitors-that-do-not-compete.md
source_hash: "7b53df06"
translator: agent:m1-ch14
reviewed_by: ""
---

Lithium là kim loại nhẹ nhất trong tất cả. Ion của nó, $\mathrm{Li^+}$, là một điện tích tròn nhỏ, và nó chẳng giống thứ gì mà một enzyme dùng làm cơ chất. Vậy mà muối của lithium làm thay đổi diễn tiến của một chứng bệnh tâm thần, rối loạn lưỡng cực, và suốt hàng chục năm người ta vẫn hỏi làm sao một thứ đơn sơ đến thế lại làm được điều ấy.

Một chỗ mà lithium tác dụng là một enzyme của não, inositol monophosphatase. Nó cắt một phosphate khỏi một vòng nhỏ giống đường, inositol phosphate, và cần một ion magnesium để làm việc đó. Năm 1980 Lawrence Hallcher và William Sherman tinh chế nó từ não bò. Lithium làm giảm tốc độ của nó còn một nửa ở \qty{0.8}{mmol/L} [@hallcher1980]. Điều bất ngờ đến khi họ thay đổi cơ chất.

## Một chất chặn cần có cơ chất

Các tốc độ theo một kiểu trong đó lithium làm được ít chừng nào inositol phosphate còn khan hiếm, và chặn mạnh khi có nhiều nó. Thêm cơ chất làm cho cái chặn *tệ hơn*. Điều ấy ngược với malonate.

Một thay đổi nhỏ trong túi đậu giải thích nó. Giả sử một chất chặn chỉ bám được khi cơ chất đã nằm sẵn trong enzyme, vì chỗ cho nó chưa hoàn chỉnh trước đó. Khi ấy mỗi hạt đỏ kéo theo những hạt đen, theo một tỉ lệ cố định. Càng thêm đỏ thì càng có nhiều đen.

::: definition def:m1-14-uncompetitive (Chất ức chế phi cạnh tranh) {lean="none: a name of a kind of molecule"}
Một **chất ức chế phi cạnh tranh** chỉ gắn vào enzyme đã giữ cơ chất của nó. Phức chất của cả ba không cho sản phẩm chừng nào chất ức chế còn gắn vào.
:::

Theo kí hiệu, số hạt đen giờ là $[\text{S}]\,[\text{I}]/K_\mathrm{i}$, nên

$$v = V_\mathrm{max}\,\frac{[\text{S}]}{K_\mathrm{M} + [\text{S}]\left(1 + [\text{I}]/K_\mathrm{i}\right)}$$ {#eq:m1-14-uncompetitive}

Ở cơ chất thấp, số hạng thứ hai của dòng dưới nhỏ, và chất ức chế hầu như không lộ ra. Ở cơ chất cao, nó chi phối, và tốc độ không bao giờ vượt quá $V_\mathrm{max}/(1 + [\text{I}]/K_\mathrm{i})$. Điều này trả lời câu hỏi thứ hai của phần mở đầu: thêm một trăm lần cơ chất lại đưa một chất chặn như thế *vào*.

Enzyme này có giải thích được điều lithium làm cho người không? Điều đó vẫn còn bỏ ngỏ. Enzyme ấy là một trong vài enzyme mà ion này làm chậm, và một bộ não còn hơn các enzyme của nó.

## Một cái hốc bên cạnh

Cách thứ ba là cách dễ phát biểu nhất. Một chất chặn ngồi trong một cái hốc của riêng nó, không quan tâm cơ chất có vào hay không, và dừng việc trong cả hai trường hợp.

::: definition def:m1-14-non-competitive (Chất ức chế không cạnh tranh) {lean="none: a name of a kind of molecule"}
Một **chất ức chế không cạnh tranh** gắn vào enzyme tự do cũng tốt như gắn vào enzyme đã có cơ chất, và dừng phản ứng trong cả hai trường hợp.
:::

Bạn đã chơi nó bằng đồng xu ở @lab:m1-14-bag-of-beans. Phần vẫn còn làm việc là $1/(1 + [\text{I}]/K_\mathrm{i})$, dù cơ chất làm gì đi nữa:

$$v = \frac{V_\mathrm{max}}{1 + [\text{I}]/K_\mathrm{i}}\cdot\frac{[\text{S}]}{K_\mathrm{M} + [\text{S}]}$$ {#eq:m1-14-non-competitive}

Một thuốc chống HIV làm việc gần như thế này. Virus mang gene của nó dưới dạng RNA và có một enzyme chép chúng thành DNA, enzyme phiên mã ngược. Các viên gạch của nó là nucleotide. Năm 1990 một nhóm ở một công ty dược mô tả nevirapine, một phân tử gồm bốn vòng nhỏ chặn enzyme này.

::: evidence ev:m1-14-pocket-next-door (Nevirapine ngồi ở đâu?)
*Câu hỏi.* Nevirapine chiếm chỗ của một nucleotide, hay nó ngồi ở nơi khác?

*Phương pháp.* Đo tốc độ chép ở vài nồng độ của một nucleotide, dGTP, và ở vài nồng độ nevirapine. Rồi nuôi tinh thể của enzyme có nevirapine trong đó. Trong một nghiên cứu thứ ba, trộn enzyme với nucleotide và theo dõi từng bước trong vòng vài phần nghìn giây.

*Đối chứng.* Các enzyme khác cũng chép gene bằng nucleotide: của các virus họ hàng ở mèo và khỉ, và của động vật có vú.

*Kết quả.* Thêm dGTP không gỡ được cái chặn. Hằng số ức chế là \qty{200}{nmol/L}. Không enzyme nào trong các enzyme kia bị chặn [@merluzzi1990]. Các tinh thể cho thấy nevirapine nằm trong một cái hốc gần trung tâm hoạt động chứ không ở trong trung tâm [@kohlstaedt1992]. Nghiên cứu nhanh cho thấy một nucleotide vẫn gắn vào, thậm chí chặt, nhưng bước nối nó vào chuỗi đã trở nên chậm [@spence1995].

*Loại trừ.* Rằng nevirapine là một nucleotide giả. Một nucleotide giả sẽ thua trong cuộc đua với nhiều dGTP, và lẽ ra nó cũng phải khớp với các enzyme họ hàng.

*Còn bỏ ngỏ.* Làm sao một thứ trong cái hốc bên cạnh lại làm chậm một bước hoá học. Các mạch bên bị xê dịch và một enzyme cứng hơn là hai lời đáp, và cả hai đều có thể đúng.
:::

Trung tâm hoạt động của các enzyme như thế thì rất giống nhau ở tất cả chúng, vì nó phải làm cùng một việc. Một cái hốc bên cạnh không làm việc gì, nên chẳng có gì giữ cho nó như cũ. Đó là một chỗ mà ta có thể đánh trúng một enzyme mà tha các họ hàng của nó. Nhưng một đột biến trong cái hốc như thế khiến virus mất ít, và một mạch bên bị đổi có thể đóng cửa với nevirapine.

## Đọc nó từ đồ thị

@fig:m1-14-three-patterns đặt ba cách cạnh nhau. Trong mỗi đồ thị, chất chặn ở gấp đôi hằng số ức chế của nó.

::: figure fig:m1-14-three-patterns {fig=m1-14-three-patterns width=1 alt="Ba đồ thị của tốc độ theo cơ chất. Xanh: không có chất chặn; cam, gạch nối: có chất chặn. Khung a, cạnh tranh: đường cam bắt đầu thấp hơn và tới gần đường xanh. Khung b, phi cạnh tranh: hai đường bắt đầu cùng nhau rồi tách ra. Khung c, không cạnh tranh: đường cam bằng một phần ba đường xanh ở mọi chỗ."}
Ba cách chặn, tính từ @eq:m1-14-competitive, @eq:m1-14-uncompetitive và @eq:m1-14-non-competitive. Xanh: không có chất chặn. Cam: chất chặn ở gấp đôi hằng số ức chế của nó. Tốc độ là một phần của tốc độ cực đại.
:::

::: compare cmp:m1-14-three-patterns (Chất chặn để lại bao nhiêu của tốc độ)
| | Cạnh tranh | Phi cạnh tranh | Không cạnh tranh |
| --- | --- | --- | --- |
| Gắn vào | enzyme trống | enzyme có cơ chất | cả hai |
| Tốc độ cực đại | như cũ | nhỏ hơn | nhỏ hơn |
| Cơ chất cho một nửa tốc độ cực đại mới | nhiều hơn | ít hơn | như cũ |
| Còn lại ở $[\text{S}] = 0.1\,K_\mathrm{M}$, với $[\text{I}] = K_\mathrm{i}$ | 52 % | 92 % | 50 % |
| Còn lại ở $[\text{S}] = K_\mathrm{M}$ | 67 % | 67 % | 50 % |
| Còn lại ở $[\text{S}] = 9\,K_\mathrm{M}$ | 91 % | 53 % | 50 % |
:::

Dòng số ở giữa là một cái bẫy. Với cơ chất ở $K_\mathrm{M}$, hai kiểu đầu để lại cùng một phần. Một lần đo ở một nồng độ không thể phân biệt chúng. Bạn cần ít nhất hai, một thấp và một cao.

Hai lời cảnh báo. Thứ nhất, cái tên luôn thuộc về một cặp, một chất chặn và *một* cơ chất. Rosuvastatin cạnh tranh với HMG-CoA, nhưng không cạnh tranh với cơ chất kia của cùng enzyme, NADPH [@holdgate2003]. Thứ hai, nhiều chất chặn thật gắn vào cả hai dạng của enzyme nhưng gắn vào một dạng tốt hơn. Chúng được gọi là kiểu hỗn hợp.

## Nó nghĩa là gì trong một tế bào

Trong một cái ống, người làm thí nghiệm đặt cơ chất. Trong một tế bào, cơ chất chảy vào từ enzyme trước đó. Khi một chất chặn cạnh tranh làm chậm enzyme, cơ chất tụ lại trước nó cho tới khi dòng chảy trở lại như cũ. Vậy tế bào có thể đẩy một chất chặn như thế sang bên, nếu nó chịu được nồng độ cao hơn. Với hai kiểu kia, chính tốc độ cực đại đã giảm. Nếu giờ nó nhỏ hơn dòng chảy thì không lượng cơ chất nào đưa dòng chảy trở lại. Cơ chất dồn ứ cho tới khi một thứ khác nhường đường (@exr:m1-14-flow-limit).

::: check chk:m1-14-two-points
Một enzyme được đo khi có và khi không có một chất mới. Ở $[\text{S}] = 0.05\,K_\mathrm{M}$ chất ấy để lại 91 % tốc độ, ở $[\text{S}] = 20\,K_\mathrm{M}$ nó để lại 34 %. Đó là kiểu chất chặn nào, và nó gắn ở đâu?
:::
