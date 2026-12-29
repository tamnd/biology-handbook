---
title: Những đốm trên hạt ngô
source: content/G2-molecular-biology/14-genes-that-move/01-spots-on-a-maize-kernel.md
source_hash: "6217b1e3"
translator: agent:g2-ch14
reviewed_by: ""
---

Hãy ngâm một hạt ngô qua đêm rồi dùng dao cắt ngang. Dưới lớp vỏ mỏng, vốn thuộc về cây mẹ, là một lớp tế bào có thể có màu tím. Nó được gọi là [lớp aleurone]{.idx}. Mọi thứ nằm bên dưới là tinh bột, thức ăn cho cây con. Lớp này cùng với tinh bột là [nội nhũ]{.idx}. Vỏ hạt trong như thuỷ tinh, nên bạn nhìn xuyên qua nó tới lớp màu và thấy từng mảng của lớp ấy.

Một lớp như thế là nơi rất tốt để quan sát gene. Nó là một tấm dày đúng một tế bào, và nó lớn lên nhờ sự phân chia của vài tế bào ban đầu. Một tế bào đã thay đổi trao sự thay đổi ấy cho mọi con cháu của mình, và chúng nằm cạnh nhau. Vậy một thay đổi trong một tế bào về sau hiện ra thành một đốm.

## Một đốm cho biết thời gian

Sớm hay muộn, đó là điều mà kích thước đốm nói lên. Một tế bào thay đổi sớm trong lúc hạt lớn lên thì còn nhiều lần phân chia ở phía trước, và đốm của nó to. Một tế bào thay đổi lúc gần cuối thì cho một chấm.

::: example ex:g2-14-spot-clock (Hai đốm, hai thời điểm)
Một đốm 1 024 tế bào và một đốm 8 tế bào nằm trên cùng một hạt. Mỗi đốm bắt đầu trước lúc hạt ngừng lớn bao nhiêu lần phân chia? Hãy coi mọi tế bào phân chia cùng nhịp và không tế bào nào chết.

Một tế bào và con cháu của nó tăng gấp đôi sau mỗi lần phân chia, nên $n$ lần phân chia tạo ra $2^{n}$ tế bào.

*Đốm to.* $2^{10} = 1024$, vậy sự thay đổi đến trước lúc cuối 10 lần phân chia.

*Đốm nhỏ.* $2^{3} = 8$, vậy nó đến trước lúc cuối 3 lần phân chia.

Chênh lệch là $10 - 3 = 7$ lần phân chia. Một hạt có các đốm cùng cỡ thì đã có mọi thay đổi vào gần cùng một lúc.
:::

Bây giờ bạn đọc được bức tranh ở đầu chương. Một số hạt có vài đốm to, một số hạt có nhiều đốm nhỏ. Ở loại thứ nhất, các thay đổi đến sớm, khi lớp này còn ít tế bào. Ở loại thứ hai chúng đến muộn, khi nó đã có nhiều.

McClintock thấy rằng nhịp thời gian này được di truyền. Có thứ gì đó trong cây quyết định *khi nào*. Bà theo nó nhiều năm, và bà bắt đầu với một nhiễm sắc thể bị gãy.

## Một nhiễm sắc thể gãy ở đúng một chỗ

Ngô có mười cặp nhiễm sắc thể, và ở những tế bào thích hợp chúng đủ dài để phân biệt được dưới kính hiển vi. Trong Tập G1 bạn đã thấy Harriet Creighton và McClintock dùng nhiễm sắc thể 9 để chứng tỏ trao đổi chéo. Lần này là một cây có vai ngắn của nhiễm sắc thể 9 bị gãy hết lần này tới lần khác trong các tế bào, và luôn gãy ở cùng một chỗ, gần tâm động. McClintock đặt tên cho chỗ ấy: [*Dissociation*]{.idx} (sự tách rời), viết tắt là Ds [@mcclintock1950].

Điều gì xảy ra với mảnh gãy rời? Nó không có [[centromere>|tâm động]], nên các sợi kéo nhiễm sắc thể về hai phía không có chỗ bám vào nó. Ở lần phân chia kế tiếp nó bị bỏ lại và mất đi, cùng với mọi gene nằm trên nó. Ta có thể nhìn thấy điều đó trên hạt, nếu chọn gene cho khéo.

