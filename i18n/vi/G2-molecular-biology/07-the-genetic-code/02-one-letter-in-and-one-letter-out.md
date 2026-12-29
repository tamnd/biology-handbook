---
title: Thêm một chữ, bớt một chữ
source: content/G2-molecular-biology/07-the-genetic-code/02-one-letter-in-and-one-letter-out.md
source_hash: "c3935290"
translator: agent:g2-ch07
reviewed_by: ""
---

Hãy đọc: HAICONCHÓCẮNHAICONMÈO. Nếu biết mỗi từ có ba chữ thì dễ: HAI CON CHÓ CẮN HAI CON MÈO. Bạn chỉ cần hai thứ, chỗ từ đầu tiên bắt đầu và độ dài của một từ.

Bây giờ hãy làm hỏng nó, như trong @fig:g2-07-sentence-strip.

::: figure fig:g2-07-sentence-strip {fig=g2-07-sentence-strip width=1 alt="Bốn hàng chữ trong các ô, xếp thành nhóm ba. Hàng 1, câu gốc: HAI CON CHÓ CẮN HAI CON MÈO. Hàng 2, mất một chữ: HAI ONC HÓC ẮNH AIC ONM ÈO, mọi nhóm sau nhóm đầu đều màu xám. Hàng 3, mất một và thêm một: HAI ONC HXÓ CẮN HAI CON MÈO, có hai nhóm màu xám và một chữ X đỏ. Hàng 4, thêm ba chữ: HAI CXO NCH XÓC ẮNX HAI CON MÈO, có bốn nhóm màu xám và ba chữ X đỏ."}
Một câu gồm những từ ba chữ, được đọc bởi một cái máy mỗi lần lấy ba chữ. Các từ màu xám là từ hỏng. Mất một chữ làm hỏng mọi thứ phía sau. Mất một chữ rồi thêm một chữ chỉ làm hỏng những từ ở giữa. Thêm ba chữ đưa người đọc về đúng nhịp.
:::

Người đọc mỗi lần lấy ba chữ không có cách nào nhận ra là thiếu một chữ. Sau chỗ mất, mỗi từ lấy chữ cuối của mình từ từ kế tiếp, cho đến hết dòng. Trong một chuỗi amino acid, điều này nghĩa là: đúng cho tới chỗ lỗi, và sai từ đó trở đi.

Nhưng hãy nhìn hàng thứ ba. Một lỗi thứ hai thuộc loại *ngược lại* đưa phần còn lại về đúng nhịp. Hai từ bị hỏng, và những từ khác vẫn như trước. Nếu hai từ hỏng ấy không quan trọng lắm, câu vẫn dùng được. Vậy hai lỗi có thể tốt hơn một lỗi.

Hàng cuối cùng là phép thử ta cần. Ba chữ được thêm vào, ở ba chỗ. Một chữ làm hỏng câu, và hai chữ cũng vậy. Với ba chữ, đoạn cuối lại đúng nhịp, vì *ba chữ là một từ*. Nếu mỗi từ có bốn chữ thì phải cần bốn.

Vậy đây là kế hoạch. Hãy tìm một gene mà bạn có thể thêm vào và bớt đi từng chữ một. Rồi đếm xem cần thêm bao nhiêu chữ để nó hoạt động lại.

## Một gene cho biết sức khoẻ của nó qua một đêm

Đó là một gene bạn đã biết từ Tập G1. Phage T4 sinh sản trong vi khuẩn *Escherichia coli*. Các thể đột biến ở phần DNA gọi là rII mọc trên chủng B, nhưng không mọc trên chủng K-12(λ). Vậy một đĩa K-12(λ) là một phép thử của gene. Nếu gene hoạt động, mỗi gia đình phage tạo ra một lỗ trong suốt trên thảm, một vết tan. Nếu không, thảm vẫn nguyên. Phần rII có hai đoạn, A và B, và mỗi đoạn đánh vần ra protein riêng của nó [@benzer1959].

Thể đột biến đầu tiên có tên FC 0. Nó nằm trong đoạn B, và được tạo ra bằng proflavin, một thuốc nhuộm màu vàng. Những thuốc nhuộm như thế có phân tử phẳng, lách được vào giữa hai cặp base cạnh nhau. Khi DNA có một phân tử thuốc nhuộm bên trong được sao chép, một base có thể bị thêm vào hoặc bị bỏ sót. Trong 126 thể đột biến tạo bằng một thuốc nhuộm loại này, chỉ 6 thể còn giữ được một chút hoạt động của gene. Trong những thể đột biến mà một base bị *thay* bằng một base khác thì khoảng một nửa còn giữ được [@crick1961]. Một chữ thêm vào hay mất đi là một lỗi nặng.

## Những lỗi chữa cho nhau

