---
title: Sao và dán
source: content/G2-molecular-biology/14-genes-that-move/04-copy-and-paste-elements.md
source_hash: "4795ac04"
translator: agent:g2-ch14
reviewed_by: ""
---

Tế bào nấm men có một loại yếu tố tên là Ty, dài khoảng 6 000 cặp base. Các gene của nó trông giống gene của một retrovirus, trong đó có gene cho enzyme phiên mã ngược. Nhưng không có virus nào đi ra từ tế bào nấm men. Ty có di chuyển dưới dạng RNA không? Bạn không thể nhìn thấy nó làm điều đó. Nhưng bạn có thể đặt một cái bẫy.

## Intron làm bẫy

Hãy nghĩ tới điều bạn biết từ Chương 6, Hoàn thiện RNA. Một [[intron|intron]] được cắt ra khỏi RNA và không bao giờ được cắt ra khỏi DNA. Vậy kẻ nào lên đường với một intron mà tới nơi không còn nó thì dọc đường đã từng là RNA.

Jef Boeke, David Garfinkel, Cora Styles và Gerald Fink dùng điều này năm 1985 [@boeke1985]. Họ lấy một yếu tố Ty, đặt một intron vào trong nó, và đặt nó sau một promoter mà họ bật được bằng đường galactose. Rồi họ để tế bào nấm men mọc lên và tìm các bản mới ở những nơi khác trong hệ gene. @fig:g2-14-intron-test cho thấy mỗi ý tưởng chờ đợi điều gì.

::: figure fig:g2-14-intron-test {fig=g2-14-intron-test width=1 alt="Phía trên: một thanh DNA, một yếu tố có intron vẽ bằng đường mảnh giữa hai hộp. Hai lối đi xuống. Lối bên trái, dưới dạng DNA: yếu tố được cắt ra hoặc được sao dưới dạng DNA, và bản mới vẫn còn intron. Lối bên phải, dưới dạng RNA: một RNA màu cam có intron, rồi RNA không còn intron, rồi một bản DNA không có intron ở nơi mới. Một dấu cho biết các bản mới trong nấm men trông như những bản bên phải."}
Cái bẫy. Nếu Ty di chuyển dưới dạng DNA, intron đi theo. Nếu nó di chuyển dưới dạng RNA, intron bị cắt bỏ khi hoàn thiện RNA và vắng mặt ở nơi mới. Trong các tế bào nấm men, nó đã vắng mặt.
:::

::: evidence ev:g2-14-intron-trap (Dọc đường Ty đã là RNA)
*Câu hỏi.* Yếu tố di chuyển dưới dạng DNA hay qua RNA?

*Phương pháp.* Một yếu tố Ty có một đoạn DNA chứa intron được đặt trên một [[plasmid|plasmid]], sau một promoter làm việc khi có galactose. Người ta thu các bản mới trong nhiễm sắc thể và xem xét DNA của chúng.

*Đối chứng.* Cũng những tế bào ấy khi không có galactose, lúc bản tin của Ty này hầu như không được tạo ra. Và yếu tố Ty trên plasmid, tới cuối vẫn còn intron của nó.

*Kết quả.* Khi có galactose, yếu tố di chuyển thường xuyên hơn nhiều. Trong các bản mới, intron đã mất, được cắt ra đúng ở những ranh giới mà việc cắt nối RNA cắt [@boeke1985].

*Loại trừ.* Rằng yếu tố di chuyển dưới dạng DNA. Người ta không biết cách nào lấy một intron ra khỏi DNA chính xác như thế.

*Còn bỏ ngỏ.* Có phải mọi yếu tố có enzyme phiên mã ngược đều di chuyển như thế này không. Mỗi loại cần một phép thử riêng.
:::

::: definition def:g2-14-retrotransposon (Retrotransposon) {lean="none: a term of biology"}
Một **retrotransposon** là một yếu tố di truyền vận động được sao thành RNA, được enzyme phiên mã ngược sao trở lại thành DNA, và được nối vào một nơi mới. Bản cũ ở nguyên chỗ của nó.
:::

Hãy đọc lại câu cuối. Bản cũ ở lại. Đó là khác biệt lớn so với Ac. Tế bào có thể tạo ra nhiều bản tin từ một yếu tố, và mỗi bản tin có thể thành một bản mới. "Sao và dán" là một cách nói ví von, nhưng nó nói đúng về số lượng.

## Loại làm đầy hệ gene của chúng ta

Yếu tố phổ biến nhất ở người có enzyme phiên mã ngược riêng là LINE-1, viết tắt là L1. Một bản nguyên vẹn có khoảng 6 000 cặp base và hai gene. Một gene cho một protein giữ RNA. Gene kia cho một protein lớn mang hai công cụ: một công cụ cắt DNA, và một là enzyme phiên mã ngược [@hancks2016]. Đường vào hệ gene của nó khác với đường của một virus. Bản sao được tạo ra ngay tại đích, như @fig:g2-14-line-strip cho thấy.

