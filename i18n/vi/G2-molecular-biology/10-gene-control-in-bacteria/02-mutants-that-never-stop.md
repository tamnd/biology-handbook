---
title: Những thể đột biến không bao giờ dừng
source: content/G2-molecular-biology/10-gene-control-in-bacteria/02-mutants-that-never-stop.md
source_hash: "7e9b2c25"
translator: agent:g2-ch10
reviewed_by: ""
---

Hãy lấy một *E. coli* bình thường và cho nó ăn bất cứ thứ gì trừ lactose. Nó hầu như không làm ra LacZ. Thỉnh thoảng một thể đột biến xuất hiện, và nó lúc nào cũng làm ra LacZ, có lactose hay không. Các nhà di truyền học gọi một thể đột biến như thế là *cơ định*.

François Jacob và Jacques Monod thu thập nhiều thể đột biến ấy trong những năm 1950. Cái khuôn ở mục trước không giải thích được chúng. Chúng không có lactose, vậy mà enzyme của chúng có mặt và hoạt động.

## Ba protein cùng thay đổi

Các thể đột biến còn dạy một bài học thứ hai. Ngoài LacZ và LacY còn có một protein thứ ba, LacA, mà ích lợi của nó với tế bào ít rõ hơn. Ở một thể đột biến cơ định, cả ba đều có mà không cần lactose. Một thay đổi đã chạm tới ba protein cùng một lúc [@ullmann2011].

Các gene nằm cạnh nhau trên DNA theo thứ tự *lacZ*, *lacY*, *lacA*. Trước chúng có một [[promoter|promoter]], nơi [[rna-polymerase|RNA polymerase]] ngồi xuống và bắt đầu đọc (Chương 5, Phiên mã). Polymerase chép cả ba gene thành một [[messenger-rna|RNA thông tin]] dài. Nếu nó khởi đầu, tế bào được ba protein. Nếu nó không khởi đầu, tế bào không được protein nào.

::: definition def:g2-10-operon (Operon) {lean="none: a term of genetics"}
Một **operon** là một nhóm gene nằm cạnh nhau được đọc từ một promoter thành một RNA thông tin, cùng với đoạn DNA điều khiển việc đọc ấy.
:::

Jacob, Monod và hai cộng sự đặt ra từ này năm 1960 [@jacob1960]. Operon là một cách giữ các dụng cụ ở cùng nhau. Muốn ăn lactose thì cần cả protein mang lẫn enzyme, và có cái này mà thiếu cái kia là phí.

## Có cái gì đó đã mất

Ở phần lớn các thể đột biến cơ định, thay đổi nằm trong một gene thứ tư, *lacI*, ngay cạnh ba gene kia. LacI không góp phần vào việc ăn lactose. Vậy nó làm gì?

Một gene *lacI* lành có thể *chặn* ba gene, và gene hỏng thì không chặn được nữa. Hoặc một gene *lacI* hỏng làm ra cái gì mới *khởi động* chúng. Arthur Pardee, Jacob và Monod tìm ra cách phân biệt hai khả năng ấy. Họ dùng sự tiếp hợp của vi khuẩn, trong đó một tế bào từ từ luồn DNA của nó sang tế bào khác.

::: evidence ev:g2-10-genes-enter-a-cell (Các gene bước vào một tế bào chưa từng có chúng)
*Câu hỏi.* Một gene *lacI* lành có làm ra một chất chặn các gene *lac* không?

*Phương pháp.* Tế bào cho có các gene *lacZ* và *lacI* lành. Tế bào nhận có cả hai gene bị hỏng. Không có lactose, cũng không có gì giống nó. Trong lúc tiếp hợp, các gene lành đi sang tế bào nhận, và các tác giả đo LacZ từng phút một [@pardee1959; @ullmann2011].

*Đối chứng.* Khi không có lactose, không bên nào tự mình làm ra LacZ: bên cho vì các gene của nó đóng, bên nhận vì *lacZ* của nó hỏng.

*Kết quả.* Enzyme xuất hiện trong vòng vài phút sau khi *lacZ* đi vào. Chừng một giờ sau, việc làm ra nó dừng lại. Khi các tác giả thêm một chất cảm ứng, nó lại bắt đầu.

*Loại trừ.* Rằng gene *lacZ* lành cần lactose mới được đọc. Trong một tế bào chưa từng có LacI hoạt động, nó được đọc ngay. Sự dừng lại đến sau, như thể một chất phải tích tụ lên đã.

*Còn bỏ ngỏ.* Thí nghiệm không nói chất ấy là gì. Lúc đầu các tác giả nghĩ đó là RNA.
:::