Người ta đặt phage mang FC 0 lên K-12(λ) với số lượng lớn. Thỉnh thoảng một con tạo ra một vết tan. Có hai lí do có thể. Lỗi cũ có thể đã biến mất. Đó là một [[reverse-mutation|đột biến nghịch]]. Hoặc lỗi cũ có thể vẫn còn đó, cùng với một lỗi thứ hai bù cho nó.

Một phép lai phân biệt được hai trường hợp. Hãy cho phage đã được chữa lai với một phage bình thường trong cùng một vi khuẩn. DNA của hai con có thể đứt và nối lại ở giữa hai lỗi ([[intragenic-recombination|tái tổ hợp nội gene]], Tập G1). Nếu có hai lỗi, một số con cháu sẽ mang lỗi thứ hai mà không mang lỗi thứ nhất. Đúng như thế đã xảy ra, trong ít nhất 18 trường hợp, còn sự quay lại thật thì chỉ gặp ở một hoặc hai trường hợp. Mỗi lỗi thứ hai nằm gần lỗi thứ nhất. Và mỗi lỗi ấy, khi đứng một mình, cũng làm hỏng gene.

Một lỗi thứ hai như thế được gọi là một *đột biến kìm hãm* (tiếng Anh là *suppressor*). Rồi nhóm ấy tìm đột biến kìm hãm của một đột biến kìm hãm, rồi lại tìm tiếp như thế cho những đột biến mới. Cuối cùng họ có khoảng tám mươi thể đột biến, tất cả đều ở phần đầu của đoạn B.

Họ cho mỗi thể một dấu. FC 0 mang dấu cộng. Các đột biến kìm hãm nó mang dấu trừ, và các đột biến kìm hãm một dấu trừ mang dấu cộng. Ý tưởng là một dấu cộng thêm một chữ và một dấu trừ bớt một chữ. Cũng có thể là ngược lại, và với lập luận này thì không có gì khác.

## Tiên đoán trước đã

Hãy viết ra mỗi ý tưởng về độ dài của từ cấm điều gì. Một dấu cộng là một chữ thêm vào. "Sống" nghĩa là gene có thể hoạt động, nếu vài từ hỏng nằm giữa các lỗi không gây hại.

| Các lỗi trong một gene | Từ hai chữ | Từ ba chữ | Từ bốn chữ |
| --- | --- | --- | --- |
| cộng | chết | chết | chết |
| cộng và trừ | sống | sống | sống |
| cộng và cộng | sống | chết | chết |
| cộng, cộng và cộng | chết | sống | chết |
| bốn lần cộng | sống | chết | sống |

Dòng thứ hai giống nhau ở cả ba cột. Vậy các cặp cộng với trừ cho biết bức tranh về chữ thêm vào và chữ mất đi là tốt, nhưng không cho biết một từ dài bao nhiêu. Dòng thứ ba và thứ tư mới quyết định.

::: evidence ev:g2-07-three-additions (Cần thêm bao nhiêu chữ để gene hoạt động lại?)
*Câu hỏi.* Gene phải nhận thêm bao nhiêu chữ thì đoạn cuối của nó mới lại đúng nhịp?

*Phương pháp.* Crick, Barnett, Brenner và Richard Watts-Tobin lai các phage mang lỗi đơn cho đến khi hai hoặc ba lỗi nằm trên cùng một mẩu DNA. Rồi họ đặt phage lên một thảm K-12(λ) và tìm vết tan [@crick1961].

*Đối chứng.* Mỗi lỗi đứng một mình không cho phage mọc. Hai phage, một con mang dấu cộng và một con mang dấu trừ, được đưa vào cùng một vi khuẩn. Chúng không giúp nhau. Vậy hai lỗi phải nằm trên *cùng* một DNA. Lỗi ở hai gene khác nhau thì giúp được nhau, như trong phép thử [[complementation|bổ trợ]].

*Kết quả.* Các cặp cùng dấu, 14 cặp, đều chết. Trong 34 cặp gồm một cộng và một trừ, 25 cặp mọc như phage bình thường hoặc gần như thế, và 9 cặp thì không. Rồi đến các bộ ba: năm bộ ba dấu cộng, và một bộ ba dấu trừ. Cả sáu đều mọc.

*Loại trừ.* Từ hai chữ, vì khi ấy hai dấu cộng đã đủ. Từ bốn chữ, vì khi ấy ba dấu cộng vẫn chết. Nó cũng loại trừ một thông điệp có kí hiệu ngăn giữa các từ. Một kí hiệu như thế sẽ đưa người đọc về đúng nhịp sau mỗi từ, và một chữ mất đi chỉ làm hỏng một từ.

