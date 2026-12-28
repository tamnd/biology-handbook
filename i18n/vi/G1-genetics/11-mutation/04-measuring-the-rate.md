---
title: Đo tần số
source: content/G1-genetics/11-mutation/04-measuring-the-rate.md
source_hash: c200dd91
translator: agent:g1-c1-11
reviewed_by: ""
---

Bây giờ khi một đột biến có thể được đếm, bạn có thể hỏi nó xảy ra thường đến đâu. Câu trả lời là một con số, tần số đột biến, và nó là một trong những con số hữu ích nhất trong di truyền học. Nó nhỏ, nhỏ đến mức dễ cảm nhận sai về nó, và phần còn lại của chương này xoay quanh việc đọc nó và làm việc với nó.

::: definition def:g1-11-mutation-rate (Tần số đột biến)
**Tần số đột biến** của một gene là khả năng gene đó đổi sang một [[allele]] mới trong một lần truyền từ cha mẹ sang con. Nó được đếm trên mỗi gene mỗi thế hệ, và viết là $u$. Nó là một xác suất, một số thuần giữa 0 và 1. Với hầu hết các gene $u$ nằm giữa khoảng một phần triệu và một phần mười nghìn mỗi thế hệ. Tần số thuận và tần số nghịch là hai con số khác nhau cho cùng một gene; tần số thuận hầu như luôn là con số lớn hơn.
:::

Một tần số một phần trăm nghìn nghe như gần như không bao giờ, và với một gene ở một người thì gần đúng vậy. Nhưng một quần thể có nhiều người, và một bộ gene có nhiều gene, và những khả năng nhỏ cộng dồn qua những con số lớn. Cách để cảm nhận một tần số là biến nó thành một số lượng dự kiến, đúng như bạn đã học biến một tỉ lệ thành một số dự kiến ở Chương 3. Nhân tần số với số lần có cơ hội.

::: estimate est:g1-11-expected-mutants (Bao nhiêu cá thể đột biến mới trong một thành phố?)
Một gene có tần số đột biến khoảng $u = 0.00001$, tức một phần trăm nghìn mỗi thế hệ. Một thành phố ghi nhận một triệu ca sinh trong một thế hệ. Mỗi đứa trẻ lớn lên từ hai giao tử, một từ mỗi cha mẹ, nên hai bản sao của gene được truyền cho mỗi ca sinh. Số trẻ dự kiến sinh ra với một đột biến mới ở gene đó là tần số nhân số bản sao được truyền:
$$ 2 \times 1{,}000{,}000 \times 0.00001 = 20. $$
Vậy khoảng hai mươi đứa trẻ trong thành phố mang một allele mới toanh của gene đơn lẻ ấy. Trên khắp khoảng hai mươi nghìn gene của bộ gene, gần như mọi đứa trẻ đều mang một thay đổi mới nào đó. Một tần số không đáng gì cho một gene lại là rất nhiều cho một bộ gene hay một quần thể.
:::

Tần số được đo ra sao? Có ba cách, và chúng ăn khớp với nhau. Cách thứ nhất là một phép đếm trực tiếp một tính trạng trội mới. Hãy tìm những đứa trẻ sinh ra với một tình trạng trội từ hai cha mẹ không có nó. Mỗi đứa trẻ như vậy phải mang một đột biến mới, vì không cha mẹ nào có thể truyền một allele mà họ không có. Đếm các ca mới, chia cho hai lần số ca sinh, và bạn có tần số. Với bệnh loạn sản sụn, một dạng lùn trội và dễ thấy lúc sinh, phép đếm trực tiếp này cho một tần số khoảng $1 \times 10^{-5}$ mỗi thế hệ [@griffiths2020].

Cách thứ hai là gián tiếp, và nó cũ hơn và khôn khéo hơn. Một allele lặn có hại bị loại khỏi một quần thể một cách chậm rãi, khi số ít người mang hai bản sao có ít con hơn. Nếu allele vẫn tồn tại ở một mức ổn định dù vậy, thì đột biến mới hẳn đang thay thế đúng những gì chọn lọc loại bỏ. J. B. S. Haldane dùng sự cân bằng này năm 1935 để ước lượng tần số đột biến của gene bệnh ưa chảy máu, gene nằm trên nhiễm sắc thể X và giết bằng chảy máu. Ông lập luận từ số bản sao mất đi vì bệnh mỗi thế hệ, và tìm được một tần số khoảng hai phần trăm nghìn [@haldane1935]. Ông chưa từng thấy một đột biến đơn lẻ nào; ông suy ra tần số từ sổ sách của cả một quần thể.

