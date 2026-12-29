---
title: Một mạch làm khuôn
source: content/G2-molecular-biology/05-transcription/02-one-strand-is-the-template.md
source_hash: "10c4b72f"
translator: agent:g2-ch05
reviewed_by: ""
---

SP8 là một phage của vi khuẩn đất *Bacillus subtilis*, và DNA của nó có sẵn một món quà cho người làm thí nghiệm. Một mạch của nó có mật độ lớn hơn mạch kia, vì mạch ấy có nhiều T và C hơn, ít A và G hơn. Hãy hâm nóng DNA tới khi hai mạch rời nhau, quay nó trong caesium chloride, và bạn được hai dải: một ống mạch nặng và một ống mạch nhẹ.

Năm 1963, Julius Marmur và C. M. Greenspan lấy RNA mà các tế bào nhiễm phage làm ra, và cho nó chọn giữa hai mạch [@marmur1963].

## Chọn giữa hai mạch

Có ba câu trả lời khả dĩ. Nếu cả hai mạch được chép, RNA phải bắt cặp với cả hai. Nếu tế bào lấy mạch này hay mạch kia một cách ngẫu nhiên, kết quả cũng vậy. Nếu chỉ một mạch được chép, RNA bắt cặp với một mạch và bỏ mạch kia.

::: evidence ev:g2-05-one-strand (Có phải cả hai mạch đều được chép?)
*Câu hỏi.* RNA của phage SP8 có đến từ cả hai mạch DNA của nó không?

*Phương pháp.* Các tác giả tách hai mạch của SP8 theo mật độ. Họ trộn từng mạch với RNA mà các tế bào nhiễm phage đã làm ra, và hỏi RNA và DNA có nối với nhau không.

*Đối chứng.* Hay là mạch nhẹ hoàn toàn không bắt cặp được? Không phải. Với một RNA đã được làm trên mạch nhẹ trong ống nghiệm, nó nối tốt.

*Kết quả.* RNA chỉ bắt cặp với mạch nặng [@marmur1963].

*Loại trừ.* Rằng cả hai mạch của phage này được chép, lần lượt hay cùng lúc.

*Còn bỏ ngỏ.* Đây là một phage. Ở DNA khác, mạch được chép có thể đổi từ gene này sang gene khác.
:::

Nó có đổi. Trong hệ gene của *E. coli*, một số gene chạy sang phải dọc theo một mạch, và những gene khác chạy sang trái dọc theo mạch kia [@blattner1997]. Vậy không mạch nào của nhiễm sắc thể là mạch được chép "duy nhất". Với mỗi *gene*, một mạch được chép.

::: definition def:g2-05-template (Mạch khuôn và mạch mã hoá) {lean="none: two terms of molecular biology"}
**Mạch khuôn** của một gene là mạch DNA mà RNA được dựng dọc theo nó. Mạch còn lại là **mạch mã hoá**. Nó có cùng trình tự với RNA, với T ở chỗ của U.
:::

Tên *mạch mã hoá* lúc đầu dễ gây hiểu lầm. Enzyme không chép nó. Nhưng các chữ của nó là các chữ của bản tin, nên sách và ngân hàng dữ liệu in mạch mã hoá, với đầu 5' ở bên trái. Cuốn sách này cũng làm như vậy.

## Từng chữ một

@fig:g2-05-two-strands cho thấy chỗ bắt đầu của một gene thật. Gene *lpp* của *E. coli* cho một protein nhỏ của màng ngoài, và bản tin của nó thuộc loại nhiều nhất trong tế bào.

::: figure fig:g2-05-two-strands {fig=g2-05-two-strands width=1 alt="Ba hàng ô có chữ. Hàng trên là mạch mã hoá từ 5' bên trái đến 3' bên phải: AACGCTACATGGAGATTAAC. Hàng dưới là mạch khuôn từ 3' đến 5': TTGCGATGTACCTCTAATTG. Trên mạch khuôn là RNA từ 5' đến 3': GCUACAUGGAG, mười một chữ. Một chữ A rời đứng ở đầu bên phải của RNA, với một mũi tên chỉ tới chỗ của nó trên một chữ T của mạch khuôn."}
Những chữ đầu tiên của bản tin *lpp* trên mạch khuôn. RNA có các chữ của mạch mã hoá, với U thay cho T. Đơn vị kế tiếp, một chữ A, vào ở đầu 3'. Trong tế bào, chỉ tám hay chín chữ cuối của RNA bắt cặp với DNA. Hình vẽ mười một chữ để quy tắc dễ thấy.
:::

Trong hình, mạch khuôn chạy từ 3' đến 5', ngược với RNA. Hai mạch của bất kì chuỗi xoắn kép nào cũng chạy ngược chiều nhau (Chương 2, Chuỗi xoắn kép), và một chuỗi xoắn gồm một mạch DNA và một mạch RNA không phải là ngoại lệ.

