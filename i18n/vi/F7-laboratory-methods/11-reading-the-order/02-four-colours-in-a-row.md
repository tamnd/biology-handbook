---
title: Bốn màu nối nhau
source: content/F7-laboratory-methods/11-reading-the-order/02-four-colours-in-a-row.md
source_hash: "bcbd4f26"
translator: agent:f7-ch11
reviewed_by: ""
---

Một dải giấy chạy ra từ máy in. Trên đó là những ngọn đồi bốn màu, ngọn này sau ngọn kia, như răng lược. Dưới mỗi ngọn đồi, máy tính đã in một chữ. Năm 1986, chiếc máy đầu tiên thuộc loại này được mô tả [@smith1986].

Bốn làn có một điểm yếu. Nếu một làn chạy nhanh hơn làn bên cạnh một chút, chẳng hạn vì bản gel ấm hơn ở giữa, thứ tự bị xáo lẫn. Cách chữa là cho mọi chuỗi chạy trong *một* làn. Nhưng khi ấy bạn cần một dấu hiệu khác để biết mỗi chuỗi đã kết thúc ở chữ nào.

## Chất màu thay cho làn

Dấu hiệu ấy là một màu. Lloyd Smith, Leroy Hood và cộng sự buộc một trong bốn chất màu vào đoạn mồi, mỗi ống trong bốn ống một chất màu riêng [@smith1986]. Chép xong, họ đổ bốn ống vào nhau và cho hỗn hợp chạy qua một bản gel. Một chùm sáng chiếu vào bản gel ở gần đầu dưới. Mỗi nhóm chuỗi đi qua thì sáng lên bằng màu riêng của nó, và máy tính ghi lại đó là màu nào. Các chất màu hoạt động nhờ [[fluorescence|huỳnh quang]] (Chương 8, Ánh sáng).

Một năm sau, James Prober và cộng sự đặt chất màu lên *chữ dừng* [@prober1987]. Đó là một thay đổi nhỏ với hai cái lợi.

- Một ống là đủ. Cả bốn loại chữ dừng có thể ở chung trong đó, vì mỗi loại mang theo màu của mình.
- Một chuỗi kết thúc vì lí do khác thì vẫn tối. Khi enzyme rời ra, ở đầu chuỗi không có chữ dừng, nên không có chất màu. Vạch giả ở cả bốn làn mà bạn đã gặp ở @sec:chains-that-stop-early không còn nữa.

Ở cả hai dạng, các chuỗi lần lượt đi qua máy dò. Bức hình trong không gian đã thành bức hình trong thời gian, và @fig:f7-11-four-colours cho thấy hai khúc của nó.

## Đọc đường ghi

::: figure fig:f7-11-four-colours {fig=f7-11-four-colours width=1 alt="Hai đường ghi ánh sáng theo thời gian, mỗi đường gồm bốn nét màu. (a) Lúc đầu: hai mươi đỉnh hẹp đứng tách nhau, và dưới mỗi đỉnh là chữ của nó, A T G T C T T T A T C T T C A A A G T T. (b) Về cuối: các đỉnh rộng và nhập vào nhau. Bên dưới vẫn là những chữ ấy, nhưng ba chữ đã bị thay bằng N."}
Ánh sáng ở cuối một làn, do một chương trình vẽ từ phần đầu của gene mã hoá Pgk1 và một quy tắc cho độ rộng của các ngọn đồi. Nét liền là A (xanh lục) và T (cam), đứt nét là C và nét chấm là G. (a) Lúc đầu của lần chạy. (b) Cũng những chữ ấy, như chúng sẽ trông về cuối một lần chạy.
:::

::: example ex:f7-11-read-the-trace (Ba chữ trong một ngọn đồi)
Hãy tìm các chữ 6, 7 và 8 trong @fig:f7-11-four-colours. Ở (a) có ba ngọn đồi màu cam với hai chỗ lõm ở giữa, vậy là ba lần T.

