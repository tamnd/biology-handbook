---
title: Đếm các lớp
source: content/G1-genetics/15-many-genes/03-counting-the-classes.md
source_hash: 12c220c0
translator: agent:g1-c1-15
reviewed_by: ""
---

Phép lai hai gene cho năm lớp theo tỷ lệ một trên bốn trên sáu trên bốn trên một. Một khi bạn thấy những con số đó đến từ đâu, bạn có thể viết chúng ra cho bất kỳ số gene nào, và bạn có thể chạy lập luận ngược lại, từ một số đếm các lớp đến một phỏng đoán về số gene. Đó là kỹ năng của phần này.

Bắt đầu từ cái đặt kiểu hình. Dưới di truyền đa gene với các allele cộng gộp, kiểu hình chỉ theo tổng số các allele làm tăng tính trạng mà một sinh vật mang. Với $n$ gene, mỗi cây có $2n$ allele cho tính trạng, vì nó mang hai của mỗi gene. Số allele làm tăng tính trạng có thể là bất cứ gì từ không đến $2n$. Điều đó cho $2n + 1$ lớp khả dĩ, một lớp cho mỗi số đếm. Hai gene cho $2 \times 2 + 1 = 5$ lớp, đúng là cái lúa mì cho thấy.

Mỗi lớp phổ biến ra sao trong thế hệ thứ hai? Lai hai cây thế hệ thứ nhất, mỗi cây dị hợp ở mọi gene. Mỗi allele một cây bố mẹ truyền đi là allele làm tăng tính trạng hoặc không với khả năng bằng nhau, như một đồng xu tung. Một đời con gom $2n$ allele như thế, nên số allele làm tăng tính trạng mà nó mang theo cùng một khuôn mẫu với số mặt ngửa trong $2n$ lần tung đồng xu. Khuôn mẫu đó là nhị thức bạn đã gặp ở Chương 3, và các số đếm của nó là một hàng của tam giác Pascal: hàng có $2n + 1$ số. Với hai gene hàng là một, bốn, sáu, bốn, một, trên mười sáu. Hai lớp ở hai đầu, tất cả allele làm tăng tính trạng hoặc không có allele nào, là hiếm nhất, mỗi lớp một phần $(1/4)^n$.

::: principle prin:g1-15-count-classes (Số lớp tăng theo số gene cộng gộp) {scope="a trait set by n unlinked additive genes, each gene heterozygous in both parents of the cross"}
Một tính trạng được đặt bởi $n$ gene cộng gộp không liên kết cho $2n + 1$ lớp kiểu hình. Trong thế hệ thứ hai của một phép lai giữa hai thể đồng hợp cực, các lớp rơi theo tỷ lệ của các hệ số nhị thức của hàng $2n$ của tam giác Pascal. Lớp khớp với một trong hai bố mẹ cực có một phần $(1/4)^n$. Nhiều gene hơn nghĩa là nhiều lớp hơn, các bậc giữa chúng mịn hơn, và các cực hiếm hơn.
:::

@fig:g1-15-colour-classes vẽ quy tắc cho một, hai và ba gene. Với một gene có ba cột, với hai gene năm, với ba gene bảy. Khi số gene tăng, các cột trở nên nhiều hơn và thấp hơn, các bậc giữa chúng co lại, và đường viền của các cột trở nên trông giống đường cong hình chuông trơn của một tính trạng số lượng. Đường cong được vẽ trên các cột ba gene để cho thấy sự khớp đã gần ra sao.

