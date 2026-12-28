---
title: Khi lọ bị rò
source: content/L5-field-biology/13-counting-what-hides/04-when-the-jar-leaks.md
source_hash: "de587c46"
translator: agent:l5-ch13
reviewed_by: ""
---

Trên đảo Macquarie, xa về phía nam Tasmania, một nhóm gắn hai cái thẻ vào chân chèo sau của những con hải tượng phương nam non, *Mirounga leonina*. Mỗi con non còn được đóng một dấu nung ở sườn, và dấu này ở lại suốt đời.

Thẻ thì rơi. Một con hải tượng mất cả hai thẻ trông như một con chưa ai đánh dấu bao giờ. Chỉ có dấu nung làm lộ ra điều đó. Vậy nhóm có thể tính số hải tượng hai lần. Cho năm 2000, các thẻ cho 4 973 con và các dấu nung cho 3 238 con [@malcolmwhite2020]. Những dấu bị mất đã thêm vào con số hơn một nửa.

Một nơi có sự sống phá vỡ các quy tắc của cái lọ.

## Bốn điều mà phương pháp coi là đúng sẵn

::: model mod:l5-13-closed-jar (Một nơi giống như cái lọ) {lean="none: a list of assumptions in words; the exact statement is the proposition of Chapman"}
*Giả định.*

1. *Dấu ở lại.* Không con vật nào mất dấu, và không ai bỏ sót một dấu.
2. *Mỗi con vật có khả năng bị bắt như nhau*, dù nó dạn hay nhát.
3. *Lần bắt thứ nhất không làm thay đổi gì.* Một con có dấu vẫn dễ bắt như trước.
4. *Nơi đó đóng kín.* Giữa hai lần bắt không con nào sinh ra hay chết, đến hay đi.

*Kết quả.* Tỉ lệ con có dấu trong lần bắt thứ hai, tính trung bình, là tỉ lệ của chúng ở nơi đó.

*Chỗ nó thất bại.* Gần như ở khắp nơi. Hãy hỏi giả định nào thất bại ở đây, và nó đẩy con số về phía nào.
:::

Để tìm hướng, bạn cần một câu. **Quá ít con có dấu trong lần bắt thứ hai làm ước lượng quá cao, và quá nhiều làm nó quá thấp.** Số con ấy, $R$, đứng ở mẫu số của phân số.

## Mỗi lần một cú đẩy

Hãy lấy một cái ao có 200 con cá, 40 con có dấu. Tỉ lệ thật là $40 / 200 = 0.20$. Chúng ta dùng quy tắc đơn giản với tỉ lệ mà bạn chờ đợi, nên ở dưới không có may rủi, chỉ có cú đẩy. Mọi con số đều tự đặt.

::: example ex:l5-13-marks-lost (Một trong năm dấu bị mất)
*Cái còn lại.* Trong 40 con cá có dấu, 32 con còn mang dấu. Tỉ lệ trong ao là $32 / 200 = 0.16$.

*Điều bạn tính.* Bạn tin rằng 40 con có dấu, nên bạn tính $40 / 0.16 = 250$. Ước lượng cao hơn 50 con. Đó là câu trả lời cho dự đoán thứ hai.
:::

::: example ex:l5-13-trap-habit (Chúng quay lại, hoặc chúng tránh xa)
*Trong bẫy có thức ăn.* Cá có dấu vào bẫy dễ gấp đôi những con khác. Khi đó 40 con có dấu tính như 80, so với 160 con khác. Tỉ lệ của chúng trong lần bắt là $80 / 240 = 0.333$, và ước lượng là $40 / 0.333 = 120$, quá thấp.

*Cái bẫy đã làm chúng sợ.* Bây giờ chúng vào bẫy chỉ dễ bằng một nửa và tính như 20. Tỉ lệ là $20 / 180 = 0.111$, và ước lượng là $40 / 0.111 = 360$, quá cao.
:::

Người ta gọi những con vật như thế là *quen bẫy* và *sợ bẫy*. Hai từ ấy không nói con vật cảm thấy gì.