McClintock chọn những gene đánh dấu của hạt nằm thành một hàng trên vai ấy:

- *I* chặn màu tím. Khi không có nó, và có gene *C* trên nhiễm sắc thể kia, lớp aleurone có màu.
- *Bz* làm màu ấy thành tím sẫm. Nếu chỉ có dạng *bz* thì màu là màu đồng.
- *Wx* cho loại tinh bột mà iodine nhuộm thành xanh lam. Nếu chỉ có dạng *wx* thì tinh bột nhuộm thành nâu đỏ.

Thứ tự trên vai là *I*, *Bz*, *Wx*, Ds, tâm động [@mcclintock1953]. (Một gene đánh dấu thứ tư được bỏ qua ở đây.) Một cây bố mẹ cho nhiễm sắc thể *I Bz Wx* Ds, cây kia cho *C bz wx* không có Ds. Hạt nhạt màu, vì *I* thắng thế. Bây giờ hãy để nhiễm sắc thể gãy. @fig:g2-14-kernel-break cho thấy cái gì mất đi và bạn nhìn thấy gì.

::: figure fig:g2-14-kernel-break {fig=g2-14-kernel-break width=1 alt="Bên trái: hai bản của một vai nhiễm sắc thể. Bản trên mang I, Bz, Wx, rồi dấu Ds và tâm động là một chấm tròn. Bản dưới mang C, bz, wx và một tâm động. Ở giữa: vai trên đã gãy ở Ds, mảnh có I, Bz và Wx nằm rời ra và bị gạch chéo. Bên phải: một hạt nhạt màu có một mảng màu đồng, và cạnh nó là cũng hạt ấy đã cắt và nhuộm iodine: xanh lam khắp nơi, với một mảng nâu đỏ bên dưới mảng màu đồng."}
Một chỗ gãy, ba thay đổi. Mảnh từ đầu vai tới Ds mất đi cùng với *I*, *Bz* và *Wx* trên nó. Con cháu của tế bào ấy bộc lộ các tính trạng của nhiễm sắc thể kia, và bộc lộ tất cả trong cùng một mảng. Vẽ theo bài báo năm 1953. Nội nhũ còn có thêm một bộ nhiễm sắc thể nữa từ cây mẹ, ở đây được bỏ qua.
:::

::: evidence ev:g2-14-break (Các gene đánh dấu ra đi cùng lúc)
*Câu hỏi.* Một mảng màu là đột biến ở một gene tạo màu, hay là sự mất đi một mảnh nhiễm sắc thể?

*Phương pháp.* Các hạt nhận một nhiễm sắc thể 9 có *I*, *Bz*, *Wx* và Ds từ một cây bố mẹ, và một nhiễm sắc thể 9 có *C*, *bz*, *wx* từ cây kia. McClintock xem từng mảng về tất cả các tính trạng.

*Đối chứng.* Cũng phép lai ấy với những cây mà hạt có Ds nhưng không có chỗ gãy. Chúng nhạt màu toàn bộ, và tinh bột của chúng nhuộm xanh lam ở mọi nơi.

*Kết quả.* Mảng có màu là màu đồng chứ không phải màu tím, và bên dưới nó tinh bột nhuộm nâu đỏ. Các tính trạng của nhiễm sắc thể thứ hai hiện ra cùng nhau, trong cùng những tế bào [@mcclintock1953]. Dưới kính hiển vi, vai nhiễm sắc thể gãy ở chỗ của Ds [@mcclintock1950].

*Loại trừ.* Rằng từng gene đột biến riêng lẻ. Khi đó phần lớn các mảng sẽ cho thấy một tính trạng mới chứ không phải ba.

*Còn bỏ ngỏ.* Cái gì làm nhiễm sắc thể gãy ở chỗ này, và vì sao ở một số cây mà không phải ở những cây khác.
:::

## Ds cần một người bạn đồng hành

Điểm cuối ấy là điều bất ngờ tiếp theo. Ở một số cây Ds không làm gì cả. Nhiễm sắc thể vẫn nguyên vẹn, thế hệ này qua thế hệ khác. Khi lai với một số cây nhất định, nó lại gãy. Vậy cần có một nhân tố thứ hai, và McClintock gọi nó là [*Activator*]{.idx} (nhân tố hoạt hoá), viết tắt là Ac.

