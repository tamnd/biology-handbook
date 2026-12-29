---
title: Tế bào không có protein ấy
source: content/F7-laboratory-methods/13-antibodies/05-the-cell-without-the-protein.md
source_hash: "948f4084"
translator: agent:f7-ch13
reviewed_by: ""
---

Bạn sẽ thử thế nào một con chó săn được cho là chỉ lần theo một người? Bạn sẽ không chỉ xem nó có chạy theo lối người ấy đi không. Bạn sẽ thả nó vào một cái sân mà người ấy chưa từng đến. Nếu nó sủa ở đó, bạn biết đủ rồi.

Cái sân mà X chưa từng đến là một tế bào không có gene của X. Mọi thứ khác đều có ở đó: mọi protein khác, xà phòng, sữa, kháng thể thứ hai. Nếu tín hiệu mất, nó đã đến từ X. Nếu nó ở lại, nó đã đến từ thứ khác, và không lí lẽ nào cứu được.

::: definition def:f7-13-knockout-control (Đối chứng bất hoạt gene) {lean="none: a term of laboratory practice"}
**Đối chứng bất hoạt gene** là một mẫu lấy từ những tế bào mà gene của đích đã bị phá, được xử lí như mọi mẫu khác.
:::

Ở nấm men, việc này dễ từ lâu. Làn mất gene trong ví dụ xuyên suốt của ta thuộc loại này, và với Hsp104, một chủng như thế được làm ra năm 1990 [@sanchez1990]. Ở tế bào người, việc này tốn nhiều công cho đến khi có những công cụ cắt được một gene đã chọn. Chương 12, Can thiệp vào gene, kể về [[gene-knockout|bất hoạt gene]].

## 614 lọ ra toà

Chuyện gì xảy ra khi có người lấy những lọ đang được bán và thử tất cả theo cách này? Riham Ayoubi và cộng sự đã làm việc đó, cùng với mười công ty [@ayoubi2023]. @fig:f7-13-trial cho kết quả.

::: evidence ev:f7-13-bottles-on-trial (Kháng thể đang bán có tìm ra protein của mình không?)
*Câu hỏi.* Trong số các kháng thể mua được, bao nhiêu cái tìm ra đúng protein, và chỉ protein ấy?

*Phương pháp.* Nhóm lấy 614 kháng thể cho 65 protein người có liên quan đến tế bào thần kinh. Mười công ty cung cấp hàng của mình [@ayoubi2023]. Với mỗi protein, họ chọn một dòng tế bào người có làm ra nó. Rồi họ thử các lọ cạnh nhau trong tối đa ba cách dùng: trên bản thấm, để kéo protein còn cuộn ra khỏi dịch, và để nhuộm tế bào bằng một chất màu phát sáng.

*Đối chứng.* Cùng dòng tế bào ấy, nhưng không có gene của protein. Một kháng thể tốt cho tín hiệu ở dòng thứ nhất và không cho gì ở dòng thứ hai.

*Kết quả.* Trên bản thấm, 27 phần trăm các hỗn hợp từ động vật vượt qua, 41 phần trăm các kháng thể đơn dòng, và 67 phần trăm các kháng thể làm từ một gene đã biết. Khi nhuộm, các phần ấy là 22, 31 và 48 phần trăm. Hơn một nửa tổng số lọ hỏng trong ít nhất một cách dùng.

*Loại trừ.* Rằng một cái nhãn là đủ. Nó cũng loại trừ việc đổ lỗi cho người dùng, vì mọi lọ cho cùng một protein đều qua cùng những bàn tay.

*Còn bỏ ngỏ.* Đây là 65 protein trong vài dòng tế bào, và một cách làm cho mỗi cách dùng. Một lọ hỏng ở đây có thể làm được việc ở nơi khác, và ngược lại.
:::

::: figure fig:f7-13-trial {fig=f7-13-trial width=1 alt="Ba nhóm, mỗi nhóm ba cột: trên bản thấm có 27, 41 và 67 phần trăm kháng thể vượt qua, khi kéo ra khỏi dịch là 39, 32 và 54, khi nhuộm là 22, 31 và 48. Ở mỗi nhóm, cột cuối, kháng thể làm từ một gene đã biết, là cao nhất."}
Phần các lọ vượt qua phép thử trên tế bào có gene và mất gene [@ayoubi2023]. Trong mỗi nhóm, các cột từ trái sang phải là: hỗn hợp từ động vật, kháng thể đơn dòng từ các dòng tế bào, và kháng thể làm từ một gene đã biết.
:::

