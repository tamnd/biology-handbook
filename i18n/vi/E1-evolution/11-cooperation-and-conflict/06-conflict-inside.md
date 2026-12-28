---
title: Xung đột bên trong
source: content/E1-evolution/11-cooperation-and-conflict/06-conflict-inside.md
source_hash: 0f65c767
translator: agent:e1-ch11
reviewed_by: ""
---

Một con chuột nhà, *Mus musculus*, trông như một thứ duy nhất với một lợi ích duy nhất. Nó có một cái miệng và một cái đuôi, và nó sống hay chết như một chỉnh thể. Nhưng nó được dựng lên bởi khoảng hai mươi nghìn gene đã gặp nhau trong một trứng, nó gồm hàng tỉ tế bào, và nó lớn lên giữa những con cùng lứa. Mỗi thứ trong số đó đều có thể được lợi trong khi những thứ khác phải trả giá. Mục này tìm xung đột ở ba tầng: gene trong một hệ gene, tế bào trong một cơ thể, và con non trong một gia đình.

## Những gene phá vỡ sự chia công bằng

Ở Tập G1, Chương 13, bạn đã gặp haplotype t, một đoạn dài của nhiễm sắc thể 17 ở chuột. Nó là một [[selfish-genetic-element|yếu tố di truyền ích kỉ]]. Một con đực có một bản sao thường và một bản sao t đáng lẽ trao mỗi bản cho một nửa số con. Thực tế có đến chín trong mười con nhận t [@manser2011]. Tinh trùng có t làm hại tinh trùng không có t.

Bây giờ hãy thêm cái giá. Một con chuột có hai bản sao t chết trước khi sinh. Vậy t được lợi trong tinh trùng của con đực, và mất trong mọi phôi có hai bản sao. Chuyện đó kết thúc ở đâu? Hãy theo dõi tỉ lệ của các thể mang, tức những con chuột có một t, từ thế hệ này sang thế hệ sau.

::: example ex:e1-11-t-count (Một thế hệ của haplotype t)
Cho 20 trong mỗi trăm con trưởng thành mang một t. Tất cả giao phối ngẫu nhiên. Bố mang t truyền t cho chín trong mười con, và mẹ mang t cho một trong hai con.

- Một tinh trùng mang t với khả năng $0.20 \times 0.9 = 0.18$, và một trứng với khả năng $0.20 \times 0.5 = 0.10$.
- Phôi có hai t: $0.18 \times 0.10 = 0.018$. Chúng chết.
- Phôi có một t: $0.18 \times 0.90 + 0.82 \times 0.10 = 0.244$.
- Con sống: $1 - 0.018 = 0.982$. Phần thể mang trong đó: $0.244/0.982 = 0.248$.

Trong một thế hệ, số thể mang đi từ 20 lên khoảng 25 trên một trăm, dù t không giúp con chuột nào.
:::

Hãy lặp lại bước này, và đường cong của @fig:e1-11-t-haplotype hiện ra. Nó leo lên đến khi thể mang chiếm hai phần ba số con trưởng thành, rồi ở lại đó. Tại điểm ấy, số phôi chết bù đúng phần được trong tinh trùng. Một yếu tố ích kỉ không dừng ở nơi quần thể được tốt nhất. Tỉ lệ tốt nhất cho chuột là 0.

::: figure fig:e1-11-t-haplotype {fig=e1-11-t-haplotype width=0.95 alt="Đồ thị của tỉ lệ chuột mang một bản sao t, từ 0 đến 1, theo thế hệ từ 0 đến 30. Một đường cong liền bắt đầu ở 0,02, leo lên theo hình chữ S và uốn vào một đường gạch nằm ngang ở hai phần ba. Một đường cong gạch mảnh, mang chữ chia công bằng, bắt đầu ở 0,30 và đi xuống. Một đường chấm nằm ngang gần 0,06 đánh dấu tỉ lệ tìm thấy ở chuột hoang dã."}
Haplotype t trong một phép tính. Đường cong liền là một t đi vào chín trong mười con của bố mang nó. Đường gạch là cùng t ấy với sự chia công bằng, một trong hai: nó đi xuống. Các quần thể hoang dã nằm rất thấp dưới đường cong liền [@ardlie1998].
:::

