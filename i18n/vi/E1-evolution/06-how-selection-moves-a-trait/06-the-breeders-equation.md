---
title: Phương trình nhà chọn giống
source: content/E1-evolution/06-how-selection-moves-a-trait/06-the-breeders-equation.md
source_hash: 9cfc7a5d
translator: agent:e1-ch06
reviewed_by: ""
---

Bây giờ bạn có hai con số. Chênh lệch chọn lọc $S$ nói bố mẹ đứng cách trung bình bao xa. Hệ số di truyền $h^2$ nói con giữ lại bao nhiêu phần của một khoảng cách như thế. Hãy nhân chúng với nhau, và bạn có một tiên đoán.

::: definition def:e1-06-response (Đáp ứng chọn lọc) {lean="none: a name for a difference of two means, used in prop:e1-06-breeders-equation"}
**Đáp ứng chọn lọc** $R$ là trung bình của tính trạng ở con của các bố mẹ được chọn, trừ đi trung bình của tính trạng ở mọi cá thể thuộc thế hệ bố mẹ trước chọn lọc.
:::

::: proposition prop:e1-06-breeders-equation (Phương trình nhà chọn giống)
Gọi trung bình của tính trạng trước chọn lọc là $\bar{z}$. Giả sử con của những bố mẹ có giá trị $z$ có giá trị trung bình là $\bar{z} + h^2 (z - \bar{z})$, và môi trường không thay đổi từ bố mẹ sang con. Khi đó đáp ứng là
$$ R = h^2 S. $$ {#eq:e1-06-breeders}
:::

Đây là **phương trình nhà chọn giống**. Nói bằng lời: con giữ lại phần $h^2$ của khoảng vượt trội mà bố mẹ có.

::: proof
Hãy lấy trung bình của $\bar{z} + h^2(z - \bar{z})$ trên các bố mẹ được chọn. Các số $\bar{z}$ và $h^2$ như nhau với mọi bố mẹ, nên chỉ có $z$ được lấy trung bình. Trung bình của $z - \bar{z}$ trên các bố mẹ được chọn là trung bình của họ trừ trung bình cũ, và theo định nghĩa đó là $S$. Vậy trung bình của con là $\bar{z} + h^2 S$, cao hơn trung bình cũ một lượng $h^2 S$.
:::

::: lean prop:e1-06-breeders-equation
:::

::: example ex:e1-06-bean-crop (Vụ đậu tiếp theo)
Các cây đậu có trung bình 10 cm. Hai cây được chọn có trung bình 12,5 cm, nên $S = 2.5$. Giả sử độ dốc của con theo bố mẹ là $h^2 = 0.4$. Khi đó
$$ R = 0.4 \times 2.5 = 1.0, $$
tính bằng xentimét. Vụ sau phải có trung bình 11 cm, không phải 10 cm và cũng không phải 12,5 cm.
:::

Điều đó trả lời câu hỏi thứ hai trong phần tiên đoán của bạn. Con nằm giữa trung bình cũ và bố mẹ chúng, và hệ số di truyền nói rõ nằm ở đâu. Nó cũng nói nhà chọn giống có thể làm gì để được nhiều hơn: chọn gắt hơn để $S$ lớn lên, hoặc làm thửa ruộng đồng đều hơn để $h^2$ lớn lên.

Bạn có thể xoay ngược phương trình. Khi bạn biết mình đã chọn gắt đến đâu và trung bình đã dịch bao xa, thì $h^2 = R/S$. Các nhà chọn giống thường tìm hệ số di truyền theo cách này.

## Một phép thử với ong nghệ

Phương trình này có đúng khi không có nhà chọn giống nào không? *Polemonium viscosum* là một loài cây hoa xanh ở vùng cao của dãy Rocky. Ở nơi chỉ có ong nghệ thụ phấn cho nó, hoa rộng hơn những nơi khác 12 phần trăm. Candace Galen hỏi liệu ong có thể gây ra một khác biệt như vậy không, và nhanh đến đâu [@galen1996].

::: evidence ev:e1-06-bumblebees (Ong có thể làm thay đổi độ rộng của hoa trong một thế hệ không?)
*Câu hỏi.* Khi ong nghệ thụ phấn, các cây hoa rộng có để lại nhiều con hơn không, và hoa của những cây con đó có rộng hơn không?

*Phương pháp.* Galen cho ong nghệ thụ phấn cho những cây mà cô đã đo độ rộng của hoa. Cô đếm hạt, rồi đếm các cây con bén rễ, nuôi cây con lớn và đo hoa của chúng khi hoa nở [@galen1996].

*Đối chứng.* Những cây khác được thụ phấn bằng tay, không để ý đến hoa, hoặc bằng một hỗn hợp côn trùng khác. Mọi thay đổi do khu vườn hay do năm đó gây ra cũng sẽ hiện ra ở con của những cây này.

*Kết quả.* Với ong nghệ, các cây hoa rộng kết nhiều hạt hơn. Với hai cách thụ phấn kia thì không. Sau một lượt chọn lọc bởi ong nghệ, hoa của cây con rộng hơn khoảng 9 phần trăm so với cây con của nhóm đối chứng không qua chọn lọc. Độ dốc của con theo cây mẹ đặt hệ số di truyền ở đâu đó giữa 0,22 và 1.

*Loại trừ.* Nó loại trừ khả năng hoa của các cây đối chứng đằng nào cũng rộng ra, và khả năng sự lựa chọn của ong không để lại dấu vết gì ở thế hệ sau.

*Còn bỏ ngỏ.* Khoảng giá trị của hệ số di truyền còn rộng, nên đây là phép thử cho hướng và cỡ ước chừng của đáp ứng, chưa phải một phép thử sắc nét cho $R = h^2 S$.
:::

## Một phép thử với chương trình

Một chương trình có thể làm phép thử sắc nét ấy, vì trong chương trình hệ số di truyền đã biết. @fig:e1-06-response cho thấy kết quả.

::: simulation sim:e1-06-breeder (Một thế hệ của nhà chọn giống) {sim=breeder}
Chương trình `breeder` tạo 500 con vật. Giá trị của một con vật là một phần từ gene cộng một phần từ môi trường, với trung bình 0 và độ lệch chuẩn 1. 100 con tốt nhất trở thành bố mẹ. Mỗi con non nhận trung bình phần gene của bố và mẹ, cộng một phần ngẫu nhiên cho sự xáo trộn allele, cộng môi trường mới. Chương trình lặp lại việc này 2000 lần cho mỗi hệ số di truyền từ 0 đến 1, rồi ghi $S$ trung bình và $R$ trung bình vào `sims/E1/breeder/out/response.csv`. Với hệ số di truyền 0,5, $S$ trung bình là 1,397, $R$ trung bình là 0,697, và $h^2 S$ là 0,699.

*Điều nó bỏ qua.* Không allele nào là trội, không gene nào có tác động lớn, và môi trường giữ nguyên. Chỉ có một thế hệ được tạo ra.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./E1/breeder -h2 0`. Bố mẹ vẫn đứng xa trung bình, nhưng trung bình của con không dịch chuyển. Với `-keep 0.5`, một nửa số con vật trở thành bố mẹ, $S$ giảm xuống 0,80, và đáp ứng giảm theo.
:::

::: figure fig:e1-06-response {fig=e1-06-response width=0.9 alt="Một đồ thị của đáp ứng theo hệ số di truyền từ 0 đến 1. Mười một điểm nằm trên một đường thẳng đứt đi lên từ 0 ở hệ số di truyền 0 đến 1,4 ở hệ số di truyền 1. Một điểm rỗng duy nhất ở hệ số di truyền 0,5 nằm thấp hơn đường này một chút, ở 0,61."}
Các đáp ứng mô phỏng. Mỗi điểm đặc là trung bình của 2000 lần chạy, và đường đứt là $h^2 S$ với $S$ của chính các lần chạy đó. Điểm rỗng là một thế hệ duy nhất, thế hệ trong @fig:e1-06-parents-and-young.
:::

## Nơi tiên đoán dừng lại

Phương trình tiên đoán *một* thế hệ. Qua nhiều thế hệ, cả hai con số trong đó đều có thể thay đổi.

::: estimate est:e1-06-maize-rate (Ngô dịch chuyển nhanh đến đâu?)
Lượng dầu trung bình của dòng ngô cao dầu đi từ 4,69 lên 20,37 trong 100 thế hệ. Đó là mức tăng khoảng
$$ \frac{20.37 - 4.69}{100} = 0.16 $$
gam trong mỗi trăm gam cho mỗi thế hệ. Một bước nhỏ đến mức không nhận ra trong một vụ thu hoạch đã tạo ra hơn bốn lần trong một thế kỉ.
:::

Dòng ngô thấp dầu trên cùng thửa ruộng cho thấy một giới hạn. Lượng dầu của nó giảm từ 4,69 xuống 0,05 trong 85 thế hệ, và những hạt ít dầu như thế nảy mầm kém [@li2019]. Một cây không thể có ít dầu hơn mức không có gì. Ở những dòng khác, giới hạn là chọn lọc đã dùng hết các allele hữu ích, cho đến khi đột biến mang đến allele mới.

Và có những quần thể mà phương trình sai ngay từ bước đầu. Trên đảo Rum của Scotland, hươu đỏ đực có gạc lớn hơn để lại nhiều con hơn, và hệ số di truyền của khối lượng gạc là khoảng 0,33. Vậy gạc phải lớn lên. Trong gần 30 năm, điều đó không xảy ra [@kruuk2002]. Các tác giả thấy lí do nằm ở thức ăn: một con hươu được ăn no có gạc lớn *và* thắng nhiều cuộc đấu hơn. Khi đó gạc đi cùng thành công, nhưng các allele cho gạc lớn thì không. Điều kiện "con của những bố mẹ có giá trị $z$ có giá trị trung bình là $\bar{z} + h^2(z - \bar{z})$" bị phá vỡ ở những bố mẹ thành công.

Vậy phương trình nói điều gì xảy ra khi các điều kiện của nó đúng. Khi đáp ứng đo được khác đi, hãy tìm điều kiện đã sai.

::: check chk:e1-06-lambs
Cừu con của một đàn có khối lượng trung bình 30 kg lúc cai sữa. Các bố mẹ được chọn có trung bình 34 kg ở cùng tuổi đó. Hệ số di truyền là 0,25. Hãy tiên đoán trung bình của lứa cừu con tiếp theo.
:::
