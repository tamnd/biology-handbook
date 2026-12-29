---
title: Ánh sáng xanh lục trong một con giun
source: content/F7-laboratory-methods/10-joining/04-a-green-glow-in-a-worm.md
source_hash: "f5dd37fe"
translator: agent:f7-ch10
reviewed_by: ""
---

Hãy chạm một sợi lông mi vào một con giun nhỏ trên đĩa, và nó lùi lại. Con giun là *Caenorhabditis elegans*, dài khoảng một milimét và trong như thuỷ tinh. Sáu tế bào trong thân nó cảm nhận cái chạm nhẹ này [@goodmansengupta2019]. Trong phòng thí nghiệm của Martin Chalfie ở Đại học Columbia, người ta đã tìm ra những gene mà các tế bào ấy cần. Một gene trong số đó, *mec-7*, làm ra một viên gạch cho những cái ống cứng bên trong tế bào. Gene này làm việc ở những tế bào nào?

Năm 1989 có ba cách để hỏi, và cách nào cũng bắt đầu bằng một con vật chết. Bạn có thể đưa vào một [[antibody>|kháng thể]] hay một đoạn dò có màu, nhưng trước đó phải mở lớp da. Bạn có thể nối công tắc của gene với một enzyme tạo ra phẩm xanh dương. Và trong một con vật chết bạn chỉ thấy một khoảnh khắc.

Ngày 25 tháng 4 năm 1989 Chalfie nghe một bài nói chuyện về những con vật phát sáng, và trong đó người nói nhắc đến một protein của sứa sáng lên màu xanh lục mà không cần ai giúp [@chalfie2008nobel]. Con giun thì trong suốt. Nếu chính tế bào của nó làm ra protein này, người ta chỉ cần nhìn.

## Ý tưởng: mượn một công tắc

Một gene có hai phần đáng chú ý ở đây. Một phần đánh vần ra protein. Trước phần ấy là một đoạn quyết định gene được đọc trong tế bào nào và khi nào. Ta gọi nó là công tắc; phần lớn đoạn ấy trong sách gọi là *promoter*. Mỗi tế bào của con giun có đủ mọi gene. Một gene chỉ làm việc ở nơi công tắc của nó đang bật.

Vậy hãy giữ công tắc và đổi phần còn lại, như @fig:f7-10-swap cho thấy. Đặt công tắc trước một gene có protein mà bạn nhìn thấy được. Khi đó bạn thấy công tắc làm việc.

::: definition def:f7-10-reporter-gene (Gene báo cáo) {lean="none: named by its use in an experiment"}
**Gene báo cáo** là một gene có sản phẩm dễ thấy hoặc dễ đo, và được nối với công tắc của một gene khác. Sản phẩm của nó cho thấy công tắc ấy bật ở đâu và khi nào.
:::

::: mechanism mech:f7-10-the-swap (Gene báo cáo cho thấy một tế bào như thế nào)
1. Ở nhà mình, công tắc của gene xúc giác nằm trước gene xúc giác. Tế bào đọc gene khi công tắc bật.
2. Trong một cái vòng, chính công tắc ấy được nối với gene của protein huỳnh quang xanh lục. Gene xúc giác ở lại bên ngoài.
3. Trong một tế bào xúc giác, những protein riêng của loại tế bào này ngồi lên công tắc. Tế bào đọc gene phía sau, làm ra protein xanh lục, và sáng lên trong ánh sáng xanh dương.
4. Trong một tế bào khác cũng có cái vòng ấy. Không có gì ngồi lên công tắc, gene không được đọc, và tế bào vẫn tối.