Cách thứ ba trực tiếp nhất trong tất cả, và nó mới. Hãy đọc toàn bộ dãy DNA của một người mẹ, một người cha và con của họ, từng chữ một, và tìm những chữ ở đứa trẻ không khớp với cha mẹ nào. Mỗi chữ như vậy là một đột biến nảy ra mới trong các giao tử đã tạo ra đứa trẻ. Đây là cách tần số được đo ngày nay, và @sec:the-fathers-age theo chi tiết một nghiên cứu như vậy. @fig:g1-11-rate-bar đặt vài tần số đã đo trên mỗi gene cạnh nhau.

::: figure fig:g1-11-rate-bar {fig=g1-11-rate-bar width=0.9 alt="Một biểu đồ cột về tần số đột biến trên mỗi gene mỗi thế hệ cho năm gene người, vẽ trên thang logarit từ một phần mười triệu ở dưới đến một phần mười nghìn ở trên. Các cột, từ cao nhất đến thấp nhất: u xơ thần kinh khoảng một phần mười nghìn; loạn dưỡng cơ Duchenne khoảng một phần mười nghìn; bệnh ưa chảy máu A khoảng ba phần trăm nghìn; loạn sản sụn khoảng một phần trăm nghìn; bệnh Huntington khoảng một phần triệu, cột thấp nhất. Mỗi cột được ghi tên gene, và chiều cao đọc theo các vạch nét đứt ở mỗi bước gấp mười. Một chú thích ghi các tần số khác nhau cỡ trăm lần, phần lớn vì các gene khác nhau về kích cỡ."}
Các tần số đột biến đã đo cho năm gene người, trên mỗi gene mỗi thế hệ, trên thang logarit [@griffiths2020]. Các tần số trải khoảng trăm lần. Một gene lớn là một bia lớn hơn và có xu hướng tới tần số cao hơn; loạn dưỡng cơ Duchenne, từ một trong những gene người lớn nhất, nằm gần đỉnh. Đây là các ước lượng trên mỗi locus kinh điển, và mỗi cái tuỳ thuộc vào gene và vào cách nó được đếm.
:::

Hai điều trên biểu đồ ấy đáng ghi nhớ. Thứ nhất, các tần số nhỏ nhưng không bằng nhau: chúng trải khoảng trăm lần qua các gene. Phần lớn độ trải đó là kích cỡ. Một gene là một bia, và một gene lớn hơn là một bia lớn hơn, nên một đột biến dễ rơi vào nó hơn. Gene Duchenne là một trong những gene lớn nhất trong bộ gene người, và nó có một trong những tần số cao nhất. Thứ hai, các tần số trên mỗi gene này đến từ việc cộng dồn tần số trên mỗi chữ trên tất cả các chữ của một gene. Tần số trên mỗi chữ nhỏ hơn nhiều, khoảng $2.5 \times 10^{-8}$ trên mỗi base mỗi thế hệ ở người, đo từ các khác biệt giữa DNA người và tinh tinh [@nachman2000]. Nhân tần số trên mỗi chữ bé tí ấy với một nghìn chữ hay hơn của một gene và bạn tới các tần số trên mỗi gene của biểu đồ.

::: check chk:g1-11-rate-meaning
Một gene có tần số đột biến $1 \times 10^{-5}$ mỗi thế hệ. Trong một câu, hãy nói chính xác con số ấy nghĩa là gì. Nó có nghĩa là gene đột biến một lần mỗi một trăm nghìn năm không?
:::

::: check chk:g1-11-count-mutants
Một gene đột biến ở tần số $2 \times 10^{-5}$ mỗi thế hệ. Trong một quần thể có 500,000 ca sinh trong một thế hệ, bạn trông đợi khoảng bao nhiêu đứa trẻ mang một đột biến mới ở gene đó? Hãy cho thấy cách bạn ra con số.
:::

::: check chk:g1-11-why-forward-larger
Vì sao tần số thuận của một gene hầu như luôn lớn hơn tần số nghịch của nó? Hãy trả lời theo số cách phá một gene và số cách vá nó.
:::
