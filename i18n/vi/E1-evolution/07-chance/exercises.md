---
title: Bài tập
source: content/E1-evolution/07-chance/exercises.md
source_hash: 610daade
translator: agent:e1-ch07
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Trước hết hãy nói có bao nhiêu *bản sao* của gene, vì một con vật có hai bản. Rồi hãy hỏi xem câu hỏi nói về một quần thể hay về trung bình của nhiều quần thể.

::: exercise exr:e1-07-three-children {level=1 kind=computation}
Một người đàn ông mang một biến thể trung tính trên một trong hai bản sao của một nhiễm sắc thể. Ông có ba con.

1. Xác suất để không đứa con nào nhận biến thể là bao nhiêu?
2. Xác suất để cả ba nhận nó là bao nhiêu?
3. Quần thể lớn, và phần lớn người mang biến thể có ba con. Biến thể có hiếm đi vì đáp án của câu 1 không? Hãy giải thích bằng một câu.
:::

::: exercise exr:e1-07-variety-by-hand {level=1 kind=computation}
1. Tính $2p(1-p)$ cho tỉ lệ 0,5, 0,1 và 0,01. Mỗi con số nói gì về hai bản sao ngẫu nhiên?
2. Một quần thể có $N = 50$ bản sao ở mỗi thế hệ. Phần nào của độ đa dạng kì vọng còn lại sau một thế hệ, và sau mười thế hệ?
3. Một biến thể có $p = 0.99$ và một biến thể có $p = 0.01$ cho cùng một độ đa dạng. Vì sao phải như vậy?
:::

::: exercise exr:e1-07-three-of-a-hundred {level=1 kind=computation}
Trong một quần thể có 100 bản sao của một gene, 3 bản thuộc một biến thể trung tính.

1. Xác suất để cuối cùng biến thể được cố định là bao nhiêu?
2. Xác suất để nó vắng mặt ngay ở thế hệ sau là bao nhiêu?
3. Một quần thể thứ hai có 10 000 bản sao, và cũng có 3 bản thuộc biến thể này. Đáp án nào trong hai đáp án trên thay đổi nhiều, và đáp án nào hầu như không đổi?
:::

::: exercise exr:e1-07-black-cows {level=1 kind=context}
Một trang trại nuôi 12 con bò, cả đực lẫn cái. Bốn mươi năm trước có con đen và có con nâu. Hôm nay tất cả đều nâu. Người nông dân nói: "Màu đen hẳn là một điểm yếu, nếu không thì nó vẫn còn đây."

1. Người nông dân đã bỏ sót cách giải thích nào?
2. Hãy nêu một điều về trang trại làm cho cách giải thích này dễ xảy ra.
3. Bạn muốn biết gì về những trang trại khác nuôi cùng giống bò?
:::

::: exercise exr:e1-07-read-generation-ten {level=1 kind=data}
Hãy nhìn đồ thị thứ hai của @fig:e1-07-buri-bottles, ứng với thế hệ 10.

1. Bao nhiêu chai chỉ còn một allele, và bao nhiêu chai còn cả hai?
2. Một người bạn nói: "Đồ thị phẳng, nên từ thế hệ 1 đến giờ không có gì xảy ra." Điều gì đã xảy ra?
3. Đặc điểm nào của đồ thị sẽ khác đi nếu allele cam tốt hơn?
:::

::: exercise exr:e1-07-bottles-left {level=2 kind=data}
Bảng sau cho số chai của Buri vẫn còn cả hai allele [@buri1956].

| Thế hệ | 0 | 5 | 10 | 14 | 19 |
| --- | --- | --- | --- | --- | --- |
| Số chai còn cả hai allele | 107 | 105 | 92 | 71 | 49 |

1. Vì sao gần như không chai nào mất một allele trong năm thế hệ đầu?
2. Từ thế hệ 10 đến 19, trung bình mỗi thế hệ số chai được nhân với thừa số nào?
3. Lí thuyết nói rằng ở giai đoạn muộn của quá trình, thừa số này là $1 - 1/N$. Bạn được $N$ bằng bao nhiêu, và đó là bao nhiêu con ruồi? Hãy so với 16 con ruồi trong một chai.
:::