::: figure fig:f7-10-swap {fig=f7-10-swap width=1 alt="Bốn hình. a: một đoạn DNA có công tắc cam sọc và một gene xanh dương phía sau. b: vẫn công tắc ấy, nay có gene xanh lục của protein phát sáng phía sau. c: một tế bào với DNA mới; một protein tròn sẫm màu ngồi trên công tắc, và ba cái thùng xanh lục có tia sáng trôi trong tế bào. d: một tế bào khác với cùng DNA ấy; không có gì ngồi trên công tắc và không có thùng nào."}
Một công tắc đi mượn trong bốn bức tranh. Những cái thùng được vẽ to hơn nhiều so với DNA và tế bào. Thứ phát sáng là protein xanh lục chứ không phải protein của gene xúc giác, vốn không có trong vòng này.
:::
:::

Bản thân protein ấy là một cái thùng gồm 238 amino acid, dài khoảng 42 Å và rộng 24 Å, với nhóm phát sáng ở bên trong [@ormo1996]. Nó nhận ánh sáng xanh dương và phát ra ánh sáng xanh lục, như Chương 8, Ánh sáng, đã kể. Với con giun, một điểm quyết định tất cả: chuỗi ấy có tự làm ra nhóm phát sáng không? Khi đó nhiều người tin rằng con sứa có một enzyme riêng cho việc này. Nếu đúng vậy, gene sẽ cho một protein tối trong mọi con vật khác.

## Làm sao ta biết? Vi khuẩn trước, rồi đến con giun

::: evidence ev:f7-10-gfp-in-a-worm (Gene của sứa có phát sáng trong một sinh vật khác không?)
*Câu hỏi.* Gene của protein huỳnh quang xanh lục có đủ để một tế bào phát sáng không, khi không có gì khác của con sứa? Và khi đó nó có cho thấy được một gene của con giun làm việc ở đâu không?

*Phương pháp.* Douglas Prasher đã tách dòng gene ấy và gửi nó đi. Ghia Euskirchen, một nghiên cứu sinh, chỉ sao chép những chữ đánh vần ra protein, rồi đặt chúng vào một vòng trong *Escherichia coli*, sau một công tắc mà một hoá chất bật lên. Sau đó Yuan Tu đặt gene ấy sau công tắc của *mec-7*, và đưa vòng vào giun. William Ward so sánh ánh sáng của protein từ vi khuẩn với ánh sáng của protein từ sứa [@chalfie1994; @chalfie2008nobel].

*Đối chứng.* Vi khuẩn có cùng cái vòng mà không có gene của sứa. Với con giun: những tế bào mà hai phương pháp khác đã cho thấy với *mec-7*, là một kháng thể nhận protein của nó, và công tắc của nó nối với enzyme tạo phẩm xanh dương.

*Kết quả.* Vi khuẩn có gene sáng màu xanh lục, còn vi khuẩn đối chứng thì không. Ở giun non, bốn tế bào xúc giác sáng nhất, một cặp ở giữa thân và một cặp ở đuôi, và nhiều khi cả những sợi dài mảnh của chúng. Vài tế bào thần kinh khác cho ánh sáng từ yếu đến vừa. Hình ảnh ấy giống với hình ảnh của hai phương pháp cũ.

*Loại trừ.* Rằng cần một enzyme riêng của con sứa. Vi khuẩn không có enzyme nào như thế, và chúng đã sáng.

*Còn bỏ ngỏ.* Ánh sáng cho biết khi nào công tắc bật, nhưng không cho biết có bao nhiêu protein của chính con giun. Đoạn đi mượn có phải là trọn công tắc hay không thì phải thử với từng gene.
:::

Có một bài học nhỏ trong câu chuyện này. Các phòng thí nghiệm khác đã nhận cùng DNA ấy và không thấy ánh sáng. Họ cắt mảnh ra bằng một enzyme, nên mảnh vẫn mang vài chữ của con sứa nằm ngoài gene. Mảnh của Euskirchen chỉ chứa những chữ mã hoá và không gì khác, làm bằng phản ứng chuỗi polymerase [@chalfie2008nobel]. Cách làm ra hai đầu đã quyết định có ai thấy được gì hay không.

## Đọc bức ảnh

Bạn muốn thấy gì trong một bài báo, bên cạnh một con giun như thế? @fig:f7-10-worm có phần giải phẫu và ba bức ảnh.

