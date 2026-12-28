---
title: Một thế hệ, tính bằng tay
source: content/E1-evolution/06-how-selection-moves-a-trait/01-one-generation-by-hand.md
source_hash: 3ea894b8
translator: agent:e1-ch06
reviewed_by: ""
---

Sand Hills ở Nebraska là những cồn cát thạch anh nhạt màu, còn vùng đất quanh đó có đất sẫm. Chuột nai *Peromyscus maniculatus* sống ở cả hai nơi. Chuột trên cồn cát có lông nhạt hơn chuột trên đất sẫm, và ban đêm cú săn chuột ở cả hai nơi. Màu lông có làm thay đổi cơ hội sống không, và điều đó có làm thay đổi tỉ lệ các allele không?

Một nhóm nhà sinh học không chờ tự nhiên trả lời. Họ dùng những khu rào lớn ngoài trời, ba khu trên đất sẫm và ba khu trên đất nhạt, rồi thả chuột hoang của cả hai kiểu vào mỗi khu [@barrett2019].

::: evidence ev:e1-06-pens (Màu đất có quyết định bộ lông nào sống sót không?)
*Câu hỏi.* Chuột có bộ lông của nơi mình ở có sống sót tốt hơn chuột có bộ lông của nơi kia không, và một allele của gene quy định lông có đổi tỉ lệ không?

*Phương pháp.* Nhóm nghiên cứu bắt 481 con chuột nai trên đất sẫm và đất nhạt. Họ thả 75 đến 100 con vào mỗi khu trong sáu khu rào, một nửa đến từ mỗi loại đất. Họ đọc DNA của từng con ở gene *Agouti*, gene có tác động lên màu lông. Sau khoảng ba tháng, họ bắt lại những con còn sống [@barrett2019].

*Đối chứng.* Mỗi khu trên đất sẫm có khu tương ứng trên đất nhạt, với cùng hỗn hợp chuột và cùng loại rào. Nếu việc bắt chuột, hàng rào hay thức ăn đã sàng lọc chuột, thì hai loại khu sẽ sàng lọc theo cùng một kiểu.

*Kết quả.* Ở cả hai loại khu, chuột đến từ đất có màu đó sống sót tốt hơn. Một allele của *Agouti*, đi kèm với lông nhạt hơn, bắt đầu ở gần 26 phần trăm trong các khu đất sẫm. Tỉ lệ của nó giảm ở cả ba khu này, trung bình khoảng 7 điểm phần trăm. Trong các khu đất nhạt, tỉ lệ của nó gần như giữ nguyên.

*Loại trừ.* Nó loại trừ ý rằng allele lông nhạt có hại ở mọi nơi, vì allele này không giảm ở các khu đất nhạt. Cả ba khu đất sẫm dịch chuyển cùng một hướng, điều đó cũng làm cách giải thích bằng ngẫu nhiên yếu đi, dù không loại trừ hẳn nó.

*Còn bỏ ngỏ.* Chuột không sinh sản trong thí nghiệm này, nên nó đo sự sống sót chứ không đo số con. Vì sao tỉ lệ không tăng ở các khu đất nhạt thì chưa rõ.
:::

Vậy là một tỉ lệ đã dịch 7 điểm trong một mùa. Để thấy một con số như thế nảy sinh ra sao, hãy tạm để những con chuột thật sang một bên và lấy một quần thể với những con số tròn, bịa ra.

## Theo dấu các bản sao

Hãy hình dung một quần thể chuột lớn trên đất sẫm. Bộ lông phụ thuộc vào một gene có hai allele, $A$ và $a$, và mỗi bản sao của $A$ làm lông sẫm thêm một chút. Trong đám chuột mới sinh, cứ 10 bản sao thì có 4 bản là $A$. Ta viết $p$ cho tỉ lệ của $A$ và $q$ cho tỉ lệ của $a$, nên $p = 0.4$ và $q = 0.6$. Hai tỉ lệ luôn cộng lại bằng 1.

Bố mẹ của chúng giao phối ngẫu nhiên, nghĩa là không phụ thuộc vào gene này. Khi đó một con chuột mới sinh giống như hai lần rút từ một cái túi lớn, trong đó cứ 10 hạt cườm thì có 4 hạt sẫm. Cả hai hạt đều sẫm với xác suất $0.4 \times 0.4 = 0.16$. Cả hai đều nhạt với xác suất $0.6 \times 0.6 = 0.36$. Mỗi loại một hạt có xác suất $0.4 \times 0.6 + 0.6 \times 0.4 = 0.48$, vì hạt sẫm có thể ra trước hoặc ra sau. Tập E2 nghiên cứu quy tắc này dưới tên Hardy và Weinberg.