::: exercise exr:e1-07-two-necks {level=2 kind=computation}
Loài A tụt xuống còn 2 con vật trong một thế hệ rồi tăng nhanh. Loài B tụt xuống còn 20 con vật và giữ nguyên như thế trong 30 thế hệ.

1. Hãy viết ra một dự đoán: loài nào mất nhiều độ đa dạng kì vọng hơn?
2. Tính phần còn lại trong mỗi trường hợp. Hãy nhớ rằng mỗi con vật có hai bản sao.
3. Với cả hai loài, tìm xác suất để một biến thể có tỉ lệ 0,05 lọt qua thế hệ đầu của cổ chai.
4. Một người quản lí có thể bảo vệ một loài theo một trong hai cách: làm cổ chai rộng hơn hoặc làm nó ngắn hơn. Các con số của bạn nói gì?
:::

::: exercise exr:e1-07-start-at-a-fifth {level=2 kind=context}
Bạn muốn kiểm tra quy tắc rằng xác suất cố định bằng tỉ lệ, với một tỉ lệ lúc đầu không phải một nửa. Bạn có 100 chai, ruồi mang allele cam và allele trắng như của Buri, và thức ăn cho 16 con ruồi trong mỗi chai.

1. Bạn đưa bao nhiêu bản sao cam vào mỗi chai để đến gần tỉ lệ 0,2, và chúng nằm trong loại ruồi nào?
2. Nếu quy tắc đúng, bao nhiêu chai sẽ kết thúc với toàn allele cam?
3. Sau 19 thế hệ, một số chai vẫn còn cả hai allele. Bạn dùng chúng như thế nào?
4. Hãy nêu một phép kiểm tra cho thấy allele cam có lợi thế trong các chai của bạn hay không.
:::

::: exercise exr:e1-07-zoo-news {level=2 kind=context}
Một trang tin viết: "Loài hươu đã được cứu. Năm 1985 chỉ còn 6 con. Bây giờ có 900 con trong mười hai khu bảo tồn, và loài này đã qua cơn nguy hiểm." Đây là một ví dụ được đặt ra.

1. Cái gì đã được cứu, và cái gì thì không?
2. Tính phần độ đa dạng kì vọng còn lại sau một thế hệ có 6 con hươu. Sự mất mát có tệ như ta tưởng khi nghe không?
3. 900 con vật sống trong mười hai khu bảo tồn không trao đổi với nhau. Ngẫu nhiên sẽ làm gì ở mỗi khu, và những người quản lí có thể làm gì?
:::

::: exercise exr:e1-07-when-it-counts {level=2 kind=computation}
Một biến thể có lợi xuất hiện dưới dạng một bản sao mới.

1. Dùng @eq:e1-07-advantage để tìm xác suất cố định với $s = 0.001$ và với $s = 0.05$ trong một quần thể có $N = 40$ bản sao. So mỗi kết quả với một bản sao trung tính.
2. Làm như vậy với $N = 4{,}000$ bản sao.
3. Trong trường hợp nào của bốn trường hợp bạn sẽ nói biến thể "gần như trung tính"? $Ns$ cho bạn biết điều này như thế nào mà không cần công thức?
:::

::: exercise exr:e1-07-seal-gap {level=3 kind=data}
Một nghiên cứu về hệ gene đặt kích thước hiệu dụng của hải tượng phương bắc trong cổ chai ở mức 6 con vật trong sáu thế hệ [@hoffman2024]. Hai bản sao DNA trong một con vật khác nhau ở khoảng 1,8 trên 10 000 vị trí ngày nay [@hoffman2024], và trung bình ở 14,2 trong năm hệ gene cũ [@hoelzel2024].

