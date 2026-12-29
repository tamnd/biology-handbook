---
title: Xoắn, phiến và khúc ngoặt
source: content/M1-proteins-and-enzymes/04-helices-sheets-and-turns/index.md
source_hash: "d6372d83"
translator: agent:m1-ch04
reviewed_by: ""
---

::: figure fig:m1-04-plate {fig=m1-04-plate width=1 alt="Ba hình vẽ từ trái sang phải. Trái: một dải giấy nghiêng có các nếp gấp thẳng đứng, trên đó là một chuỗi nguyên tử đi lên về bên phải. Giữa: chính dải giấy ấy được gấp ở mỗi nếp theo cùng một chiều, nên nó đã thành một cái ống đứng có khoảng hai vòng. Phải: đường đi của chuỗi trong một protein nhỏ, với một dải cuộn được tô màu nằm vắt qua bốn mũi tên dẹt."}
Một dải giấy, và điều nó nói được về một protein. Trái và giữa: một chuỗi protein vẽ trên giấy và gấp ở mỗi nếp theo cùng một chiều. Chấm đặc là nitrogen, chấm rỗng là oxygen, và mỗi góc là carbon. Đường đứt là một liên kết hydrogen. Phải: một protein nhỏ của vi khuẩn, vẽ theo các toạ độ đã đo (mục 2QMT của Protein Data Bank).
:::

Trong những tháng đầu năm 1948, Linus Pauling là khách ở Oxford, và ông bị cảm. Ông nằm trên giường đọc truyện trinh thám suốt hai ngày. Rồi ông thấy chán, và ông xin giấy, một cây bút chì và một cái thước [@osucoldlogic].

Ông vẽ khung của một protein lên tờ giấy, với các chiều dài và các góc liên kết mà ông biết từ những tinh thể nhỏ. Ông bỏ các mạch bên đi. Rồi ông gấp giấy theo những đường song song, mỗi đường đi qua một nguyên tử carbon mang mạch bên. Ông chỉnh các nếp gấp cho đến khi oxygen của một phần nằm gần NH của một phần khác. Chuỗi giấy đã thành một vòng xoắn. Về sau ông kể rằng ông quên hẳn cơn cảm [@pauling1973film].

Một con số làm hỏng niềm vui. Ảnh tia X của tóc cho thấy có một thứ trở lại sau mỗi 0,51 nanômét dọc sợi tóc. Vòng xoắn của ông thì trở về cùng một phía sau 0,54. Pauling cất vòng xoắn đi khoảng ba năm [@eisenberg2003]. Năm 1951 ông công bố nó cùng Robert Corey và Herman Branson, khi câu đố vẫn chưa có lời đáp [@pauling1951helix].

Hãy nhìn @fig:m1-04-plate. Vòng xoắn ở bên phải được đo trong một protein, và nó chính là vòng xoắn của tờ giấy. Một chuỗi protein có hàng trăm liên kết có thể quay. Vậy mà có hai hình trở lại trong hầu hết các protein đã biết, và những chỗ uốn ngắn nối chúng với nhau.

**Một dải giấy có thể biết gì về một protein?**

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao liên kết peptide phẳng, và vặn nó thì tốn bao nhiêu;
- gọi tên hai góc ở mỗi gốc, và đọc chúng trên một bản đồ;
- dựng một xoắn alpha từng bước, và tính chiều dài, số vòng và số liên kết hydrogen của nó;
- phân biệt phiến beta song song với phiến beta đối song, và nói các mép của phiến có thể làm gì;
- tìm một khúc ngoặt beta trong một chuỗi, và phân biệt hai kiểu thường gặp của nó;
- xét từ một trình tự ngắn xem xoắn hay sợi có khả năng hơn, và nói lời đoán ấy đáng tin đến đâu;
- trình bày các mô hình bằng giấy đã được kiểm tra như thế nào, và chúng đã sai ở điểm nào.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:m1-04-ready
1. Hai nhóm nào nối với nhau khi một liên kết peptide hình thành, và phân tử nhỏ nào rời đi? (Tập F3, Chương 15.)
2. Một liên kết hydrogen cần gì ở hai phía của nó? (Tập F2, Chương 5.)
3. Một phân tử được vẽ bằng hai công thức cộng hưởng. Nó có nhảy qua lại giữa hai công thức ấy không? (Tập F3, Chương 6.)
4. Bàn tay trái và bàn tay phải của bạn có cùng những phần ở cùng những khoảng cách. Vì sao găng tay trái không vừa bàn tay phải? (Tập F3, Chương 5.)
5. Một bánh xe quay 100 độ ở mỗi bước. Cần bao nhiêu bước để đi trọn một vòng?
:::

## Bản đồ của chương

@fig:m1-04-map cho thấy đường đi. Mục 1 và 2 xem xét một *tấm phẳng* của chuỗi và hai bản lề bên cạnh nó. Mục 3 đến 5 dựng ba *hình*. Mục 6 hỏi phần nào của một *chuỗi* nhận hình nào. Ở Mục 7, bạn gấp một xoắn bằng giấy.

::: figure fig:m1-04-map {fig=m1-04-map width=1 alt="Một bản đồ có bảy ô đánh số trong ba nhóm. Tấm phẳng: 1 liên kết phẳng, 2 hai góc. Các hình: 3 xoắn, 4 phiến, 5 khúc ngoặt. Chuỗi: 6 gốc nào ở đâu, 7 xoắn bằng giấy. Các mũi tên dẫn từ nhóm thứ nhất sang nhóm thứ hai và từ nhóm thứ hai sang nhóm thứ ba. Mỗi ô có một hình nhỏ."}
Đường đi qua chương. Các số là số của mục. Các mũi tên cho biết bạn cần gì trước khi đi tiếp.
:::

Một protein nhỏ đi cùng chúng ta qua mọi mục. Một số vi khuẩn thuộc chi *Streptococcus* mang trên bề mặt một protein gọi là protein G, thứ bám được vào các kháng thể. Một mảnh của nó chỉ có 56 gốc và tự gấp mà không cần giúp. Tên ngắn của mảnh ấy là GB1. Nó có một xoắn, một phiến và vài khúc ngoặt [@gronenborn1991].

## Tiên đoán

Hãy viết câu trả lời của bạn ra giấy trước khi đọc tiếp, và giữ tờ giấy lại.

1. Xoắn là một đường cuộn. Mỗi vòng của nó có bắt buộc phải chứa một số nguyên gốc không?
2. Cùng một đoạn mười một gốc được đặt vào một chỗ của GB1, rồi vào một chỗ khác. Nó có nhận cùng một hình ở cả hai lần không?

@sec:the-alpha-helix trả lời câu thứ nhất, và @sec:which-residue-goes-where trả lời câu thứ hai.