Vậy gene *lacI* lành làm ra một cái phanh. Cái phanh cần thời gian để tích tụ, nó có mặt khắp tế bào, và lactose nhả nó ra. Đây là điều khiển bằng cách *chặn*. Các gene đã sẵn sàng để được đọc, và việc tế bào phải làm là buông ra.

::: definition def:g2-10-repressor (Protein ức chế) {lean="none: a term of molecular biology"}
Một **protein ức chế** là một protein gắn vào một chỗ nhất định trên DNA và ngăn RNA polymerase đọc các gene nằm cạnh chỗ đó.
:::

## Chín phân tử trong một tế bào

Trong nhiều năm, protein ức chế là một ý tưởng chứ chưa phải một vật. Walter Gilbert và Benno Müller-Hill bắt được nó năm 1966. Họ dùng một phân tử nhỏ tên là IPTG. Nó nhả phanh như lactose, nhưng LacZ không cắt được nó, nên nó ở lại. Họ làm cho nó có tính phóng xạ.

Họ cho dịch của các tế bào đã phá vỡ vào một cái túi nhỏ. Thành túi có những lỗ cho IPTG đi qua và giữ protein lại. Bên ngoài là IPTG phóng xạ. Sau một thời gian, bên trong có nhiều IPTG hơn bên ngoài. Vậy có một vật lớn trong túi đang giữ IPTG. Dịch từ các thể đột biến không có *lacI* hoạt động thì không giữ gì cả [@gilbert1966].

Vật ấy là một protein. Bốn chuỗi, mỗi chuỗi 360 amino acid, ghép thành một protein ức chế. Một so sánh cẩn thận giữa các mô hình và các phép đo cho $8.8 \pm 0.8$ protein ức chế bốn chuỗi trong một tế bào bình thường [@garcia2011].

::: example ex:g2-10-find-the-spot (Chín protein ức chế đi tìm một chỗ)
DNA của *E. coli* K-12 có khoảng 4 600 000 cặp base, và gần như cặp nào cũng có thể là chỗ bắt đầu của một nơi mà protein ức chế ngồi vào. Chỉ một chỗ là đúng.

*Chỗ đúng phải giữ tốt hơn bao nhiêu?* Hãy cho chín protein ức chế chia nhau mọi chỗ. Nếu chỗ đúng không giữ chúng tốt hơn chỗ khác, nó chỉ đầy trong $9/4600000 = 0.00000196$ thời gian, tức hai giây trong một triệu giây. Muốn đầy một nửa thời gian, nó phải giữ tốt hơn $4600000/9 = 511000$ lần.

*Điều rút ra.* Protein ức chế giữ DNA nào cũng được một chút. Nó phải giữ một đoạn, mà @sec:two-copies-tell-what-can-travel sẽ chỉ ra, tốt hơn gấp bội.
:::

## Cái gì nhả phanh

Phân tử nhỏ nhả phanh cũng có tên.

::: definition def:g2-10-inducer (Chất cảm ứng) {lean="none: a term of molecular biology"}
Một **chất cảm ứng** là một phân tử nhỏ gắn vào protein ức chế và làm cho nó buông DNA ra, nhờ đó các gene được đọc.
:::

Trong một tế bào gặp lactose, chất cảm ứng không phải là lactose. Đó là *allolactose*, một loại đường có cùng hai nửa nhưng nối ở chỗ khác. Chính LacZ làm ra nó từ lactose, bên cạnh công việc chính là cắt [@wheatley2013]. Vậy tế bào cần vài phân tử LacZ và LacY *trước khi* nó nhận ra được lactose. Nó có chúng, vì không cái phanh nào giữ kín hoàn toàn. IPTG là chất cảm ứng của phòng thí nghiệm.

Protein ức chế là một [[allosteric-protein>|protein dị lập thể]]. Cái túi cho chất cảm ứng nằm xa phần giữ DNA. Khi túi đầy, hình dạng của cả protein xê dịch một chút, và các phần đã giữ DNA không còn khớp nữa. Tập M1 cho thấy điều tương tự ở enzyme: tín hiệu ở một chỗ, tác dụng ở chỗ khác.

::: check chk:g2-10-stop-or-start
Giả sử gene *lacI* lành làm ra một chất hoạt hoá, tức một protein *khởi động* việc đọc. Một tế bào có gene *lacI* bị phá hỏng sẽ làm gì khi có lactose, và làm gì khi không có?
:::

::: check chk:g2-10-first-molecule
Một thể đột biến có gene *lacZ* không làm ra protein nào. Có lactose, và permease hoạt động. Tế bào này có làm ra nhiều RNA thông tin *lac* không? Và nếu bạn cho IPTG thì sao?
:::