::: figure fig:f7-10-worm {fig=f7-10-worm width=1 alt="Phía trên, một con giun nhìn từ bên trái, đầu ở bên trái. Sáu tế bào xúc giác: ALM, một cặp ở giữa thân, gần lưng; AVM, một tế bào ở nửa trước, gần bụng; PVM, một tế bào ở nửa sau, gần bụng; PLM, một cặp ở đuôi. Từ mỗi tế bào một sợi dài chạy về phía trước. Bên dưới, ba bức ảnh tối. Công tắc và GFP: ruột sáng mờ và các tế bào xúc giác sáng rõ. Không có GFP: ruột sáng mờ và không thấy gì khác. GFP, không công tắc: ruột sáng mờ và không thấy gì khác."}
Phía trên, sáu tế bào cảm nhận một cái chạm nhẹ. Hai nhóm là cặp, mỗi bên thân một tế bào, nên bạn thấy bốn đốm chứ không phải sáu. Bên dưới, bức ảnh và hai đối chứng mà người đọc đòi hỏi. Vẽ theo giải phẫu trong các mô tả đã công bố [@goodmansengupta2019; @katta2019]; tế bào và sợi được vẽ dày hơn thực tế.
:::

Hãy nhìn bức ảnh tối thứ nhất như thể nó nằm trong một bài báo, và hỏi bốn câu.

*Đã đo cái gì?* Ánh sáng xanh lục, ở những chỗ nhất định trong một con vật, vào một khoảnh khắc. Đó không phải là protein của *mec-7*, và cũng không phải là bản tin của gene.

*Phải giả định điều gì?* Rằng đoạn đi mượn chứa trọn công tắc. Rằng protein xanh lục gấp được trong mọi tế bào nơi nó được làm ra. Rằng một tế bào tối là vì công tắc tắt. Và rằng tế bào ấy có cái vòng: giun có thể mất những vòng như thế khỏi vài tế bào, nên một tế bào có thể tối vì nó không chứa gì.

*Đối chứng nào bắt được ánh sáng giả?* Ruột của con giun tự nó phát ra ánh sáng, và có những kính lọc làm ánh sáng ấy trông như xanh lục. Vì vậy bạn cần cùng loại giun mà không có gene, dưới cùng ánh sáng và cùng thời gian phơi sáng. Đó là [[blank|mẫu trắng]] của bức ảnh này. Còn một vòng có gene xanh lục mà không có công tắc cho thấy cái vòng có tự làm sáng vài tế bào hay không. Trong phần bài báo mà chúng tôi đọc được, các con giun được so với hai phương pháp cũ. Ở đó không mô tả con giun nào thiếu công tắc, nên đây là đối chứng mà bạn sẽ hỏi.

*Đối chứng nào bắt được bóng tối giả?* Một công tắc đã biết là bật trong mọi tế bào, nối với cùng gene xanh lục ấy.

::: pitfall pit:f7-10-light-has-a-memory (Ánh sáng có trí nhớ)
Cái thùng cần thời gian mới phát sáng, và sau đó nó thường tồn tại nhiều giờ. Vậy một tế bào có thể còn sáng khá lâu sau khi công tắc đã tắt. Bức ảnh của một gene báo cáo cho thấy những giờ đã qua chứ không phải phút hiện tại.
:::

::: check chk:f7-10-what-glows
Một gene báo cáo gồm công tắc của *HSP104* và gene xanh lục được đưa vào nấm men. Sau khi được làm ấm, tế bào sáng gấp ba lần. Đã đo cái gì? Điều gì về protein Hsp104 chưa được đo?
:::

::: check chk:f7-10-dark-cell
Ở một con giun có gene báo cáo, một trong hai tế bào ALM thì tối còn tế bào kia thì sáng. Hãy đưa ra hai cách giải thích. Làm sao bạn phân biệt chúng bằng cách nhìn hai mươi con giun?
:::
