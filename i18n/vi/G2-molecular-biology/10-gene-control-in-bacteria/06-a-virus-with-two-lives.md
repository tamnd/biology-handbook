---
title: Một virus có hai cuộc sống
source: content/G2-molecular-biology/10-gene-control-in-bacteria/06-a-virus-with-two-lives.md
source_hash: "15cea23b"
translator: agent:g2-ch10
reviewed_by: ""
---

Chủng K-12 đi từ phòng thí nghiệm này sang phòng thí nghiệm khác trong nhiều năm. Rồi Esther Lederberg phát hiện ra rằng nó chở theo một hành khách. Khi trộn với một số vi khuẩn khác, nó làm ra những lỗ trong suốt trên thảm vi khuẩn của đĩa. K-12 mang một virus, và chưa ai để ý [@lederberg1953]. Virus ấy được đặt tên là *lambda*.

Lambda là một [[bacteriophage|thực khuẩn thể]], hay phage, tức virus của vi khuẩn (Chương 1, Gene làm bằng gì). Nó sống được theo hai cách. Theo cách thứ nhất, nó làm ra khoảng một trăm bản của chính nó, và tế bào vỡ tung. Theo cách thứ hai, nó đặt DNA của mình vào DNA của tế bào và nằm im.

::: definition def:g2-10-lysogeny (Trạng thái tiềm tan) {lean="none: a term of biology"}
**Trạng thái tiềm tan** là trạng thái trong đó một vi khuẩn mang DNA của một phage, sao chép nó cùng DNA của mình ở mỗi lần phân chia, và không làm ra phage.
:::

DNA nằm im ấy gọi là *prophage*, và vi khuẩn mang nó gọi là *thể tiềm tan*. Trạng thái này bền, nhưng nó có thể kết thúc. Hãy chiếu lên một thể tiềm tan một chớp tia tử ngoại làm tổn thương DNA của nó. Prophage thức dậy, làm ra phage mới, và tế bào vỡ tung. Lại là một công tắc, làm từ những bộ phận mà bạn đã biết.

## Một protein giữ yên lặng

Năm 1957, Dale Kaiser đi tìm những thể đột biến lambda không còn nằm im được nữa. Chúng làm ra những lỗ trong suốt, vì không tế bào nào sống sót thành thể tiềm tan. Các phép thử với hai thể đột biến trong một tế bào xếp chúng thành ba nhóm. Một gene, *cI*, lúc nào cũng cần có để giữ yên lặng [@kaiser1957]. Mười năm sau, Mark Ptashne phân lập được sản phẩm của nó [@ptashne1967]. Đó là một protein, *protein ức chế của lambda*. Ở thể tiềm tan, nó gần như là protein duy nhất mà prophage làm ra, và nó giữ cho mọi gene khác đóng.

Một lambda thứ hai từ bên ngoài không giết được một thể tiềm tan, và bạn nói được vì sao. Protein ức chế đi được: nó tìm ra các operator trên DNA mới và đóng chúng lại. Thể tiềm tan có một lambda thứ hai là một thể lưỡng bội từng phần do thiên nhiên làm ra.

## Ba chỗ nhỏ giữa hai promoter

Trái tim của công tắc là một đoạn ngắn của DNA lambda. Hai promoter nằm trên đó, quay lưng vào nhau. Từ một promoter, polymerase chạy sang trái và đọc *cI*, gene của protein ức chế. Từ promoter kia, nó chạy sang phải và đọc *cro*, rồi xa hơn là các gene để làm ra phage. Giữa chúng có ba operator, $O_\mathrm{R}1$, $O_\mathrm{R}2$ và $O_\mathrm{R}3$. Và hai protein tranh nhau các chỗ ấy: protein ức chế và *Cro*, một protein nhỏ gồm 66 amino acid.

::: evidence ev:g2-10-opposite-order (Hai protein, ba chỗ, thứ tự ngược nhau)
*Câu hỏi.* Làm sao hai protein gắn vào cùng ba chỗ lại có tác dụng ngược nhau?

*Phương pháp.* Alexander Johnson, Barbara Meyer và Mark Ptashne tinh sạch cả hai protein. Họ tìm xem mỗi protein phủ lên những chỗ nào khi lượng của nó tăng dần, và promoter nào vẫn hoạt động [@johnson1978].

*Đối chứng.* Cả hai protein được thử trên cùng một đoạn DNA, nên khác biệt giữa chúng không đến từ DNA.

*Kết quả.* Protein ức chế chiếm $O_\mathrm{R}1$ trước, rồi $O_\mathrm{R}2$, và $O_\mathrm{R}3$ sau cùng. Cro chiếm $O_\mathrm{R}3$ trước, và chỉ chiếm hai chỗ kia khi có lượng lớn hơn. Vậy một ít Cro đóng promoter của *cI* và để promoter của chính nó mở.

*Loại trừ.* Rằng hai protein có những chỗ khác nhau.

*Còn bỏ ngỏ.* Phép thử diễn ra trong ống nghiệm với các bộ phận tinh sạch. Tế bào thêm vào nhiều thứ, chẳng hạn một vòng DNA nối tới bộ operator thứ hai ở xa, mà công trình về sau tìm ra [@dodd2001].
:::

Hai sự thật nữa làm công tắc vững chắc. Hai cặp protein ức chế trên hai chỗ cạnh nhau chạm vào nhau và giữ nhau trên DNA. Đó là [[cooperative-binding>|liên kết hợp tác]], và Cro không làm thế [@johnson1979]. Vì vậy chỉ cần protein ức chế giảm một chút là cả hai chỗ cùng trống. Và protein ức chế ở $O_\mathrm{R}2$ chạm vào polymerase tại promoter của *cI* và giúp nó [@meyer1980]. Protein ức chế bật gene của chính mình. Cùng một protein là phanh cho promoter này và là kẻ trợ giúp cho promoter kia. @fig:g2-10-lambda-switch cho thấy điều gì theo sau.