::: example ex:g2-05-write-the-rna (Từ DNA sang RNA theo hai cách)
Một mạch mã hoá đọc là 5'-GCTACATGGAG-3'. RNA là gì?

*Cách ngắn.* Chép mạch mã hoá và viết U thay cho T: 5'-GCUACAUGGAG-3'.

*Cách của enzyme.* Viết mạch khuôn bên dưới: 3'-CGATGTACCTC-5'. Bây giờ ghép cặp từng chữ, A với U, T với A, G với C và C với G. Bạn lại được 5'-GCUACAUGGAG-3'.

*Một cái bẫy.* Nếu ai đó cho bạn mạch khuôn viết từ đầu 5', 5'-CTCCATGTAGC-3', hãy quay ngược nó lại trước.
:::

## Bước nối thêm một đơn vị

Enzyme làm việc này là RNA polymerase. Samuel Weiss tìm ra nó trong gan chuột cống năm 1959, và Audrey Stevens cùng những người khác tìm ra nó ở vi khuẩn không lâu sau đó [@burgess2021].

::: definition def:g2-05-rna-polymerase (RNA polymerase) {lean="none: a term of biochemistry"}
**RNA polymerase** là một enzyme dựng RNA dọc theo một mạch khuôn DNA, mỗi lần một đơn vị.
:::

Hoá học ở đây là hoá học của Chương 3, Sao chép DNA, với vài thay đổi nhỏ. Mỗi đơn vị đến dưới dạng triphosphate: ATP, UTP, GTP hoặc CTP. Nếu nó bắt cặp với chữ của mạch khuôn trong trung tâm hoạt động, nhóm OH tự do ở đầu 3' của RNA tấn công phosphate thứ nhất của đơn vị. Hai phosphate rời đi cùng nhau, và RNA dài thêm một đơn vị.

Có ba điều khác với DNA polymerase.

- Các đơn vị có đường ribose, và U đứng ở chỗ của T.
- RNA polymerase không cần đoạn mồi. Nó tự nối được hai đơn vị đầu tiên. Vì thế một tế bào có thể bắt đầu một mạch DNA bằng một mẩu RNA ngắn.
- Mạch mới không ở lại trên mạch khuôn. Nó bong ra phía sau enzyme, và hai mạch DNA đóng lại. Vậy sau mỗi vòng gene vẫn nguyên vẹn, và polymerase kế tiếp có thể theo sau ngay.

## Đầu nào có trước?

Hãy nhìn hai đầu của một RNA đã xong. Đơn vị đầu tiên không có mạch nào để nối vào, nên nó giữ cả ba phosphate của mình. Đơn vị cuối cùng có một nhóm OH tự do ở đầu 3'.

Kiềm cắt RNA thành từng đơn vị, và hai đầu này cho hai sản phẩm mà không chỗ nào khác cho. Năm 1965, Hans Bremer và cộng sự dùng điều đó trên các chuỗi đang dài ra trong ống nghiệm, và thấy rằng chúng dài ra từ 5' đến 3' [@bremer1965]. Umadas Maitra và Jerard Hurwitz dùng một chất đánh dấu chỉ nằm ở phosphate ngoài cùng của đơn vị. Nó ở lại trong RNA, mỗi chuỗi một cái, tại đầu 5' [@maitra1965]. Đó là điều bạn chờ đợi nếu một chuỗi bắt đầu bằng một triphosphate nguyên vẹn. Ở phần lớn các chuỗi, đơn vị đầu tiên là A hoặc G.

## Một bản sao có lỗi

RNA polymerase có mắc lỗi. Charles Traverse và Howard Ochman dùng một phương pháp bắt được những lỗi ấy trong toàn bộ RNA của một tế bào. Với *E. coli*, họ tìm ra 4,63 chữ sai trong 100 000 chữ [@traverse2016].

::: estimate est:g2-05-faulty-messages (Bao nhiêu bản tin của một gene có lỗi?)
Hãy lấy một bản tin dài 1 000 chữ. Trung bình nó có $1000 \times 4.63/100000 = 0.046$ lỗi. Vậy khoảng một bản tin trong 20 bản có một chữ sai ở đâu đó.
:::

Với DNA thì đây là tai hoạ. Một chữ sai trong nhiễm sắc thể đi tới mọi con cháu của tế bào. Một chữ sai trong bản tin đi vào vài bản của một protein, và vài phút sau bản tin đã mất. Cũng chính đời ngắn ngủi đã giấu người đưa tin làm cho lỗi của nó rẻ.

::: check chk:g2-05-write-it
Một mạch khuôn đọc là 3'-TACGGTCA-5'. Hãy viết RNA kèm hai đầu của nó, và mạch mã hoá.
:::

::: check chk:g2-05-neighbours
Hai gene nằm cạnh nhau. Khuôn của gene thứ nhất là mạch trên, khuôn của gene thứ hai là mạch dưới. Mạch trên có đầu 5' ở bên trái. Hai polymerase đi theo những chiều nào?
:::