Ac có phải là một gene như những gene khác, được di truyền như một đơn vị không? Đếm thì biết. Cây thử có Ds cùng các gene đánh dấu và không có Ac. Hãy lai nó với một cây có một Ac trên một trong hai nhiễm sắc thể. Một nửa số giao tử mang Ac. Vậy một nửa số hạt phải có đốm.

::: evidence ev:g2-14-ac-test (Đếm hạt để tìm Ac)
*Câu hỏi.* Sự gãy ở Ds có phụ thuộc vào một nhân tố di truyền duy nhất không?

*Phương pháp.* McClintock lai các cây trong một gia đình với những cây thử mang *I* và Ds mà không có Ac, rồi đếm hạt nhạt màu và hạt có đốm trên các bắp.

*Đối chứng.* Những cây cùng gia đình mà theo các phép thử khác thì không có Ac.

*Kết quả.* Bảng cho tổng số của các bắp, do chúng tôi cộng từ Bảng 2 của bài báo năm 1953 [@mcclintock1953].

| Ac trong cây | Hạt nhạt màu | Hạt có đốm |
| --- | --- | --- |
| không có | 1 062 | 0 |
| một | 1 895 | 1 897 |
| hai | 85 | 1 301 |

*Loại trừ.* Rằng Ds tự gãy, và rằng nhiều nhân tố với tác dụng nhỏ cùng tham gia. Khi đó các cây sẽ không rơi gọn vào ba nhóm.

*Còn bỏ ngỏ.* Ac nằm ở đâu. Trong các phép lai nó không ở yên một chỗ.
:::

Hãy nhìn hàng giữa. Tung đồng xu cũng chẳng cho kết quả đẹp hơn. Với hai Ac nằm trên hai nhiễm sắc thể của một cặp, mỗi giao tử phải có một Ac, và mọi hạt phải có đốm. Nhưng 85 hạt không có, khoảng 6 trên 100. McClintock có sẵn một lời giải thích. Ở một số ít tế bào sẽ tạo ra hạt phấn hoặc trứng, Ac đã thay đổi hoặc đã rời khỏi chỗ của nó.

Ac cũng giữ nhịp thời gian. Một hạt có thể có một, hai hoặc ba liều Ac, vì nội nhũ có hai bộ nhiễm sắc thể từ cây mẹ và một bộ từ cây bố. Liều càng cao thì các chỗ gãy đến càng muộn, và các đốm càng nhỏ [@mcclintock1953]. Đó là người giữ nhịp của những chấm có viền sắc. Hồi ấy chưa ai biết liều làm điều đó bằng cách nào, và các phân tử ở mục sau chỉ trả lời được một phần.

## Chính chỗ ấy đã di chuyển

Tới đây Ds là một chỗ yếu trên nhiễm sắc thể. Rồi có một cây mà các chỗ gãy lại ở nơi khác. Các gene đánh dấu nói thế, và kính hiển vi cũng cho thấy thế. Trước đây Ds ở gần tâm động, bây giờ nó nằm giữa *I* và *Bz* [@fedoroff2012]. Hãy thử trên @fig:g2-14-kernel-break: lần này gene đánh dấu nào mất đi, và gene nào ở lại? Chỉ có *I* nằm phía ngoài chỗ gãy. Mảng ấy màu tím chứ không phải màu đồng, vì *Bz* vẫn còn đó.

Và ở một gia đình khác, Ds xuất hiện bên trong gene *C*, gene cần cho màu. Lần này không cần chỗ gãy nào. Gene im lặng, và hạt không có màu, dù ở một tế bào cũng không. Trông như một đột biến bình thường. Nhưng hãy đưa Ac vào bằng một phép lai, và những chấm tím hiện ra trên nền nhạt. Trong mỗi chấm, gene lại làm việc. @fig:g2-14-spots-strip đặt ba trường hợp cạnh nhau.

::: figure fig:g2-14-spots-strip {fig=g2-14-spots-strip width=1 alt="Ba cột. Phía trên mỗi cột là một thanh biểu diễn gene C, bên dưới là một hạt. 1: gene nguyên vẹn, có mũi tên liền ở chỗ bắt đầu, và hạt tím. 2: một khối ghi Ds nằm trong gene, mũi tên đứt nét, không có Ac, và hạt nhạt màu. 3: khối Ds rời khỏi gene ở từng tế bào riêng lẻ, có Ac, mũi tên liền, và hạt nhạt màu với các đốm tím."}
Ba hạt, một gene. Một gene tạo màu đang làm việc, cũng gene ấy khi có Ds bên trong, và điều xảy ra khi trong tế bào còn có Ac. Mỗi đốm tím sinh ra từ một tế bào mà Ds đã rời khỏi gene.
:::

