---
title: Những tế bào chiếm chỗ
source: content/F7-laboratory-methods/03-knowing-your-material/02-cells-that-took-over.md
source_hash: "ec5cc901"
translator: agent:f7-ch03
reviewed_by: ""
---

Hai loại hạt rơi vào một chậu hoa. Một loại mọc nhanh hơn một chút. Cuối hè bạn chỉ còn thấy một loại. Một đĩa tế bào là một cái chậu như thế, chỉ khác một điều: cứ vài ngày lại có người đổ đi chín phần mười và cho phần còn lại vào một cái chậu mới.

## Cứ sáu mươi giờ khoảng dẫn lại tăng gấp đôi

Hãy lấy một dòng chậm có số tế bào nhân đôi sau \qty{30}{h}, và một dòng nhanh chỉ cần \qty{20}{h}. (Tập F1, Tăng trưởng, kể thêm về thời gian nhân đôi.) Bây giờ hãy để một tế bào nhanh rơi vào giữa một triệu tế bào chậm.

Hãy theo dõi cả hai trong \qty{60}{h}. Tế bào chậm nhân đôi hai lần, nên cứ một tế bào lúc trước nay có 4. Tế bào nhanh nhân đôi ba lần, nên có 8. So với tế bào chậm, tế bào nhanh đã hơn thêm một thừa số $8/4 = 2$. Khoảng dẫn tăng gấp đôi cứ sau hai ngày rưỡi.

::: example ex:f7-03-takeover (Một tế bào trong một triệu)
Bao lâu thì số tế bào nhanh bằng số tế bào chậm? Tỉ số của chúng phải tăng một triệu lần. Hãy đếm xem cần bao nhiêu lần tăng đôi của khoảng dẫn:
$$ 2^{10} = 1024, \qquad 2^{20} = 1024 \times 1024 = 1048576. $$
Vậy 20 lần tăng đôi của khoảng dẫn làm nên một thừa số khoảng một triệu. Mỗi lần mất \qty{60}{h}, và cả thảy mất $20 \times 60 = 1200$ giờ, tức 50 ngày. Đó là khoảng bảy tuần.

Với hai dòng bất kì, hãy lấy $1/20 - 1/30 = 1/60$, với các thời gian nhân đôi tính bằng giờ. Một chia cho hiệu này, \qty{60}{h}, là thời gian để khoảng dẫn tăng gấp đôi.
:::

@fig:f7-03-takeover vẽ tỉ lệ tế bào nhanh từ tuần này sang tuần khác. Hãy nhìn xem suốt bao lâu dường như chẳng có gì xảy ra. Sau bốn tuần, hai tế bào trong một nghìn là khách. Sau sáu tuần là một phần mười, sau tám tuần là 85 trong một trăm. Vào ngày cuối cùng mọi thứ trông khoẻ mạnh, như ngày đầu tiên. Cái đĩa đầy những tế bào khác.

::: figure fig:f7-03-takeover {fig=f7-03-takeover width=1 alt="Tỉ lệ tế bào nhanh từ tuần 0 đến tuần 12. Đường cong nằm sát số không cho đến tuần 4 và cắt đường đứt nét ở mức 50 phần trăm ngay sau tuần 7. Phía trên là ba cái đĩa, mỗi đĩa 100 tế bào: ở tuần 4 tất cả đều nhạt, ở tuần 6 có mười tế bào sẫm, ở tuần 8 có tám mươi lăm."}
Một tế bào nhanh giữa một triệu tế bào chậm, tính với các thời gian nhân đôi \qty{20}{h} và \qty{30}{h}. Mỗi cái đĩa cho thấy 100 tế bào. Đây là một mô hình, không phải một phép đo.
:::

::: model mod:f7-03-takeover (Cuộc đua của hai dòng) {lean="none: a model with made-up speeds"}
*Giả định.* Các tế bào được trộn đều. Mỗi loại giữ thời gian nhân đôi của mình, như thể loại kia không có ở đó. Mỗi lần đĩa được làm thưa, cả hai loại mất cùng một tỉ lệ.

*Phương trình.* Gọi $r$ là số tế bào nhanh trên mỗi tế bào chậm. Cứ sau \qty{60}{h} nó lớn gấp đôi. Tỉ lệ tế bào nhanh trong đĩa là $r/(1 + r)$.

*Chỗ mô hình sai.* Lúc đầu chỉ có một tế bào khách. Khi chín phần mười của đĩa bị đổ đi, tế bào duy nhất này cũng đi theo trong chín trên mười trường hợp. Vậy phần lớn vị khách mất ngay trong tuần đầu. Số ít còn lại thì đi theo đường cong.
:::

Vậy một giọt rơi nhầm có thể chẳng để lại gì. Nhưng một căn phòng bận rộn nhận rất nhiều giọt.

## Một người phụ nữ, và một dòng tế bào đi khắp nơi

