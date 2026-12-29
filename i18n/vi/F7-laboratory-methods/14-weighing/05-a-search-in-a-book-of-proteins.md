---
title: Tìm trong một cuốn sách protein
source: content/F7-laboratory-methods/14-weighing/05-a-search-in-a-book-of-proteins.md
source_hash: "ed719f03"
translator: agent:f7-ch14
reviewed_by: ""
---

Ai đó ngân nga bốn nốt nhạc, và một người bạn nói ngay tên bài hát. Người bạn không dò ra giai điệu. Họ thuộc một nghìn bài, và một bài trong đó khớp.

Đọc một peptide từng chữ một chỉ được khi cái thang không khuyết bậc nào, mà phần lớn thang đều khuyết vài bậc. Nhưng ta thuộc các bài hát. Các gene của nấm men, của gà và của người đã được đọc, và từ một gene suy ra trình tự protein của nó. Vậy câu hỏi nhỏ lại: peptide nào *trong cuốn sách* khớp nhất?

## Từ một phổ đến một danh sách nghi phạm

Năm 1994, Jimmy Eng, Ashley McCormack và John Yates viết một chương trình đặt câu hỏi này trong hai vòng [@eng1994].

Vòng một dùng khối lượng. Chương trình cắt từng protein của cuốn sách trên giấy và giữ lại những mảnh nặng bằng ion đã chọn, trong một cửa sổ hẹp. Năm 1994, cửa sổ rộng một đơn vị về mỗi phía.

Vòng hai dùng các phần vỡ. Với mỗi nghi phạm, chương trình tính xem các phần b và y phải nằm ở đâu, như bạn đã làm bằng tay. Rồi nó đặt mẫu hình này lên phổ đo được và cho điểm mức độ trùng khớp. Các nghi phạm được xếp hạng, và kẻ đứng đầu nhận phổ ấy.

Ta hãy làm điều đó với phổ của mục trước, và với một phép thử khó. Ta giấu peptide của gà vào giữa tất cả những mảnh mà protein nấm men có thể cho.

::: example ex:f7-14-eighty-four (Một phổ và 84 nghi phạm)
*Vòng một.* Peptide nặng 1752,828. Nấm men có 83 mảnh giữa 1751,828 và 1753,828. Cùng với mảnh đúng của gà, ta có 84 nghi phạm.

*Vòng hai.* Một peptide 16 chữ có thể vỡ ở 15 chỗ, cho 15 phần b và 15 phần y. Ta tính một lần trúng khi phổ có một đỉnh cách phần tính ra không quá 0,02.

| Số lần trúng | 0 | 1 | 2 | 3 | 4 đến 24 | 25 |
| --- | --- | --- | --- | --- | --- | --- |
| Số nghi phạm | 20 | 35 | 25 | 3 | 0 | 1 |

*Kết quả.* Nghi phạm trúng 25 trên 30 là NTDGSTDYGILQINSR. Những kẻ sai khá nhất trúng ba lần. Mảnh sinh đôi có cùng các nguyên tử, NEANTNYNLLSATNSK, trúng hai.

*Điều cần nhớ.* Một nghi phạm sai cũng tình cờ trúng vài lần. Điều đáng kể là khoảng cách giữa kẻ đứng đầu và phần còn lại.
:::

@fig:f7-14-search cho thấy ba trong 84 nghi phạm. Hãy đặt một cây thước kẻ thẳng xuống từ các đỉnh cao, và bạn thấy điều chương trình thấy.

::: figure fig:f7-14-search {fig=f7-14-search width=1 alt="Phía trên là phổ đo được. Bên dưới là ba hàng vạch ở những chỗ tính ra của các phần vỡ. Vạch đậm và cao khi phổ có đỉnh ở đó, thấp và nhạt khi không có. NTDGSTDYGILQINSR có 25 vạch đậm trên 30, NEANTNYNLLSATNSK có 2 trên 30, và ASYDMSDTLYSYLPK có 3 trên 28."}
Ba nghi phạm dưới một phổ. Một vạch lam cao là một phần tính ra có đỉnh đo được ở đúng chỗ của nó. Nghi phạm đầu là của gà, hai nghi phạm kia là của nấm men.
:::