Và bây giờ là phép thử. Kristin Ardlie và Lee Silver gộp nhiều mẫu chuột hoang dã lại. Khoảng 6 trong mỗi trăm con mang t, và hơn một nửa số quần thể không có t nào [@ardlie1998]. Con số đó rất xa hai phần ba. Vậy có thứ gì đó giữ t ở mức thấp, và mô hình đã bỏ sót nó. Trong một nhà kho ở Thuỵ Sĩ, Andri Manser và cộng sự theo dõi chuột nhiều năm. Ở 47 trong mỗi trăm lứa, họ tìm thấy nhiều hơn một bố. Khi tinh trùng của hai con đực gặp nhau trong một con cái, tinh trùng của con đực mang t thua kém. Lí do có vẻ đúng là nhiều tinh trùng trong đó đã bị hại. Ở nhà kho ấy, t trở nên hiếm hơn [@manser2020]. Ngẫu nhiên trong các nhóm nhỏ cũng có thể loại nó đi. Mỗi nguyên nhân góp bao nhiêu thì vẫn đang được tranh luận.

Ruồi giấm *Drosophila melanogaster* có một kẻ gian lận dùng cùng mẹo ấy, nằm ở những gene khác. Ở con đực có một nhiễm sắc thể mang Segregation Distorter, gần như mọi con đều mang nó, vì tinh trùng có nhiễm sắc thể thường không hình thành được [@larracuente2012]. Đến lượt mình, nhiều con ruồi mang một dạng của gene đích mà yếu tố gây lệch lạc không đánh trúng. Ngay trong nhân tế bào, một bên gian lận và bên kia đáp lại.

## Những tế bào ngừng hợp tác

Cơ thể bạn là sự hợp tác lớn nhất mà bạn biết. Hầu như không tế bào nào của nó để lại con cháu ở thế hệ người tiếp theo. Một tế bào da làm việc vài tuần rồi chết. Vì sao nó làm thế? Hãy dùng quy tắc. Mọi tế bào của một cơ thể đến từ một trứng đã thụ tinh, nên $r$ giữa chúng là 1, trừ các đột biến mới. Khi đó mọi hành động giúp các tế bào trứng hay tinh trùng nhiều hơn cái giá của nó đều lan rộng.

Đột biến mới là điểm yếu. Cơ thể bạn có hàng chục nghìn tỉ tế bào, và một số trong đó thay đổi. Thỉnh thoảng một thay đổi làm một tế bào phân chia lúc nó không nên phân chia. Các tế bào con cháu của nó cũng có thay đổi ấy, và chúng trở nên phổ biến hơn giữa các tế bào xung quanh. Đó là chọn lọc tự nhiên bên trong một cơ thể, và nó chấm dứt cùng cơ thể ấy. Khi những tế bào như thế mọc sang mô khác, ta gọi đó là [[cancer>|ung thư]]. Athena Aktipis và cộng sự liệt kê năm quy tắc mà các tế bào của một cơ thể giữ, và các tế bào của một khối u phá vỡ [@aktipis2015].

| Tế bào khoẻ mạnh làm gì | Tế bào của khối u làm gì |
| --- | --- |
| chỉ phân chia khi được báo | phân chia không cần tín hiệu |
| chết khi bị hư hại | tiếp tục sống |
| chia sẻ thức ăn và oxygen | lấy nhiều hơn |
| giữ một nhiệm vụ | bỏ nhiệm vụ |
| chăm sóc khoảng không quanh mình | làm hỏng nó |

Cách nhìn này không nói rằng một tế bào là xấu, và càng không nói rằng một người bệnh đã làm điều gì sai. Nhiều đột biến trong số này là lỗi sao chép mà không ai có thể ngăn được. Điều cách nhìn này làm được là giải thích vì sao cơ thể lớn cần nhiều sự canh giữ: các phanh hãm sự phân chia, sự chết của tế bào, và các tế bào miễn dịch dọn bỏ tế bào đã biến đổi.

Sự canh giữ ở các loài khác nhau có khác nhau không? Trong hồ sơ của các vườn thú, Orsolya Vincze và cộng sự đếm nguyên nhân chết của 110 148 con thú trưởng thành thuộc 191 loài. Nguy cơ chết vì ung thư đi từ không có ca nào trong mẫu ở một số loài đến hơn một nửa ở một loài thú có túi nhỏ. Các loài lớn không có nguy cơ cao hơn các loài nhỏ, dù chúng có nhiều tế bào hơn hẳn [@vincze2022]. Vậy động vật lớn phải có sự canh giữ tốt hơn, hoặc tế bào của chúng ít phá vỡ quy tắc hơn. Tập S19 bàn về căn bệnh này. Trang này không phải là lời khuyên y tế, và người lo lắng về ung thư nên nói chuyện với bác sĩ.