::: example ex:f7-13-pooled-share (Một tỉ lệ cho mọi bản thấm)
Bộ này có 258 hỗn hợp, 165 kháng thể đơn dòng và 191 kháng thể làm từ gene, tất cả là $258 + 165 + 191 = 614$. Bao nhiêu lọ vượt qua trên bản thấm? Với các tỉ lệ đã làm tròn, đó là $0.27 \times 258 + 0.41 \times 165 + 0.67 \times 191 = 265.3$ lọ, và $265.3/614 = 0.43$. Vậy một lọ rút thăm từ bộ này vượt qua với khả năng khoảng 43 phần trăm. Hãy nhớ con số này. Ở @sec:how-far-to-trust-a-positive nó sẽ là điểm xuất phát.
:::

## Điều gì đã tốt

Đây không phải là một câu chuyện buồn. Với một nửa đến ba phần tư số protein, tuỳ cách dùng, nhóm tìm được ít nhất một lọ tốt. Vậy với nhiều protein, công cụ đúng đã nằm sẵn trên một cái kệ, và câu hỏi chỉ là cái nào.

Các công ty đã đưa hàng của mình ra dù biết nó có thể hỏng. Sau đó họ rút 73 sản phẩm khỏi thị trường và đổi lời khuyên cho 153 sản phẩm khác. Và kết quả thì mở cho mọi người muốn xem trước khi mua.

Nghiên cứu còn hỏi công ty dựa vào đâu để giới thiệu một lọ. Khi căn cứ là một tế bào mất gene, 80 phần trăm các phép nhuộm đứng vững, 16 trong 20. Khi căn cứ là một phép thử yếu hơn, con số ấy là 38 phần trăm.

## Một trường hợp thật: protein đã mất chưa?

Cùng làn ấy cũng dùng được theo chiều ngược lại. Năm 2017, Ann Lin và cộng sự muốn biết tế bào khối u trong đĩa có cần một protein tên là MELK không. Họ phá gene của nó và thấy tế bào vẫn mọc như trước. Nhưng MELK đã mất hẳn chưa? Một gene bị cắt đôi khi vẫn cho ra một protein ngắn hơn.

Vì vậy họ dùng hai kháng thể bám vào hai vùng khác nhau, một vùng gần đầu và một vùng gần cuối chuỗi. Cả hai cho một vạch ở tế bào ban đầu và không cho vạch nào ở tế bào mất gene [@lin2017]. Nếu chỉ dùng một, người ta có thể đã bỏ sót một nửa còn lại.

Ở đây làn ấy thử hai điều trong một bức hình: các kháng thể là đúng, *và* protein đã mất.

## Đối chứng tốt nhất cũng có giới hạn

Có những gene không lấy đi được, vì tế bào sẽ chết. Khi ấy có thể hạ lượng protein xuống, như Chương 12, Can thiệp vào gene, kể, rồi xem tín hiệu có giảm theo cùng nhịp không. Hoặc có thể lấy một tế bào không bao giờ làm ra protein ấy và đưa gene cho nó. Cách này cho thấy bàn tay *có thể* tìm ra X. Nó không cho thấy bàn tay không tìm thấy thứ gì khác, vì X được làm ra nhiều đến mức mọi thứ khác đều nhạt đi bên cạnh.

Và đối chứng chỉ có giá trị cho cách dùng và cho loại tế bào mà nó được làm. Một kháng thể kháng thụ thể oestrogen beta đã được dùng rộng rãi cho mô trong nhiều năm. Năm 2017, Sandra Andersson và cộng sự thử 13 kháng thể nhắm vào protein này bằng nhiều cách, và trong lát mô chỉ một kháng thể tỏ ra đặc hiệu [@andersson2017]. Nhiều báo cáo trước đó đã dựa vào những kháng thể kia.

*Cái gì được đo?* Tín hiệu còn ở lại khi X đã mất. *Cái gì được giả định?* Rằng hai loại tế bào chỉ khác nhau ở gene này, và không còn mảnh nào của X. *Người đọc nên đòi xem gì?* Cả hai làn trên một tờ màng, với đối chứng nạp mẫu ở dưới.

::: check chk:f7-13-both-lanes-dark
Một kháng thể không cho vạch nào ở tế bào mất gene. Nó cũng không cho vạch nào ở tế bào bình thường. Một cửa hàng viết: "Đã vượt qua phép thử mất gene." Còn thiếu điều gì?
:::

::: check chk:f7-13-overfull-cell
Một lọ được giới thiệu vì nó cho một vạch mạnh ở những tế bào được làm đầy X từ một gene thêm vào. Điều này trả lời câu hỏi nào, và câu hỏi nào còn bỏ ngỏ?
:::