Ở (b), ba ngọn đã nhập thành một ngọn đồi rộng. Độ rộng của nó vẫn cho biết nó chứa khoảng ba chữ. Nhưng chữ T thứ hai bắt đầu ở đâu? Chương trình không chắc, và nó viết N thay cho một trong ba chữ. Chuyện tương tự xảy ra với hàng ba chữ A.

Vậy chỗ *đầu tiên* mà phần cuối của một đường ghi bị sai là một hàng của cùng một chữ. Bạn sẽ gặp lại điều này ở một cái máy hoạt động theo cách khác.
:::

Vì sao các ngọn đồi rộng ra và nhập vào nhau? Mỗi nhóm chuỗi tản ra một cách ngẫu nhiên trong khi chạy, như mọi vật trôi dạt trong nước. Và bước từ độ dài này đến độ dài kế tiếp thì nhỏ dần theo tỉ lệ.

::: example ex:f7-11-one-letter-more (Thêm một chữ)
Một chuỗi 51 chữ dài hơn một chuỗi 50 chữ một phần là $1/50 = 0.02$, tức là 2 phần trăm. Một chuỗi 801 chữ dài hơn một chuỗi 800 chữ một phần là $1/800 = 0.00125$, ít hơn 16 lần. Bản gel phải phân biệt hai thứ gần như bằng nhau.
:::

Vậy việc đọc phải dừng ở đâu đó, và trong thực tế nó dừng sau 400 đến 800 chữ [@bentley2008]. Ở chỗ ấy không có bức tường nào. Sự nghi ngờ lớn dần từ chữ này sang chữ khác.

## Hai màu ở một chỗ

Hai ngọn đồi đứng ở *cùng* một chỗ, cả hai cao bằng nửa các ngọn bên cạnh, thì có nghĩa gì? Trong ống có hai loại DNA khác nhau ở một chữ. Đó có thể là một lỗi: một DNA thứ hai đã lọt vào ống. Đó cũng có thể là sự thật. Nhiều nấm men hoang dại có hai bản của mỗi nhiễm sắc thể, mỗi bản từ một tế bào bố hay mẹ. Nếu hai bản khác nhau ở một chữ, một nửa số chuỗi kết thúc bằng màu này và một nửa bằng màu kia. Đường ghi không phân biệt được hai trường hợp. Thứ giúp được là một mẫu trắng không có mạch khuôn, và một phần thứ hai của cùng nấm men, được lấy riêng ngay từ đầu (Chương 2, Đối chứng).

*Cái gì được đo?* Màu và độ mạnh của ánh sáng ở một chỗ, theo thời gian. *Cái gì được giả định?* Rằng các ngọn đồi đến theo thứ tự độ dài, và rằng mỗi ngọn là một chữ. *Nó hỏng ra sao?* Các ngọn đồi về cuối nhập vào nhau, trước hết ở những hàng của một chữ. *Người đọc đòi xem gì?* Đường ghi, cùng với các chữ.

Cách đọc này vẫn được dùng khi người ta chỉ hỏi về một đoạn ngắn. Một ví dụ là việc kiểm tra một đoạn DNA đã được nối (Chương 10, Nối DNA).

::: check chk:f7-11-double-from-here
Một đường ghi có các ngọn đồi đơn đến chữ 60. Từ chữ 61 trở đi, gần như chỗ nào cũng có hai ngọn, cho đến hết. Nấm men này có hai bản của gene. Khác biệt kiểu gì giữa hai bản làm cho mọi chữ phía sau thành đôi? (Hãy nghĩ về các độ dài.)
:::

::: check chk:f7-11-dark-chain
Chất màu trên đoạn mồi, hay chất màu trên chữ dừng: ở trường hợp nào bạn thấy được một chuỗi kết thúc vì enzyme rời ra? Hãy nói vì sao.
:::