Dòng thường chiếm chỗ của dòng khác nhất tên là HeLa. Những tế bào ấy đến từ Henrietta Lacks, người được chữa ung thư ở Baltimore năm 1951 và mất trong năm đó, và không ai hỏi bà rằng tế bào của bà có được nuôi, được gửi đi hay được bán không. Tập F9 kể về cuộc đời bà, và Tập C1 kể tế bào của bà đã dạy ta điều gì về sự tăng trưởng.

Tế bào của bà là dòng tế bào người đầu tiên [@lucey2009]. Từ phòng thí nghiệm của George Gey ở Baltimore, chúng đến tay các nhà nghiên cứu khắp thế giới. Trong những năm sau đó, nhiều dòng tế bào người khác được đặt tên, từ mô này đến mô khác.

## Một dạng, ở hết dòng này đến dòng khác

Stanley Gartler nghiên cứu các enzyme của máu người ở Seattle. Một enzyme trong số đó, glucose-6-phosphate dehydrogenase, có hai dạng thường gặp, A và B. Chúng làm cùng một việc, nhưng dạng A đi nhanh hơn một chút trong một bản gel có điện trường. (Chương 7, Điện di trên gel, cho thấy vì sao.) Một tế bào làm ra dạng nào là do DNA của nó quy định.

Ở Hoa Kì thời ấy, khoảng ba trong mười người Mỹ gốc Phi có dạng A, còn trong các gia đình đến từ châu Âu người ta hiếm khi gặp nó [@sivb2007].

Gartler kiểm tra 18 dòng tế bào người đã được công bố như những dòng riêng, mỗi dòng từ một người khác. Nếu những cái tên là đúng, bạn sẽ chờ đợi vừa có A vừa có B.

::: evidence ev:f7-03-gartler (Mười tám dòng có cùng một dạng enzyme)
*Câu hỏi.* Có phải 18 dòng tế bào người mang tên khác nhau đến từ 18 người khác nhau?

*Phương pháp.* Kéo enzyme của mỗi dòng đi qua một bản gel, nhuộm chỗ enzyme hoạt động, và ghi lại dạng: A hay B. Làm lại như thế với một enzyme thứ hai, cũng có vài dạng [@gartler1968].

*Đối chứng.* Hai dạng đã được biết từ máu người. Bạn sẽ đòi xem một mẫu của mỗi dạng trên cùng bản gel, vì chỉ một bản gel cho thấy được cả hai mới cho thấy được một khác biệt.

*Kết quả.* Cả 18 dòng đều có dạng A. Chúng cũng chung một dạng của enzyme thứ hai. HeLa có đúng hai dạng này.

*Loại trừ.* Kết quả loại trừ khả năng các dòng là một mẫu người ngẫu nhiên, như ví dụ sau tính ra.

*Còn bỏ ngỏ.* Với từng dòng một, kết quả nói "có thể là HeLa", vì nhiều người có dạng A.
:::

Chúng tôi không mở được bài báo năm 1968. Kết quả được kể lại theo một báo cáo năm 2007 [@sivb2007]. Một bài tổng quan năm 2009 ghi 19 dòng [@lucey2009].

::: example ex:f7-03-eighteen-times-a (Ngẫu nhiên thì khả năng là bao nhiêu?)
Hãy giúp cách giải thích kia hết mức có thể. Giả sử cả 18 người cho mẫu đều thuộc nhóm người hay có dạng A nhất, ba trong mười người. Xác suất để cả 18 người đều có nó là
$$ 0.3 \times 0.3 \times \dots \times 0.3 = 0.3^{18} = 3.9 \times 10^{-10}, $$
tức một trên 2,6 tỉ. Với những người cho thuộc nhiều nhóm, nó còn nhỏ hơn nữa.

Với một dòng, nó là ba trên mười. Một dấu có hai dạng nói được ít về một cái chai. Mười tám cái chai cùng nhau thì nói được nhiều.
:::

Hãy nghĩ ra một phản bác công bằng. Phải chăng tế bào thay đổi enzyme của mình trong đĩa, và lần lượt chuyển sang dạng A? Bạn có thể nuôi thật lâu tế bào của một người có dạng B, và xem chúng có bao giờ chuyển không. Bạn cũng có thể đọc thêm nhiều dấu. Năm 1980 Walter Nelson-Rees và cộng sự đọc tám enzyme cùng lúc, và năm dòng bị nghi có cả tám dạng của HeLa. Một bộ như thế gặp ở khoảng một trong 600 người [@nelsonrees1980].

Một enzyme có hai dạng: ba trên mười. Tám enzyme: một trên 600. Nếu có những dấu mà mỗi dấu có mười hay mười lăm dạng thì sao?

::: check chk:f7-03-guest-in-weeks
Một dòng chậm nhân đôi sau \qty{40}{h} và một vị khách sau \qty{24}{h}. Sau bao nhiêu giờ thì khoảng dẫn của khách tăng gấp đôi? Một vị khách trong một triệu cần bao nhiêu ngày để chiếm một nửa đĩa?
:::