1. Theo quy tắc, phần nào của độ đa dạng kì vọng còn lại sau sáu thế hệ với kích thước hiệu dụng 6?
2. Theo các hệ gene, phần nào còn lại?
3. Cần bao nhiêu thế hệ với kích thước hiệu dụng 6 để cho phần đo được?
4. Hai con số không khớp nhau. Hãy nêu ít nhất ba lí do có thể, từ sinh học và từ phép đo, và nói dữ liệu nào có thể phân xử giữa chúng.
:::

::: exercise exr:e1-07-half-time {level=3 kind=derivation}
1. Từ @eq:e1-07-variety-falls, hãy chứng tỏ rằng độ đa dạng kì vọng giảm còn một nửa sau khoảng $0.7\,N$ thế hệ khi $N$ lớn. Bạn có thể dùng việc $\ln(1 - x)$ gần bằng $-x$ khi $x$ nhỏ.
2. Khi đi ngược về $t$ thế hệ, xác suất để hai bản sao khác nhau của hôm nay *chưa* gặp nhau ở một tổ tiên là $(1 - 1/N)^t$. Hãy giải thích vì sao, dựa vào các dòng của @fig:e1-07-lines-of-descent.
3. Dùng điều này để giải thích bằng lời vì sao độ đa dạng và tổ tiên chung là hai mặt của cùng một thứ.
:::

::: exercise exr:e1-07-many-islands {level=3 kind=computation}
Một loài có 200 bản sao của một gene và một biến thể trung tính có tỉ lệ 0,2. Theo phương án A, mọi con vật sống trong một khu bảo tồn. Theo phương án B, chúng sống trong mười khu riêng biệt, mỗi khu 20 bản sao, và không con nào di chuyển giữa các khu. Hãy đợi đến khi phiêu bạt đã kết thúc ở mọi nơi.

1. Độ đa dạng bên trong mỗi khu là bao nhiêu trong cả hai phương án?
2. Theo phương án A, xác suất để cả loài vẫn còn cả hai biến thể là bao nhiêu?
3. Tìm xác suất ấy cho phương án B.
4. Bạn sẽ chọn phương án nào, và bạn mất gì khi chọn nó? Bạn có nghĩ ra một phương án C không?
:::

::: exercise exr:e1-07-earlobes {level=3 kind=context}
Trong một ngôi làng trên núi, 60 phần trăm số người có một dạng tai hiếm, còn ở các thị trấn bên dưới con số là 5 phần trăm. Dạng tai này truyền trong gia đình. Một tờ báo nói rằng nó hẳn giúp người ta nghe được trong gió. Đây là một ví dụ được đặt ra.

Hãy viết một kế hoạch dài nửa trang để kiểm tra khẳng định này so với ngẫu nhiên. Hãy nói bạn sẽ tìm những điều gì trong lịch sử ngôi làng, bạn sẽ đo gì ở người có và người không có dạng tai ấy, và những ngôi làng khác cùng những gene khác có thể cho bạn biết gì. Hãy nói kết quả nào sẽ khiến bạn từ bỏ cách giải thích bằng ngẫu nhiên.
:::

::: exercise exr:e1-07-run-the-beads {level=3 kind=data sim=drift-beads}
Hãy chạy mô phỏng `drift-beads` với các thiết lập của riêng bạn.

1. Trước khi chạy, hãy tiên đoán trong 10 000 lần chạy có bao nhiêu lần biến thể đỏ được cố định, với tỉ lệ lúc đầu 0,5 và 0,05. Rồi dùng `-start` để kiểm tra cả hai.
2. Chạy nó với `-large 100`. Sau bao nhiêu thế hệ thì quần thể đầu tiên trong 20 quần thể lớn hơn mất một biến thể? So với quần thể 20 bản sao.
3. Đổi hạt giống ngẫu nhiên năm lần, và mỗi lần ghi lại bao nhiêu trong 20 quần thể nhỏ kết thúc với toàn màu đỏ. Vì sao các số đếm thường khác 4 đến vậy?
4. Hãy viết hai câu về điều này nói gì với một nhà sinh học chỉ có dữ liệu từ một quần thể duy nhất.
:::
