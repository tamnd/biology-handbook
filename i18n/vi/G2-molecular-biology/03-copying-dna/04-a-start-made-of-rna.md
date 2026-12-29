---
title: Mở đầu bằng RNA
source: content/G2-molecular-biology/03-copying-dna/04-a-start-made-of-rna.md
source_hash: "05b2f0dc"
translator: agent:g2-ch03
reviewed_by: ""
---

M13 là một virus của *E. coli*, một sợi trông như sợi tóc dưới kính hiển vi điện tử. Nó mang một vòng DNA chỉ có một mạch. Hãy cho vòng này vào ống với một DNA polymerase tinh khiết, magnesium và đủ bốn loại viên gạch. Mạch khuôn đã có, và nó dài hàng nghìn chữ. Bạn chờ một giờ, và chẳng có gì được làm ra. Enzyme không hỏng. Nó *gắn vào đầu 3' của một mạch*, mà ở đây không có mạch nào để gắn vào.

## Một mạch để gắn vào

::: definition def:g2-03-primer (Đoạn mồi) {lean="none: a part named by its use"}
**Đoạn mồi** là một mạch ngắn bắt cặp với mạch khuôn và đưa ra đầu 3' của nó. DNA polymerase bắt đầu ở đó.
:::

Hãy nghĩ đến khoá kéo trên áo khoác. Con trượt đóng các răng lần lượt, nhanh bao nhiêu cũng được, nhưng nó không bắt đầu được giữa khoảng không. Phải có người ghép hai đầu lại trước đã.

RNA polymerase thì khác. Chúng ghép được hai chữ đầu tiên trên một mạch khuôn trần, không cần mạch nào để gắn vào. Vì vậy tế bào bắt đầu bằng RNA. Một RNA polymerase đặc biệt, gọi là *primase*, viết vài chữ RNA trên mạch khuôn. Rồi DNA polymerase đi tiếp từ đó. Ở *E. coli* các đoạn mồi này dài khoảng mười chữ [@okazaki2017].

::: example ex:g2-03-primer-letters (RNA hết ở đâu và DNA bắt đầu ở đâu)
Một mạch khuôn đọc là 3'-GTCATTGACCGTAAC-5'. Primase viết một đoạn mồi năm chữ từ đầu bên trái, và DNA polymerase đi tiếp. Hãy viết mạch mới.

Bạn của G, T, C, A, T là C, A, G, T, A. Trong RNA, bạn của A là U, nên đoạn mồi là 5'-CAGUA.

Polymerase đi tiếp bằng DNA. Bạn của T, G, A, C, C, G, T, A, A, C là A, C, T, G, G, C, A, T, T, G.

Mạch là 5'-CAGUA ACTGGCATTG-3'. Năm chữ đầu là RNA, có U và có thêm một nhóm OH trên mỗi đường. Mười chữ kia là DNA.
:::

## Làm sao chúng ta biết?

Rifampicin chặn RNA polymerase của *E. coli* và không làm gì các DNA polymerase của nó.

::: evidence ev:g2-03-rifampicin (Việc sao chép có cần RNA để bắt đầu không?)
*Câu hỏi.* Tế bào có phải làm RNA trước khi bắt đầu được một mạch DNA không?

*Phương pháp.* Douglas Brutlag, Randy Schekman và Arthur Kornberg cho virus M13 vào *E. coli*. Ở đó vòng một mạch của nó nhận một mạch bạn và trở thành vòng kép. Họ thêm rifampicin và xem vòng kép có còn được làm ra không [@brutlag1971].

*Đối chứng.* Có hai nghi ngờ phải giải đáp. Có lẽ chất độc làm ngừng việc làm ra một protein cần thiết. Vì vậy một mẫu khác nhận chloramphenicol, chất này chặn việc làm protein nhưng để tế bào làm RNA. Và có lẽ rifampicin làm hại một thứ khác trong tế bào. Vì vậy thí nghiệm được lặp lại ở một thể đột biến có RNA polymerase không sợ thuốc này.

*Kết quả.* Rifampicin làm ngừng mạch bạn. Chloramphenicol thì không. Ở thể đột biến, rifampicin không làm gì cả.

*Loại trừ.* Rằng thuốc tác động qua việc thiếu protein, và rằng nó trúng một đích khác RNA polymerase.

*Còn bỏ ngỏ.* M13 mượn RNA polymerase thông thường của tế bào cho mạch đầu tiên của nó. Nhiễm sắc thể của tế bào dùng primase cho phần lớn các lần mở đầu, và rifampicin không chặn enzyme ấy.
:::

