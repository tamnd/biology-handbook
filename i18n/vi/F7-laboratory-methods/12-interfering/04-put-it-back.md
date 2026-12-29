---
title: Trả nó lại
source: content/F7-laboratory-methods/12-interfering/04-put-it-back.md
source_hash: "36117082"
translator: agent:f7-ch12
reviewed_by: ""
---

Chiếc radio rít, và bạn không chắc. Có phải do linh kiện 7 không? Hay bạn đã bẻ cong một sợi dây bằng tua vít? Hãy lắp linh kiện 7 trở lại. Nếu nhạc trở lại, đó là do linh kiện. Nếu tiếng rít còn đó, đó là do bạn.

Phép thử ấy cũng dùng được cho tế bào.

::: definition def:f7-12-rescue (Thí nghiệm phục hồi) {lean="none: a term of genetics"}
Trong một **thí nghiệm phục hồi** (rescue experiment), một bản chép còn hoạt động của gene bị thiếu được đưa cho những tế bào không có nó. Người ta nói gene ấy phục hồi tế bào khi thứ đã mất trở lại.
:::

## Bốn cột

Chủng không có gene của X không trở nên chịu được nóng. Giờ hãy cho nó gene ấy trở lại. Ở nấm men, việc này thường làm bằng một vòng DNA nhỏ mà tế bào giữ bên cạnh các nhiễm sắc thể và chép cùng với chúng. Một vòng như thế gọi là plasmid, và nó là vật mang của gene.

Cùng với gene, tế bào nhận thêm khá nhiều thứ: cái vòng, cái dấu trên vòng, việc xử lí đã đưa vòng vào. Mỗi thứ trong đó đều có thể làm tế bào dai sức hơn. Vì vậy cần một chủng thứ tư. Nó nhận cùng một vòng, từ cùng những bàn tay, mà *không có* gene của X. Tên nó là *vật mang rỗng*. @fig:f7-12-four-bars cho thấy cả bốn.

::: figure fig:f7-12-four-bars {fig=f7-12-four-bars width=1 alt="Một biểu đồ có bốn cột, mỗi cột có ba chấm: có gene khoảng 51 khuẩn lạc, mất gene 1, trả lại gene 45, vật mang rỗng 1. Dưới mỗi cột vẽ một tế bào: có một đoạn xanh trên nhiễm sắc thể, có một chỗ trống, có một chỗ trống và một vòng mang đoạn xanh, và có một chỗ trống cùng một vòng rỗng."}
Một thí nghiệm phục hồi trong bốn cột, ví dụ với số liệu tự đặt. Số khuẩn lạc từ 100 tế bào sau một lần làm ấm nhẹ rồi nóng gắt. Mỗi chấm là một mẻ cấy.
:::

::: example ex:f7-12-four-bars (Đọc bốn cột)
Đây là các con số của @fig:f7-12-four-bars. Chúng là tự đặt. Trong nghiên cứu thật cũng vậy, sức chịu nóng mất đi cùng với gene và trở lại cùng với nó.

| Chủng | Mẻ 1 | Mẻ 2 | Mẻ 3 | Trung bình |
| --- | --- | --- | --- | --- |
| có gene | 52 | 47 | 55 | 51,3 |
| mất gene | 1 | 0 | 2 | 1 |
| trả lại gene | 44 | 50 | 41 | 45 |
| vật mang rỗng | 1 | 2 | 0 | 1 |

So cột 1 với cột 2: mất gene làm mất $51.3 - 1 = 50.3$ khuẩn lạc trên 100 tế bào. So cột 3 với cột 4: gene mang về $45 - 1 = 44$. Vậy phần trở lại là $44/50.3 \approx 0.87$, tức 87 phần trăm.

Hai cột nào đi với nhau? Cột 3 được so với cột 4, vì hai cột này khác nhau ở gene và không ở gì khác. Cột 3 và cột 2 khác nhau ở gene *và* ở cái vòng.
:::

::: evidence ev:f7-12-hsp104-put-back (Gene của Hsp104 được trả lại)
*Câu hỏi.* Khi nấm men không có Hsp104 không trở nên chịu được nóng, có phải gene bị thiếu là nguyên nhân không?