::: mechanism mech:g2-14-line-copy (L1 tự sao mình vào một nơi mới ra sao)
1. *Bản tin.* Tế bào đọc yếu tố, và RNA của nó đi ra tới các ribosome. Hai protein được làm ra ở đó và gắn vào RNA, thường là vào đúng RNA đã tạo ra chúng. Tất cả trở vào nhân.
2. *Cắt một mạch.* Protein lớn cắt một mạch của DNA, phần lớn là ở giữa T và A của 5'-TTTTAA-3'. Nhờ đó một đầu 3' có bốn T được tự do.
3. *Sao.* Đuôi A ở đầu 3' của RNA bắt cặp với bốn T này. Chúng là đoạn mồi, và enzyme phiên mã ngược sao RNA từ đuôi về phía đầu trước.
4. *Khép.* Mạch kia cũng bị cắt, một mạch DNA thứ hai được tạo ra, và các chỗ hở được khép lại. Các chữ cái ở giữa hai vết cắt bây giờ có mặt ở cả hai bên.

::: figure fig:g2-14-line-strip {fig=g2-14-line-strip width=1 alt="Bốn khung. 1, bản tin: một yếu tố trong nhiễm sắc thể, một RNA màu cam có đuôi A, và hai protein màu mận trên nó. 2, cắt một mạch: một chuỗi hai mạch có 5'-TTAAAA-3' ở trên và 3'-AATTTT-5' ở dưới; mạch dưới bị cắt giữa A và T đầu tiên. 3, sao: đuôi A của RNA bắt cặp với bốn T, và một mạch mới màu xanh lớn dần sang trái dọc theo RNA. 4, khép: một yếu tố mới có hai mạch trong nhiễm sắc thể, với một phần đứt nét ở đầu trước bị thiếu, và cùng một đoạn ngắn ở cả hai bên."}
L1 làm việc. Đích đã bị cắt dùng làm đoạn mồi. Ở khung cuối, bản sao ngắn hơn bản gốc, như phần lớn các bản sao.
:::
:::

Bước 3 bắt đầu ở đuôi và thường không tới được đầu trước. Hơn 99 trên 100 bản L1 trong hệ gene của chúng ta thiếu một phần đầu trước [@hancks2016]. Một bản như thế không có promoter và chỉ có một phần các gene. Nó sẽ không bao giờ tạo ra bản nào nữa. Nó nằm yên tại chỗ và được sao cùng nhiễm sắc thể, mỗi đột biến lại làm nó bớt giống chính nó thuở ban đầu.

Làm sao ta biết điều này? Việc chính chỗ cắt là đoạn mồi được chứng tỏ năm 1993 với một họ hàng của L1 ở tằm, trong ống nghiệm có protein tinh khiết, RNA của nó và một đích [@luan1993]. Và làm sao ta biết rằng một L1 của người có thể di chuyển? John Moran, Haig Kazazian và cộng sự đưa một L1 của người vào tế bào người nuôi trong đĩa, kèm một gene đánh dấu chỉ làm việc sau khi đã được cắt nối và sao ngược. Lại là cái bẫy intron. Các bản mới đã xuất hiện. Đổi một amino acid trong enzyme phiên mã ngược làm số bản mới giảm từ một trăm tới một nghìn lần [@moran1996].

## Kẻ đi nhờ vé của người khác

Tính theo số bản, yếu tố phổ biến nhất trong hệ gene của chúng ta là một yếu tố ngắn tên là Alu. Nó có khoảng 300 cặp base và không có gene cho protein nào. Vậy nó được sao bằng cách nào? Marie Dewannieux, Cécile Esnault và Thierry Heidmann đưa vào các tế bào nuôi trong đĩa một Alu có đánh dấu, và không có gì xảy ra. Khi họ thêm một L1, Alu di chuyển [@dewannieux2003]. RNA của nó được protein lớn của L1 nhận lấy.

Bạn đã gặp chuyện này rồi. Ds không có transposase và được transposase của Ac chuyển đi. Alu không có enzyme phiên mã ngược và được enzyme của L1 sao. Không bên nào cần có kế hoạch. Một trình tự khớp với một enzyme đang có mặt thì được enzyme ấy xử lí.

::: compare cmp:g2-14-five-elements (Năm loại đặt cạnh nhau)
| | Ac và Ds | Retrovirus | Ty | L1 | Alu |
| --- | --- | --- | --- | --- | --- |
| Đi đường dưới dạng | DNA | RNA | RNA | RNA | RNA |
| Bản cũ | rời đi | ở lại | ở lại | ở lại | ở lại |
| Enzyme sao chép | không có | phiên mã ngược | phiên mã ngược | phiên mã ngược | của L1 |
| Rời khỏi tế bào | không | có | không | không | không |
| Độ dài theo cặp base | 4 600 trở xuống | 7 000 đến 13 000 | 6 000 | 6 000, phần lớn ngắn hơn | 300 |
| Đoạn lặp của đích | 8 | 4 đến 6 | 5 | phần lớn 4 đến 20 | phần lớn 4 đến 20 |
:::

Các độ dài và đoạn lặp trong bảng lấy từ nhiều bài báo [@pohlman1984; @ictvretroviridae; @serrao2015; @farabaugh1980; @hancks2016].

::: check chk:g2-14-trap-for-ac
Cái bẫy intron sẽ cho thấy gì nếu bạn dùng nó với Ac?
:::

::: check chk:g2-14-tail-first
Vì sao các bản L1 bị cụt ở đầu trước mà không cụt ở phía sau?
:::

::: check chk:g2-14-relatives
Một retrovirus đi vào một tế bào sẽ trở thành trứng, và provirus của nó nằm trong một nhiễm sắc thể. Về sau một đột biến phá hỏng gene cho lớp vỏ ngoài của nó. Một triệu năm sau, dưới mắt một nhà sinh học nó trông như thế nào?
:::