*Còn bỏ ngỏ.* Nếu mỗi lỗi do thuốc nhuộm thêm *hai* chữ, từ sáu chữ sẽ cho cùng kết quả. Chính các tác giả đã nói thế: độ dài là ba, hoặc một bội số của ba.
:::

Chín cặp chết không nằm ở chỗ nào cũng được. @fig:g2-07-plus-with-minus cho thấy chúng.

::: figure fig:g2-07-plus-with-minus {fig=g2-07-plus-with-minus width=1 alt="Một bảng có bảy cột là các thể đột biến cộng, FC 41, 0, 40, 42, 58, 63 và 38, và bảy hàng là các thể đột biến trừ, FC 1, 86, 9, 82, 21, 88 và 87. Hai mươi lăm chỗ có vòng tròn xanh đặc nghĩa là mọc. Chín chỗ có hình vuông rỗng nghĩa là không mọc: bốn chỗ ở hàng FC 87, hai chỗ ở FC 88, và mỗi hàng FC 9, FC 82 và FC 21 một chỗ. Chín chỗ này nằm về phía dưới bên trái. Mười lăm chỗ có một chấm nhỏ vì bài báo không cho kết quả."}
Các cặp cộng với trừ trong một gene, trên chủng dùng để thử nó. Vòng tròn đặc nghĩa là mọc như phage bình thường hoặc gần như thế. Hình vuông nghĩa là không mọc. Dấu chấm nghĩa là bài báo không có kết quả. Vẽ lại từ bảng năm 1961 [@crick1961].
:::

Chúng dồn vào một góc, nên không phải ngẫu nhiên đã đặt chúng ở đó. Đoạn nằm giữa một dấu cộng và một dấu trừ được đọc sai nhịp. Các tác giả đoán rằng ở chín cặp này, trong những từ bị lệch có một từ mà tế bào không dùng được chút nào. Họ gọi nó là một rào chắn. @sec:the-frame-that-counts sẽ trở lại với nó.

Những cặp còn lại mang một điều bất ngờ. Trong 25 trên 34 trường hợp, một hàng từ sai không gây hại lớn. Giả sử chỉ 20 trong 64 từ có nghĩa, và 44 từ không có nghĩa. Khi ấy hầu như đoạn lệch nào cũng sớm vấp phải một từ rỗng. Vậy phần lớn các từ phải có nghĩa. Đó là một gợi ý về 43 từ còn dư trong phép đếm của ta.

::: principle prin:g2-07-triplet-code (Thông điệp được đọc theo từng bộ ba) {scope="messenger RNA read by ribosomes" evidence=ev:g2-07-three-additions}
Ribosome lấy thông điệp theo từng bước ba base, cạnh nhau, không có kí hiệu ngăn cách. Vị trí của từ đầu tiên ấn định mọi từ khác.

*Ngoại lệ.* Ở một ít chỗ trong một số thông điệp, trước hết là của virus, ribosome trượt đi một base và đọc tiếp trong một khung khác. Các base ở đó giúp nó trượt, và tế bào hoặc virus phụ thuộc vào sản phẩm bị lệch ấy [@alberts2023].
:::

::: example ex:g2-07-sum-of-signs (Cộng các dấu lại)
Một gene mất 7 chữ ở một chỗ. Xa hơn về phía sau, 4 chữ được thêm vào. Đoạn cuối có đúng nhịp không?

*Bước 1. Đặt dấu.* Phần mất là $-7$, phần thêm là $+4$. Tổng là $-3$.

*Bước 2. Chia cho ba.* $-3$ là một bội số của ba, nên các từ phía sau chỗ thứ hai đứng như trước.

*Bước 3. Nói mất gì.* Giữa hai chỗ ấy các từ bị lệch nhịp. Trong cả chuỗi thì thiếu đi một amino acid.

*Một trường hợp thứ hai.* Mất 5, thêm 4: tổng là $-1$, và mọi từ kể từ lỗi thứ nhất đều sai.
:::

::: check chk:g2-07-five-faults
Một phage có bốn lỗi cộng và một lỗi trừ trong đoạn B, tất cả gần nhau. Nó có mọc trên K-12(λ) không, nếu các từ bị lệch không gây hại? Nếu một phép lai làm mất lỗi trừ thì sao?
:::

::: check chk:g2-07-no-help-from-outside
Có người nói: "Cộng và trừ chữa được cho nhau vì mỗi bên làm ra một protein giúp bên kia." Đối chứng nào nói ngược lại?
:::

Đó là một chứng minh bằng cách đếm vết tan, và không ai nhìn thấy một base nào. Nó cho biết một từ dài bao nhiêu, chứ không cho biết một từ nào có nghĩa gì. Cùng năm ấy, hai người trong một phòng thí nghiệm gần Washington tìm ra từ đầu tiên, với một ống dịch từ vi khuẩn.