*Phương pháp.* Sanchez và Lindquist trả gene bình thường lại cho chủng thiếu nó.

*Đối chứng.* Cũng chủng ấy khi chưa có gene, và chủng mẹ.

*Kết quả.* Chủng được trả lại gene lại trở nên chịu được nóng.

*Loại trừ.* Một thay đổi thứ hai ẩn ở chỗ khác trong DNA là nguyên nhân, vì gene của Hsp104 sẽ không chữa được nó.

*Còn bỏ ngỏ.* Protein ấy giúp bằng cách nào, và cần bao nhiêu [@sanchez1990]. (Chỉ đọc phần tóm tắt, và phần này không nhắc đến vật mang rỗng.)
:::

## Sự trở lại nói gì, và không nói gì

Hãy nhớ lại những nghi ngờ ở @sec:a-gene-cut-out. Chủng trong tủ đông có thể mang một thay đổi thứ hai. Nếu thay đổi này là lí do của những cái chết, gene của X sẽ không giúp được. Gene bên cạnh X có thể đã hỏng. Gene của X đặt trên một cái vòng không chữa được gene bên cạnh. Vậy một thí nghiệm trả lời hai nghi ngờ cùng lúc.

Nó cũng có những chỗ yếu riêng.

*Quá nhiều.* Một tế bào có thể giữ nhiều bản của cái vòng, và khi ấy nó làm ra nhiều X hơn trước rất nhiều. Có những lỗi che được bằng một trận lụt của một protein khác. Nếu quá nhiều X che đi một lỗi chẳng liên quan gì đến X, các cột trông vẫn y như thế. Vì vậy ở đây người ta cũng đo lượng. Chỗ tốt nhất cho gene được trả lại là chỗ cũ của nó.

*Quá muộn.* Một gene thiếu đúng lúc chiếc lá đang lớn thì không bù lại được khi lá đã lớn xong. Nếu không có gì trở lại, điều đó không cho thấy gene ấy vô can.

*Vẫn chưa có công việc nào.* Bốn cột cho bạn biết *rằng* X là bộ phận bị thiếu. Chúng không cho bạn biết nó làm gì.

Với nghi ngờ cuối ấy, có một phần thêm khéo léo. Hãy trả lại một bản chép trong đó một chữ cái đã được đổi, sao cho protein vẫn được làm ra mà không làm được việc. Nếu bản này không phục hồi tế bào, thì thứ bị thiếu là *công việc* của nó, chứ không phải một điều nào khác đi kèm với một đoạn DNA hay một cục protein.

## Phục hồi sau khi giảm biểu hiện gene

Một gene bị vặn nhỏ cũng có thể được phục hồi, nhưng có một chỗ vướng. RNA nhỏ vẫn còn trong tế bào. Nếu bạn đưa thêm đúng gene ấy vào, RNA thông tin của nó cũng bị phá như cái đầu tiên.

Mã di truyền giúp ta. Phần lớn các viên gạch của protein có thể viết bằng hơn một từ ba chữ cái. Vậy bạn có thể viết một gene cho ra *cùng một protein* bằng *những chữ cái khác*. RNA nhỏ không khớp với nó, và RNA thông tin của nó còn nguyên. Nếu bây giờ tế bào hồi lại, mất protein ấy chính là nguyên nhân. Nếu chúng vẫn yếu, hẳn RNA nhỏ đã làm thêm một việc khác. Một nhóm 22 tác giả viết ra điều này năm 2006, cùng với cách thứ hai: dùng vài RNA nhỏ không có gì chung ngoài cái đích [@echeverri2006].

::: check chk:f7-12-empty-carrier
Trong một nghiên cứu tự đặt, bốn cột là 60, 5, 58 và 52, theo cùng thứ tự như trên. Bạn kết luận gì về gene, và gì về cái vòng?
:::

::: check chk:f7-12-no-return
Một cây không có gene R có bộ rễ còi cọc. Gene được trả lại khi cây đã lớn, và rễ vẫn còi cọc. Hãy nêu hai cách giải thích.
:::