::: mechanism mech:g2-10-lambda-switch (Từ yên lặng tới bùng phát) {assumes="a lysogen of lambda in E. coli"}
1. Yên lặng. Hai cặp protein ức chế ngồi trên $O_\mathrm{R}1$ và $O_\mathrm{R}2$. Chúng chắn đường tới *cro*, và chúng giúp polymerase đọc *cI*. Nhờ thế protein ức chế tự giữ nguồn cung của mình.
2. Tổn thương. DNA gãy bật protein RecA của tế bào lên. Với sự giúp đỡ của RecA, các phân tử protein ức chế tự cắt mình làm đôi. Các nửa không bám được theo cặp nữa, và các operator trống ra.
3. Bùng phát. Polymerase đọc *cro*. Cro chiếm $O_\mathrm{R}3$ trước, và điều này đóng *cI*. Các gene làm ra phage nối theo, và tế bào vỡ tung.

::: figure fig:g2-10-lambda-switch {fig=g2-10-lambda-switch width=1 alt="Ba khung, mỗi khung có một vạch DNA với gene cI ở bên trái, ba operator 3, 2, 1 ở giữa và gene cro ở bên phải. Khung a: các cặp protein ức chế màu cam ngồi trên 2 và 1, một mũi tên liền sang trái vào cI, một mũi tên đứt nét sang phải. Khung b: các protein ức chế bị cắt trôi phía trên các operator trống. Khung c: một Cro nhỏ màu lục ngồi trên 3, một mũi tên đứt nét sang trái, một mũi tên liền sang phải vào cro."}
Công tắc của lambda. (a) Yên lặng. (b) Sau tổn thương, protein ức chế bị cắt. (c) Cro giữ công tắc ở vị trí kia. Các con số gọi tên ba operator. Đây là hình vẽ.
:::
:::

Cú bám cuối cùng của Cro quan trọng đến đâu khi một prophage thức dậy thì còn bỏ ngỏ. Một nghiên cứu về sau thấy rằng nó ít quan trọng hơn người ta từng nghĩ [@dodd2001].

Rằng protein ức chế bị cắt là điều Jeffrey và Christine Roberts chứng minh năm 1975. Sau tia tử ngoại, hoặc sau một loại thuốc làm tổn thương DNA, nó hiện ra thành hai mảnh, nhưng chỉ ở tế bào có RecA hoạt động [@roberts1975]. Sau đó John Little chứng minh bằng các protein tinh sạch rằng protein ức chế tự cắt *chính nó* [@little1984]. Tế bào dùng cùng mẹo ấy cho chuông báo động của mình, với một protein ức chế khác giữ các gene sửa chữa. Vì vậy chuông báo động của tế bào chủ cũng thả lambda ra.

## Yên lặng vững đến đâu?

Little và Christine Michalowski đã đo điều đó. Trong một dịch nuôi không ai quấy rầy, khoảng một tế bào trong 100 000 đổi trạng thái. Mỗi tế bào như thế thả ra khoảng một trăm phage. Ở tế bào không có RecA, mỗi lần phân chia có chưa đến một trong một trăm triệu tế bào đổi. Vậy phần lớn các "tai nạn" ở tế bào bình thường là những lần báo động nhỏ, chứ không phải lỗi của công tắc [@little2010].

::: example ex:g2-10-free-phages (Phage trong một bình yên lặng)
Lấy \qty{1}{mL} dịch nuôi các thể tiềm tan, có 100 000 000 tế bào.

*Tế bào đổi trạng thái.* $10^{8} \times 10^{-5} = 1000$.

*Phage.* $1000 \times 100 = 100000$ trong mỗi mililít. Một dịch nuôi thể tiềm tan khoẻ mạnh lúc nào cũng có một ít phage.

*Protein ức chế phải giảm tới đâu?* Một tế bào có khoảng 250 chuỗi protein ấy, và công tắc lật khi còn 25 đến 50 chuỗi [@little2010]. Nếu tế bào lớn lên mà không làm thêm protein ức chế, còn $250/4 = 62.5$ sau hai lần phân chia và $250/8 = 31.25$ sau ba lần. Việc cắt làm xong điều đó trong vòng một thế hệ.
:::

## Lựa chọn đầu tiên diễn ra thế nào?

Khi một lambda đi vào tế bào, chưa có protein ức chế nào. Lanying Zeng và cộng sự quan sát từng tế bào một trong 1 394 tế bào nhiễm, với những phage phát sáng. Khi có một phage đi vào, khoảng một phần ba số tế bào trở thành thể tiềm tan. Càng nhiều phage vào cùng một tế bào thì tỉ lệ càng tăng [@zeng2010].

Số đếm của họ khớp với một quy tắc đơn giản. Mỗi phage trong tế bào tự quyết định, và tế bào chỉ thành thể tiềm tan khi *mọi* phage của nó đều chọn nằm im. Khả năng một phage chọn như vậy tăng lên khi có nhiều phage hơn chia nhau cùng một khoảng không gian.

::: check chk:g2-10-dna-from-outside
Một thể tiềm tan của lambda nhận DNA của một lambda thứ hai có ba operator đã đổi, đến mức không protein ức chế nào gắn được vào đó. Điều gì xảy ra với tế bào?
:::

::: check chk:g2-10-no-reca
Bạn chiếu tia tử ngoại lên những thể tiềm tan không có RecA. Điều gì xảy ra với prophage? Điều này cho bạn biết gì về tổn thương và công tắc?
:::