## Những đứa con đòi nhiều hơn

Một tổ chim non trông thật yên bình. Tính theo bản sao của mẹ, mỗi chim non được tính như nhau: $r = 1/2$ cho mỗi con. Nhưng một chim non có hệ số họ hàng 1 với chính mình và một nửa với anh chị em ruột. Vì vậy mẹ và con không đồng ý với nhau về con sâu cuối cùng. Robert Trivers đưa điều này thành con số năm 1974 [@trivers1974]. Tập D4 gặp lại chính [[parent-offspring-conflict>|xung đột giữa bố mẹ và con]] này ở nhau thai.

::: example ex:e1-11-last-worm (Một con sâu, hai ý kiến)
Một con sâu thêm làm tăng khả năng sống của chim non A một lượng $b$. Nó lấy đi khả năng $c$ của anh chị em ruột của A.

- Với mẹ, cả hai đều đáng giá $\frac{1}{2}$. Mẹ được nhiều nhất khi A nhận con sâu chỉ nếu $b > c$.
- Với A, phần được của mình tính 1 và phần mất của anh chị em tính $\frac{1}{2}$. A được nhiều nhất khi có con sâu nếu $b > \frac{1}{2}c$.

Hãy lấy phần được là 0,06 và phần mất là 0,10. Phần được nhỏ hơn phần mất, nên mẹ được nhiều nhất nếu từ chối. Nhưng một nửa phần mất là 0,05, và phần được lớn hơn số đó. Vì vậy một chim non có được con sâu nhờ xin ăn thật to sẽ làm các allele của nó lan rộng. Các con số là tự đặt. Khoảng giữa $\frac{1}{2}c$ và $c$ là vùng xung đột.
:::

Nếu thế, vì sao chim non không kêu gào mãi? Vì kêu gào cũng có cái giá của nó.

::: evidence ev:e1-11-begging (Xin ăn có làm chim non mất gì không?)
*Câu hỏi.* Khi lượng thức ăn như nhau, một chim non xin ăn lâu hơn có lớn chậm hơn không?

*Phương pháp.* Rebecca Kilner lấy các cặp chim hoàng yến non, *Serinus canaria*, từ cùng một tổ và có khối lượng gần bằng nhau. Trong sáu giờ cả hai được cho những bữa ăn như nhau. Trước mỗi bữa, một con phải xin ăn 10 giây và con kia 60 giây [@kilner2001].

*Đối chứng.* Con cùng cặp là đối chứng. Nó có cùng bố mẹ, cùng khởi đầu và cùng thức ăn. Chỉ thời gian xin ăn là khác.

*Kết quả.* Con xin ăn lâu hơn tăng ít khối lượng hơn trong ngày sau đó. Những chim non tăng ít hơn trong một ngày cũng sống sót kém hơn.

*Loại trừ.* Nó loại trừ ý rằng xin ăn lâu không mất gì. Thức ăn bằng nhau, nên khác biệt đến từ việc xin ăn hoặc từ những gì đi cùng nó.

*Còn bỏ ngỏ.* Tác động yếu dần theo tuổi. Phép thử cho thấy có một cái giá; nó không cho thấy chính cái giá ấy ngăn chim non đòi nhiều hơn trong tổ.
:::

Ba tầng, một hình mẫu. Ở bất cứ đâu một chỉnh thể gồm những phần có thể được sao chép, một phần có thể được lợi trong khi chỉnh thể trả giá. Chỉnh thể bền được chừng nào còn thứ gì đó làm cho việc ấy khó: một sự chia công bằng các nhiễm sắc thể, sự canh giữ trong tế bào, một cái giá cho việc xin ăn.

::: check chk:e1-11-t-next
Trong một quần thể, 60 trong mỗi trăm con trưởng thành mang một t. Hãy làm một bước như trong @ex:e1-11-t-count. Tỉ lệ tăng hay giảm?
:::

::: check chk:e1-11-half-siblings
Trong một tổ, mỗi chim non có một bố khác nhau. Bây giờ vùng xung đột nằm giữa hai giá trị nào? Bạn chờ đợi chim non kêu to hơn hay nhỏ hơn?
:::