Bây giờ lũ cú đến. Giả sử trong mỗi trăm con chuột $AA$ có 75 con sống đến lúc sinh sản, trong mỗi trăm con $Aa$ có 50 con, và trong mỗi trăm con $aa$ có 25 con. @fig:e1-06-one-generation theo dõi 1000 con chuột mới sinh, và bảng cho các số đếm.

::: figure fig:e1-06-one-generation {fig=e1-06-one-generation width=1 alt="Bốn khung từ trái sang phải. Khung a, chuột mới sinh: một cột 1000 con chuột chia thành 160 AA, 480 Aa và 360 aa. Khung b, tỉ lệ sống: 75, 50 và 25 con trong mỗi trăm ở lại. Khung c, còn sống: một cột ngắn hơn gồm 450 con chuột chia thành 120 AA, 240 Aa và 90 aa. Khung d, các bản sao: một cột đầy gồm 900 bản sao, trong đó 480 là A và 420 là a, với một vạch cho thấy tỉ lệ của A đi từ 0,40 lên 0,53."}
Một thế hệ chọn lọc ở 1000 con chuột, một ví dụ với các con số bịa ra. (a) Chuột mới sinh. (b) Phần của mỗi kiểu gene sống đến lúc sinh sản. (c) Những con còn sống. (d) Các bản sao gene của chúng, mỗi con hai bản. Đường đứt đánh dấu tỉ lệ cũ của $A$, 0,40, và đường liền đánh dấu tỉ lệ mới, 0,53.
:::

| Bước | $AA$ | $Aa$ | $aa$ | Tất cả |
| --- | --- | --- | --- | --- |
| chuột mới sinh | 160 | 480 | 360 | 1000 |
| phần sống sót | 0,75 | 0,50 | 0,25 | |
| chuột sinh sản | 120 | 240 | 90 | 450 |
| bản sao $A$ ở chúng | 240 | 240 | 0 | 480 |
| bản sao $a$ ở chúng | 0 | 240 | 180 | 420 |

Những con sống sót mang 900 bản sao, và 480 bản trong đó là $A$. Tỉ lệ mới là 480 chia cho 900, tức 0,533. Trước khi cú đến, tỉ lệ là 0,400. Vậy tỉ lệ của $A$ tăng 0,133 trong một thế hệ. Khi những con sống sót giao phối ngẫu nhiên và mỗi con để lại số con như nhau, đàn con của chúng bắt đầu với tỉ lệ này.

Hãy để ý điều *không* xảy ra. Không con chuột nào đổi bộ lông, và không allele nào biến thành allele khác. Chuột lông nhạt để lại ít bản sao hơn, và toàn bộ sự việc là thế.

## Giá trị thích nghi trên một thang do bạn chọn

Chương 5 định nghĩa [[fitness]] bằng số con mà một cá thể để lại. Trong ví dụ này nó là xác suất sống sót, vì mọi con sống sót đều sinh sản như nhau. Với tỉ lệ của một allele, chỉ có *tỉ số* giữa các giá trị thích nghi là quan trọng. Nếu một năm dễ chịu hơn làm cả ba tỉ lệ sống tăng gấp đôi, mỗi kiểu gene sẽ có số con sống sót gấp đôi, và mọi tỉ lệ vẫn ra như cũ.

Vậy hãy chọn một kiểu gene làm chuẩn, cho nó giá trị 1, rồi chia các kiểu khác cho giá trị thích nghi của nó. Kết quả là giá trị thích nghi tương đối, viết bằng chữ $w$. Hai chữ số nhỏ sau chữ cái cho biết kiểu gene có những allele nào: 11 là $AA$, 12 là $Aa$ và 22 là $aa$. Khi lấy $Aa$ làm chuẩn,
$$ w_{11} = \frac{0.75}{0.50} = 1.5, \qquad w_{12} = \frac{0.50}{0.50} = 1, \qquad w_{22} = \frac{0.25}{0.50} = 0.5. $$

::: definition def:e1-06-mean-fitness (Giá trị thích nghi trung bình) {lean="none: a name for the weighted mean that prop:e1-06-allele-change writes out"}
**Giá trị thích nghi trung bình** $\bar{w}$ của một quần thể là trung bình của giá trị thích nghi tương đối trên mọi cá thể mới sinh. Mỗi kiểu gene được tính theo tỉ lệ của nó. Một gạch ngang trên đầu một chữ cái có nghĩa là "trung bình của".
:::

Trong ví dụ, các tỉ lệ là 0,16, 0,48 và 0,36, nên
$$ \bar{w} = 0.16 \times 1.5 + 0.48 \times 1 + 0.36 \times 0.5 = 0.90. $$
Một kiểu gene có giá trị thích nghi cao hơn $\bar{w}$ trở nên phổ biến hơn, và một kiểu gene thấp hơn mức đó trở nên hiếm hơn. Bảng cũng nói như vậy: $AA$ chiếm 16 phần trăm số chuột mới sinh và chiếm 120 trên 450, khoảng 27 phần trăm, số chuột sống sót.