Cách đếm số lần trúng của chúng ta là cách cho điểm đơn giản nhất. Chương trình năm 1994 dùng một cách tinh hơn, còn ý tưởng thì vẫn thế.

::: evidence ev:f7-14-search-1994 (Một chương trình có gọi tên được peptide từ một cuốn sách không?)
*Câu hỏi.* Nghi phạm tốt nhất trong một cuốn sách trình tự có cho đúng tên của một phổ không?

*Phương pháp.* Ba nhà hoá học cắt *tất cả* protein của vi khuẩn *Escherichia coli* và của nấm men bánh mì, rồi cho chương trình tìm trong các trình tự đã biết lúc đó [@eng1994].

*Đối chứng.* Nghi phạm thứ hai của mỗi lần tìm. Khi hai kẻ đứng đầu có điểm gần như nhau, phổ không nhận được tên.

*Kết quả.* Các phổ tìm được trình tự trong những protein của hai sinh vật. Quy tắc cho khoảng cách là chênh nhau hơn 0,1, khi điểm cao nhất là 1.

*Loại trừ.* Ý cho rằng tất cả protein của một tế bào cùng lúc là quá nhiều cho cách gọi tên này.

*Còn bỏ ngỏ.* Trong một danh sách dài, kẻ đứng đầu sai thường xuyên đến mức nào.
:::

::: check chk:f7-14-always-a-best
Bạn tìm phổ của @fig:f7-14-spectrum trong cuốn sách của nấm men, không có protein của gà. Chương trình sẽ báo gì, và vì sao tự nó không thể báo "không có peptide nào như thế"?
:::

## Từ các peptide trở lại một protein

Chương trình gọi tên peptide. Bạn thì muốn một protein. Khi cả NTDGSTDYGILQINSR và GTDVQAWIR đều có trong danh sách, thì lysozyme đã ở trong ống.

Nhiều bài báo coi một protein là đã tìm thấy khi có hai peptide không xuất hiện ở protein nào khác trong cuốn sách. Một peptide mà hai protein có chung là bằng chứng cho "một trong hai, hoặc cả hai".

## Điều mà phép tìm kiếm không thấy

Danh sách thì dài, và người ta dễ đọc nó như danh sách của *mọi thứ*. Ba loại protein không có mặt trong đó.

*Những protein hiếm.* Máy chọn từng đỉnh, và bắt đầu từ các đỉnh cao. Trong một tế bào nấm men, có protein chỉ dưới 50 bản và có protein hơn một triệu bản [@ghaemmaghami2003]. Mảnh của một protein hiếm là một đỉnh nhỏ, và có thể không bao giờ đến lượt nó. Trong một lần chạy tốt dài 1,3 giờ, một nhóm cân lần thứ hai 80 460 ion nấm men đã chọn, và gọi tên được 3 977 protein [@hebert2014]. Đó là khoảng hai phần ba của 6 067 protein trong cuốn sách.

*Những protein có peptide không bay.* Có mảnh quá ngắn để gọi tên thứ gì, có mảnh dài hay giống dầu đến mức ở lại trên cột. Một protein có thể rất phổ biến mà vẫn có ít mảnh hợp với máy.

*Những protein có chung mọi peptide.* Nấm men có hai gene cho histone H2A, một protein mà DNA quấn quanh. Hai protein ấy chỉ khác nhau ở thứ tự của hai chữ: một bên có ATK ở nơi bên kia có TAK, và hai mảnh này nặng như nhau. Theo phép đếm của chúng tôi, với các mảnh dài 7 đến 30 chữ, 216 protein nấm men không có mảnh nào của riêng mình.

Vậy "không có trong danh sách" không có nghĩa là "không có trong tế bào".