Một năm sau, Akio Sugino, Susumu Hirose và Reiji Okazaki tìm thấy RNA nối liền với những mẩu DNA non trẻ. RNA có khối lượng riêng lớn hơn DNA. Trong một gradient mật độ, các mẩu vừa làm xong đứng hơi quá xa về phía ngoài. Khi RNA bị phá bằng kiềm, chất để DNA nguyên vẹn, các mẩu dời về chỗ của DNA [@sugino1972].

## Dọn dẹp và nối kín

Nhiễm sắc thể hoàn chỉnh không có RNA trong đó. Phần mở đầu lại được lấy ra. Vòng của M13 cho thấy đủ các bước (@fig:g2-03-round-a-ring).

::: mechanism mech:g2-03-round-a-ring (Từ một mạch đến một vòng kép khép kín)
1. **Mồi.** Một RNA polymerase viết một đoạn mồi ngắn trên vòng.
2. **Dài ra.** Một DNA polymerase gắn các chữ vào đầu 3' của đoạn mồi. Nó chạy quanh vòng cho đến khi gặp lại đoạn mồi từ phía sau.
3. **Thay.** Một polymerase khác, DNA polymerase I, lấy RNA đi từng chữ từ đầu 5' của nó và đặt DNA vào chỗ ấy. Cuối cùng mọi chữ đều là DNA. Trên bộ khung vẫn thiếu một liên kết, và chỗ hở không thiếu chữ nào này gọi là *khe*.
4. **Nối kín.** [[dna-ligase>|DNA ligase]] nối nhóm OH ở 3' với phosphate ở 5' tại khe. Vòng có hai mạch nguyên vẹn.

::: figure fig:g2-03-round-a-ring {fig=g2-03-round-a-ring width=1 alt="Bốn vòng cạnh nhau. 1: một mạch đơn DNA với một mẩu RNA ngắn bắt cặp với nó. 2: một mạch DNA mới đã dài ra từ RNA gần hết vòng, với một polymerase ở đầu của nó. 3: RNA đã được thay bằng DNA và còn một chỗ hở trên bộ khung. 4: ligase đã nối kín chỗ hở, và vòng có hai mạch nguyên vẹn."}
:::
:::

Hãy để ý ai làm được việc gì. Polymerase lấp được một chỗ trống, nhưng không tạo được liên kết cuối cùng. Ở khe không thiếu chữ nào, nên không có triphosphate nào mang năng lượng đến. Ligase trả bằng năng lượng từ một phân tử nhỏ khác. Năm 1967 Bernard Weiss và Charles Richardson tìm thấy một enzyme như thế trong tế bào nhiễm virus T4 [@weiss1967], và cùng năm ấy các nhóm khác tìm thấy nó ở *E. coli*. Bạn sẽ dùng nó làm dụng cụ trong Chương 13, Cắt và nối DNA.

## Sao phải phiền phức thế?

Viết RNA, lại lấy nó ra rồi lấp chỗ trống: trông thật lãng phí. Đây là một lập luận bênh vực nó mà nhiều nhà sinh học thấy hay. Những chữ đầu của một mạch là khó viết đúng nhất, vì một cặp không có láng giềng nằm lỏng lẻo. Một enzyme cẩn thận từ chối đi tiếp từ một đầu nằm không vững. Vì thế nó cũng không bắt đầu được trên một mạch khuôn trần. Tế bào bèn để một enzyme kém cẩn thận hơn làm phần mở đầu, bằng RNA. RNA dễ phân biệt với DNA, nên phần mở đầu được đánh dấu là bản nháp, và về sau được thay bằng một bản chép cẩn thận [@alberts2023].

Một mạch trên vòng không có đầu mút nào phải lo. Còn nhiễm sắc thể trong tế bào của bạn thì mỗi cái có hai đầu mút. Khi đoạn mồi cuối cùng ở đầu mút bị lấy đi, phía sau nó không còn mạch nào để từ đó lấp chỗ trống. Vậy một sợi DNA thẳng sẽ mất một ít sau mỗi lần sao chép. Tế bào có một câu trả lời cho việc này, và Tập G9 sẽ kể.

::: check chk:g2-03-ligase-missing
Trong bốn bước trên vòng, mỗi lần thiếu một enzyme. Cuối cùng vòng trông thế nào nếu không có RNA polymerase, không có DNA polymerase I, và không có ligase?
:::

::: check chk:g2-03-two-drugs
Một thuốc mới làm ngừng việc sao chép DNA của M13 trong tế bào. Một người bạn nói: "Vậy nó chặn một RNA polymerase." Người bạn ấy nên lặp lại hai đối chứng nào của thí nghiệm trên trước tiên?
:::