Ngay cả khi không có thói quen nào, các con vật vẫn khác nhau. Cho một nửa trong 200 con cá là dạn, và dễ vào lưới gấp ba lần nửa nhát. Trong 40 con của lần bắt thứ nhất, 30 con dạn và 10 con nhát. Trong lần bắt thứ hai lại có quá nhiều cá dạn, và vì thế quá nhiều dấu. Tỉ lệ ra 0,25, và ước lượng ra $40 / 0.25 = 160$, quá thấp.

Khi cái ao mở, bạn phải nói con số là *của ngày nào*.

- *Một số con chết, có dấu và không dấu như nhau.* Một phần tư số cá chết. Trong 150 con cá, 30 con có dấu, và tỉ lệ vẫn là 0,20. Ước lượng là 200: đúng cho ngày thứ nhất, quá cao cho ngày thứ hai.
- *Có con mới đến.* Năm mươi con cá non đến. Trong 250 con cá, 40 con có dấu, và tỉ lệ là 0,16. Ước lượng là 250: đúng cho ngày thứ hai, quá cao cho ngày thứ nhất.
- *Một số con đi và những con khác đến.* Năm mươi con cá bỏ đi, mười con trong đó có dấu, và năm mươi con khác đến. Trong 200 con cá, 30 con có dấu, và tỉ lệ là 0,15. Ước lượng là 267, quá cao cho cả hai ngày.

@fig:l5-13-leaks đặt các cú đẩy lên một thang.

::: figure fig:l5-13-leaks {fig=l5-13-leaks width=1 alt="Bảy hàng trên cùng một thang số cá, với một đường đứng ở số thật, 200. Trong mỗi hàng, một mũi tên đi từ đó đến ước lượng. Sợ bẫy: 360. Con đi, con đến: 267. Mất dấu: 250. Con mới đến: 250. Chết, đều hai bên: 200, một chấm không có mũi tên. Cá dạn và cá nhát: 160. Quen ăn trong bẫy: 120. Các mũi tên sang phải là nét liền, các mũi tên sang trái là nét đứt."}
Một giả định bị vỡ đẩy ước lượng như thế nào, với một cái ao có 200 con cá vào ngày thứ nhất, 40 con có dấu. Mũi tên sang phải nghĩa là quá cao, và mũi tên sang trái nghĩa là quá thấp. Số liệu tự đặt.
:::

May rủi nhỏ đi khi bạn đánh dấu và bắt nhiều hơn. Cú đẩy thì không.

## Bạn có thể làm gì

| Điều có thể hỏng | Điều giúp được |
| --- | --- |
| Dấu bị mất | Cho mỗi con vật hai dấu, và đếm những con trở lại với một dấu |
| Con vật thích bẫy hoặc tránh bẫy | Làm lần bắt thứ hai theo cách khác, ví dụ bằng mắt |
| Con dạn và con nhát | Bắt ở nhiều chỗ; ước lượng riêng con non và con già |
| Sinh, chết, đi lại | Giữ thời gian giữa hai lần bắt ngắn, nhưng đủ dài để trộn |

Không có thời gian chờ nào đúng cho mọi con vật. Hãy ghi lại thời gian bạn đã chọn, và vì sao.

*Mười phút trên giấy.* Hãy chọn một con vật mà bạn thấy được từ cửa sổ: chim bồ câu ở phố chợ, cò trên ruộng lúa hay ong ở một bụi cây trong vườn. Cứ coi như hai mươi con trong đó có dấu. Viết bốn giả định thành bốn dòng, và sau mỗi dòng: điều gì sẽ phá vỡ nó ở đây, và nó sẽ đẩy về phía nào?

::: check chk:l5-13-bigger-net
Một nhóm biết rằng những con chuột có dấu tránh các cái bẫy. "Vậy ta đặt nhiều bẫy gấp mười lần", một người nói. Như thế có sửa được ước lượng không?
:::

Ở đây chúng ta biết số thật, vì chúng ta tự đặt ra nó. Đã có ai thử phương pháp này ở nơi đếm được sự thật chưa?