::: check chk:f7-14-not-in-the-list
Một protein X được tìm thấy trong nấm men ở 37 °C và vắng mặt trong danh sách ở 25 °C. Các tác giả viết rằng X chỉ được làm ra khi ấm. Còn có thể là gì khác, và bạn xin xem gì?
:::

## Bao nhiêu? Lại là protein X

Chúng ta theo protein X, tức Hsp104, suốt tập này. Tế bào nấm men đi từ 25 °C sang 37 °C, và protein ấy nhiều lên. Phần sinh học là thật: thiếu protein này, nấm men được làm ấm nhẹ không trở nên chịu nóng [@sanchez1990]. Các con số ở đây là số đặt ra.

Một đỉnh có chiều cao, và nhiều phân tử hơn cho đỉnh cao hơn. Nhưng một chiều cao chỉ nói lên điều gì khi được so với *cùng* peptide ấy ở một mẫu khác. Hai peptide khác nhau bay khác nhau, ngay cả khi tế bào có số lượng của hai thứ bằng nhau. @fig:f7-14-hsp104 có ba mảnh xuất hiện trong Hsp104 và không ở protein nấm men nào khác.

::: figure fig:f7-14-hsp104 {fig=f7-14-hsp104 width=1 alt="Chiều cao đỉnh chia cho Pgk1, trên một trục từ 5 đến 200, nơi các bước bằng nhau là các thừa số bằng nhau. Mỗi peptide trong ba peptide của Hsp104 có ba vòng tròn rỗng cho 25 độ và ba vòng tròn đặc cho 37 độ. Ba mũi tên giữa các trung bình dài gần như nhau."}
Ba peptide của Hsp104 trong ba mẻ cấy ở mỗi nhiệt độ, với số đặt ra. Vạch ngang là trung bình. Các chiều cao đã chia cho chiều cao của Pgk1, một protein giữ nguyên lượng của nó.
:::

::: example ex:f7-14-three-witnesses (Ba peptide, một câu trả lời, với số đặt ra)
Bảng ghi các chiều cao của @fig:f7-14-hsp104.

| Peptide | 25 °C, ba mẻ cấy | 37 °C, ba mẻ cấy | Trung bình | Tỉ số |
| --- | --- | --- | --- | --- |
| ILDSALVTAAQLAK | 60, 48, 72 | 165, 206, 175 | 60,0 và 182,0 | 3,03 |
| VIGATTNNEYR | 24, 19, 29 | 66, 84, 72 | 24,0 và 74,0 | 3,08 |
| EASLQEELEPLR | 9, 7, 11 | 23, 29, 24 | 9,0 và 25,3 | 2,81 |

*Đọc xuống theo cột.* Peptide thứ nhất cao gấp khoảng bảy lần peptide thứ ba. Vậy mà mỗi phân tử Hsp104 cho mỗi thứ một mảnh, nếu mọi chỗ đều được cắt. Vậy các số này cho thấy các mảnh bay tốt đến đâu, chứ không cho thấy có bao nhiêu mảnh.

*Đọc ngang theo hàng.* Ở đây peptide là một, còn khác biệt nằm ở tế bào. Ba tỉ số là 3,03; 3,08 và 2,81, và trung bình của chúng là khoảng 3,0.

*Điều cần nhớ.* Hãy so một peptide với chính nó. Ba peptide cùng một câu trả lời đáng giá hơn một peptide.
:::

Bản thấm ở Chương 13 cũng cho mức tăng 3,0 lần, bằng một phương pháp khác với những sai số khác. Nếu một trong ba peptide không tăng, bạn sẽ hỏi hai câu. Có protein nào khác chung mảnh này không? Tế bào có gắn thêm một nhóm vào nó, khiến giờ nó đứng ở một khối lượng khác không?

Ba peptide của một mẻ cấy không phải là ba mẻ cấy. Độ tản có giá trị là độ tản giữa các mẻ cấy (Tập F4).