## Cùng bước đó viết bằng chữ

Lập một bảng cho từng trường hợp mới thì chậm. Mệnh đề sau đây lập bảng một lần cho mọi con số.

::: proposition prop:e1-06-allele-change (Thay đổi của tỉ lệ một allele)
Một quần thể giao phối ngẫu nhiên, và một gene có hai allele, $A$ với tỉ lệ $p$ và $a$ với tỉ lệ $q = 1 - p$. Các kiểu gene $AA$, $Aa$ và $aa$ có giá trị thích nghi tương đối $w_{11}$, $w_{12}$ và $w_{22}$. Không có đột biến, sự ngẫu nhiên không đóng vai trò gì, và giá trị thích nghi trung bình $\bar{w}$ lớn hơn 0. Khi đó một thế hệ chọn lọc làm tỉ lệ của $A$ thay đổi một lượng
$$ \Delta p = \frac{pq\,\bigl(p(w_{11} - w_{12}) + q(w_{12} - w_{22})\bigr)}{\bar{w}}, \qquad \bar{w} = p^2 w_{11} + 2pq\,w_{12} + q^2 w_{22}. $$
:::

Dấu $\Delta$ là chữ cái Hi Lạp delta, và $\Delta p$ được đọc như một thứ duy nhất, "thay đổi của $p$": tỉ lệ mới trừ tỉ lệ cũ. Hãy thay số vào. Dấu ngoặc là $0.4 \times 0.5 + 0.6 \times 0.5 = 0.5$, và $pq = 0.24$. Vậy
$$ \Delta p = \frac{0.24 \times 0.5}{0.90} = 0.133, $$
đúng bằng thay đổi mà bảng đã cho.

::: proof
Hãy nghĩ về một bản sao của $A$ trong một con chuột mới sinh. Bạn cặp của nó trong cùng con chuột là một $A$ khác với xác suất $p$ và là một $a$ với xác suất $q$. Vậy những con chuột chứa các bản sao của $A$ có giá trị thích nghi trung bình là $w_A = p w_{11} + q w_{12}$. Tương tự, với các bản sao của $a$, con số đó là $w_a = p w_{12} + q w_{22}$. Trung bình trên mọi bản sao là $\bar{w} = p w_A + q w_a$, chính là tổng trong mệnh đề.

Chọn lọc nhân số bản sao của $A$ với $w_A$ và nhân số bản sao nói chung, tính trung bình, với $\bar{w}$. Vậy tỉ lệ mới là $p w_A / \bar{w}$, và thay đổi là $p (w_A - \bar{w}) / \bar{w}$. Vì $q = 1 - p$, khoảng cách $w_A - \bar{w}$ bằng $w_A - p w_A - q w_a = q (w_A - w_a)$. Do đó thay đổi là $pq (w_A - w_a)/\bar{w}$. Cuối cùng, $w_A - w_a = p(w_{11} - w_{12}) + q(w_{12} - w_{22})$, chính là dấu ngoặc trong mệnh đề.
:::

::: lean prop:e1-06-allele-change
:::

Công thức có ba phần, và mỗi phần nói lên một điều.

- Thừa số $pq$ lớn nhất ở một nửa, nơi nó bằng 0,25, và giảm dần về 0 ở hai đầu. Chọn lọc làm dịch một tỉ lệ nhanh khi cả hai allele đều phổ biến. Khi một allele hiếm thì có rất ít để mà chọn.
- Dấu ngoặc là lợi thế của $A$ so với $a$: những con chuột mang một bản sao $A$, tính trung bình, sống tốt hơn bao nhiêu. Khi nó dương, $A$ tăng. Khi nó bằng 0, không có gì dịch chuyển.
- Giá trị thích nghi trung bình dưới gạch phân số đưa kết quả về đúng thang mà bạn đã chọn. Nhờ nó mà việc chọn chuẩn nào không quan trọng.

Mô hình bỏ qua một số thứ, và mệnh đề liệt kê chúng: đột biến, sự di cư đến và đi, sự lựa chọn bạn đời, và sự ngẫu nhiên. Chương 7 đưa sự ngẫu nhiên trở lại.

::: check chk:e1-06-standard
Hãy lấy $AA$ làm chuẩn trong ví dụ. Bây giờ ba giá trị thích nghi tương đối là bao nhiêu, và giá trị thích nghi trung bình là bao nhiêu? $\Delta p$ có thay đổi không?
:::

::: check chk:e1-06-next-generation
Thế hệ tiếp theo của ví dụ bắt đầu với $p = 0.533$. Không cần tính đầy đủ, tỉ lệ của $A$ có tăng nữa không nếu lũ cú vẫn như cũ? Dấu ngoặc của công thức có bằng lúc trước không?
:::