Đó là loại đốm thứ hai, và chính loại này làm câu chuyện nổi tiếng. Loại thứ nhất mất một mảnh nhiễm sắc thể. Loại thứ hai lấy lại một gene.

::: definition def:g2-14-transposable-element (Yếu tố di truyền vận động) {lean="none: a term of biology"}
Một **yếu tố di truyền vận động**, gọi gọn là yếu tố vận động, là một đoạn DNA có thể tự chuyển tới, hoặc đặt một bản sao của mình vào, một nơi khác trong hệ gene của tế bào chứa nó.
:::

Ac là một yếu tố có thể di chuyển bằng phương tiện của chính nó. Ds thì không, nhưng nó di chuyển khi có Ac trong cùng tế bào. Chúng ta gọi loại thứ nhất là *tự chủ* và loại thứ hai là *không tự chủ*. Bạn sẽ thấy ở @sec:cut-and-paste-elements rằng cặp đôi kì lạ này có một lí do giản dị.

::: pitfall pit:g2-14-off-is-not-gone (Gene bị tắt thì vẫn còn đó)
Một hạt nhạt màu có Ds trong *C* trông giống hệt một hạt nhạt màu đã mất hẳn gene *C*. Không kính hiển vi nào thời ấy phân biệt được hai hạt. Phép lai với Ac thì làm được. Nếu có đốm, gene vẫn ở đó suốt thời gian ấy.
:::

## Người khác đã nghĩ gì

McClintock báo cáo về chỗ gãy và sự di chuyển của nó trong các kỉ yếu của Viện Carnegie, rồi năm 1950 trong một bài báo ngắn, và năm 1951 trong một bài nói dài ở Cold Spring Harbor. Evelyn Witkin, một nhà di truyền học có mặt hôm đó, nhớ lại "sự im lặng chết chóc" sau bài nói [@ravindran2012]. Từ đó nảy ra câu chuyện rằng suốt ba mươi năm không ai tin vào những gene di chuyển.

Nhà sử học Nathaniel Comfort đọc thư từ và các bài báo thời ấy, và thấy một điều khác. Việc các đoạn di chuyển được chấp nhận sớm, trước hết bởi những người làm việc với ngô, sau đó bởi những người làm việc với vi khuẩn. Cái bị nghi ngờ là ý tưởng lớn hơn của McClintock: rằng những đoạn ấy điều khiển cách một cơ thể phát triển từ một tế bào. McClintock gọi chúng là các yếu tố điều khiển [@comfort1999]. Ở điểm này các nghiên cứu về sau không đi theo McClintock. Những cây thử không có Ac nào vẫn lớn thành cây ngô trọn vẹn.

Sự im lặng còn có một lí do giản dị. Lập luận đi qua hàng chục phép lai, và phải biết rõ cây ngô mới theo được. Khi DNA vận động được tìm thấy ở vi khuẩn vào cuối những năm 1960 [@shapiro1969], trong những tế bào đơn giản lai được rất nhanh, người khác mới quay lại với các bài báo về ngô. Năm 1983 McClintock nhận Giải Nobel Sinh lí học hoặc Y học, và không chia giải với ai.

::: check chk:g2-14-bronze-or-purple
Trong phép lai của @fig:g2-14-kernel-break, một hạt có một mảng màu đồng, và tinh bột bên dưới mảng ấy nhuộm xanh lam. Nhiễm sắc thể đã gãy ở đâu? Bạn nghĩ gì về Ds ở cây này?
:::

::: check chk:g2-14-two-loose-ac
Một cây có hai Ac, nhưng nằm trên hai cặp nhiễm sắc thể khác nhau. Bao nhiêu phần số hạt sẽ có đốm trong phép lai phân tích?
:::

::: check chk:g2-14-pale-forever
Một dòng ngô có hạt nhạt màu. Khi lai với một cây có Ac thì một số hạt có đốm, và khi lai với một cây không có Ac thì không hạt nào có đốm. Bạn có thể nói gì về dòng ngô nhạt màu ấy?
:::