::: figure fig:g1-15-colour-classes {fig=g1-15-colour-classes width=1 alt="Ba biểu đồ cột thành một hàng, mỗi biểu đồ cho thấy các lớp thế hệ thứ hai với một số gene cộng gộp khác nhau. Biểu đồ đầu, tựa đề một gene, có ba cột chiều cao một, hai, một. Biểu đồ thứ hai, tựa đề hai gene, có năm cột chiều cao một, bốn, sáu, bốn, một. Biểu đồ thứ ba, tựa đề ba gene, có bảy cột chiều cao một, sáu, mười lăm, hai mươi, mười lăm, sáu, một, và một đường cong hình chuông trơn được vẽ trên chúng, bám sát các đỉnh cột. Một mũi tên dọc theo hàng và một nhãn ghi nhiều gene hơn, bậc mịn hơn, gần hơn một đường cong trơn."}
Các lớp cho một, hai và ba gene cộng gộp. Số cột là $2n + 1$: ba, năm và bảy. Các chiều cao là các hệ số nhị thức, nên các lớp giữa phổ biến hơn hai đầu nhiều. Với ba gene đường cong hình chuông trơn đã chạy gần các đỉnh cột. Thêm vài gene nữa và các bậc tan vào một dải liên tục.
:::

Bảng thu gom quy tắc cho ít số gene đầu tiên.

| Gene, $n$ | Lớp, $2n+1$ | Tỷ lệ thế hệ thứ hai | Phần giống một bố mẹ cực |
| --- | --- | --- | --- |
| 1 | 3 | 1 : 2 : 1 | 1/4 |
| 2 | 5 | 1 : 4 : 6 : 4 : 1 | 1/16 |
| 3 | 7 | 1 : 6 : 15 : 20 : 15 : 6 : 1 | 1/64 |
| 4 | 9 | 1 : 8 : 28 : 56 : 70 : 56 : 28 : 8 : 1 | 1/256 |

Điều này trả lời tiên đoán thứ nhất. Với hai gene đặt màu lúa mì, thế hệ thứ hai cho $2 \times 2 + 1 = 5$ sắc, và phần trắng như ông bà trắng là $(1/4)^2 = 1/16$. Giờ bạn cũng có thể làm theo chiều ngược lại. Nếu bạn thấy một thế hệ thứ hai có bảy lớp, một phỏng đoán đầu tiên tốt là ba gene, vì $2n + 1 = 7$ cho $n = 3$. Nếu khoảng một cây trong sáu mươi tư khớp một bố mẹ cực, điều đó cũng chỉ tới ba gene, vì $(1/4)^n = 1/64$ cho $n = 3$. Hai cách đọc nên nhất trí, và khi chúng nhất trí, bạn có một số đếm các gene mà chưa từng thấy một gene.

Có một điểm cần nêu ngay bây giờ, vì phần sau dựng trên nó. Quy tắc cho các lớp rạch ròi, nhưng các số đo thật hiếm khi đến trong các lớp rạch ròi. Hai lý do làm nhoè chúng. Thứ nhất, khi các gene trở nên nhiều hơn, các lớp chen sát đến mức bạn không còn phân biệt được sắc này với sắc kế. Thứ hai, các điều kiện sống dịch mỗi cây một chút khỏi lớp của nó. Mỗi lý do tự nó, và cả hai cùng nhau, biến cầu thang các lớp thành ngọn đồi trơn của Phần 1. Các đơn vị vẫn ở đó; các bậc chỉ là quá nhỏ hoặc quá nhoè để thấy.

::: check chk:g1-15-predict-classes
Một tính trạng số lượng được đặt bởi bốn gene cộng gộp. Thế hệ thứ hai của một phép lai giữa hai thể đồng hợp cực cho bao nhiêu lớp kiểu hình? Phần nào của đời con cực như một trong hai bố mẹ?
:::

::: check chk:g1-15-count-back
Một thế hệ thứ hai cho bảy lớp rõ ràng, và khoảng một cây trong sáu mươi tư cực như mỗi ông bà. Bao nhiêu gene cộng gộp là một phỏng đoán tốt cho tính trạng này? Hãy cho thấy mỗi con số dẫn tới câu trả lời của bạn ra sao.
:::

::: check chk:g1-15-ratio-row
Hãy viết tỷ lệ thế hệ thứ hai cho một tính trạng được đặt bởi ba gene cộng gộp. Lớp nào phổ biến nhất, và vì sao nó phổ biến hơn hai lớp cực?
:::
