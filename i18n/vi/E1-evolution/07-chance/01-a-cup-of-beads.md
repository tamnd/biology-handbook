---
title: Một cốc hạt
source: content/E1-evolution/07-chance/01-a-cup-of-beads.md
source_hash: 09f6c3db
translator: agent:e1-ch07
reviewed_by: ""
---

Một người phụ nữ mang một thay đổi nhỏ trong DNA của một nhiễm sắc thể. Thay đổi ấy nằm ở một đoạn không có tác động nào đo được, lên sức khoẻ của chị hay lên bất cứ điều gì khác. Chị có hai con. Mỗi đứa con nhận một trong hai bản sao nhiễm sắc thể ấy của mẹ, mỗi bản với xác suất một nửa. Vậy xác suất để không đứa con nào có thay đổi này là $1/2 \times 1/2 = 1/4$. Cứ bốn gia đình như thế thì có một gia đình mà biến thể biến mất sau một thế hệ.

Biến thể ấy không có gì sai. Không ai sống ngắn hơn vì nó, và không ai có ít con hơn. Bây giờ hãy nghĩ đến cả một ngôi làng có nhiều người mang biến thể này. Ở một gia đình nó không đến với đứa con nào, ở một gia đình khác nó đến với cả hai. Những chuyện tình cờ ấy có bù trừ hết cho nhau không? Gần hết, nhưng không trọn vẹn. Phần còn dư lại là chủ đề của chương này.

## Từ người đến hạt

Để thấy những chuyện tình cờ mà không lẫn phần còn lại của cuộc sống, ta rút gọn câu chuyện. Hãy lấy một cái cốc có 10 hạt. Mỗi hạt biểu diễn một bản sao của một gene. Bốn hạt đỏ và sáu hạt trắng ứng với hai [[allele]] của gene. Không màu nào tốt hơn. Thế hệ sau cũng sẽ có 10 bản sao, và mỗi bản là bản sao của một hạt nào đó trong cốc. Hạt nào? Bạn nhắm mắt lại và bốc một hạt. @fig:e1-07-one-generation cho thấy một vòng.

::: mechanism mech:e1-07-one-generation (Ngẫu nhiên làm dịch chuyển một tỉ lệ như thế nào)
1. *Thế hệ cha mẹ.* Cốc chứa 10 bản sao của thế hệ này. Bốn bản màu đỏ, nên tỉ lệ đỏ là 0,4.
2. *Các lần bốc.* Bốc một hạt mà không nhìn, ghi màu của nó, bỏ nó trở lại và lắc cốc. Làm như vậy 10 lần. Có hạt được bốc hai hay ba lần, và có hạt không được bốc lần nào.
3. *Thế hệ con.* Mười dòng ghi là thế hệ sau. Trong hình vẽ, sáu dòng là đỏ, nên tỉ lệ bây giờ là 0,6.
4. *Chiếc cốc mới.* Đổ vào cốc 6 hạt đỏ và 4 hạt trắng rồi bắt đầu lại. Các lần bốc sau xuất phát từ 0,6. Không có gì kéo tỉ lệ trở về 0,4.

::: figure fig:e1-07-one-generation {fig=e1-07-one-generation width=1 alt="Bốn ô từ trái sang phải. Ô a, thế hệ cha mẹ: mười hạt xếp thành cột, bốn hạt tô đặc là đỏ và sáu hạt rỗng là trắng, với dòng chữ 4 trên 10. Ô b, các lần bốc: vẫn cột ấy với những vạch ngắn ở bên phải, và cạnh mỗi hạt là số lần nó được bốc: 2, 0, 3, 1 với các hạt đặc và 1, 0, 2, 0, 1, 0 với các hạt rỗng. Ô c, thế hệ con: mười hạt, sáu hạt đặc và bốn hạt rỗng, với dòng chữ 6 trên 10. Ô d, chiếc cốc mới: một cái cốc có sáu hạt đặc và bốn hạt rỗng, với dòng chữ lại bốc tiếp."}
Một thế hệ của một cốc có mười hạt. Hạt tô đặc là hạt đỏ. Không hạt nào tốt hơn hạt nào. Ở (b), ngẫu nhiên bốc trúng vài hạt nhiều hơn một lần và bỏ sót vài hạt khác, và ở (c) tỉ lệ đã dịch từ 0,4 lên 0,6.
:::
:::

Vì sao ta bỏ mỗi hạt trở lại? Một bản sao của gene có thể có nhiều con cháu. Một con vật có thể để lại mười con, và một bản sao của nó có thể nằm ở năm con trong số đó. Nếu bạn để hạt ở ngoài, mỗi bản sao có nhiều nhất là một con cháu.

Trong một quần thể thật, những chuyện tình cờ có nhiều nguyên nhân. Một nguyên nhân là cuộc xổ số của trứng và tinh trùng, vốn nhận một trong hai bản sao của bố hoặc mẹ. Những nguyên nhân khác là một trận bão, một bữa ăn bị lỡ, hay một con sóng cuốn con non khỏi bãi biển. Chúng không hỏi con vật mang biến thể nào. Tất cả gộp lại có cùng tác động như bàn tay bạn trong cốc.

Một cái tên giúp ta nói gọn điều này.

::: definition def:e1-07-neutral-variant (Biến thể trung tính) {lean="none: a term of biology, not a statement of mathematics"}
**Biến thể trung tính** là một biến thể của một gene mà cá thể mang nó, tính trung bình, để lại nhiều con như cá thể mang các biến thể khác, trong điều kiện mà ta đang xét.
:::

Hai chữ "trung bình" ở đây có ý nghĩa. Một cá thể mang biến thể có thể để lại mười con, một cá thể khác không để lại con nào. Biến thể là trung tính nếu nhóm mang nó và nhóm không mang nó có cùng [[fitness|giá trị thích nghi]]. Chữ "điều kiện" cũng quan trọng. Một biến thể có thể trung tính trong khí hậu ôn hoà và không trung tính trong khí hậu lạnh.

Sự thay đổi của một tỉ lệ do việc lấy mẫu tình cờ, từ thế hệ này sang thế hệ khác, gọi là [[genetic-drift>|phiêu bạt di truyền]]. *Phiêu bạt* là chuyện của một con thuyền không có mái chèo: nó di chuyển, nhưng không đi đến một nơi định trước. Tập E2 có lí thuyết đầy đủ. Ở đây ta cần hai quy tắc của nó, và bạn có thể tìm ra cả hai bằng các hạt.

## Quy tắc thứ nhất: không có hướng

Bạn đã bốc 10 lần từ một cốc có 4 hạt đỏ. Bạn chờ đợi bao nhiêu hạt đỏ? [[expected-number|Số kì vọng]] là 10 nhân 0,4, tức là 4. Có lúc bạn được 6, có lúc được 2. Nếu bạn làm lại một nghìn lần từ cùng một cốc, trung bình sẽ gần 4. Ngẫu nhiên làm tỉ lệ dịch chuyển, nhưng nó không ưu tiên hướng nào.

::: proposition prop:e1-07-mean-share-stays (Tỉ lệ kì vọng giữ nguyên)
Mỗi bản sao trong $N$ bản sao của một gene ở thế hệ sau được bốc ngẫu nhiên từ các bản sao của thế hệ trước, và mỗi bản đã bốc được bỏ trở lại trước lần bốc tiếp theo. Không có chọn lọc, không có đột biến và không có di chuyển từ bên ngoài. Một biến thể trung tính hiện có tỉ lệ $p$. Khi đó tỉ lệ kì vọng của nó ở thế hệ sau cũng là $p$.
:::

::: proof
Xét một lần bốc. Mọi bản sao trong cốc có cùng cơ hội, và một phần $p$ trong đó thuộc biến thể của ta, nên lần bốc này cho biến thể với xác suất $p$. Vậy số bản sao kì vọng của biến thể từ một lần bốc là $p$. Có $N$ lần bốc, và các số kì vọng cộng lại được với nhau, nên số kì vọng ở thế hệ sau là $Np$. Chia cho $N$ bản sao, ta được tỉ lệ kì vọng là $p$.
:::

::: lean prop:e1-07-mean-share-stays
:::

Còn thế hệ thứ hai thì sao? Dù thế hệ thứ nhất đạt tỉ lệ nào, tỉ lệ kì vọng của thế hệ thứ hai cũng bằng chính tỉ lệ ấy. Trung bình của mọi tỉ lệ mà thế hệ thứ nhất có thể đạt là $p$, nên trung bình của thế hệ thứ hai lại là $p$. Bước này dùng được cho mỗi thế hệ về sau, nên tỉ lệ kì vọng vẫn là $p$ sau bất kì số thế hệ nào.

::: example ex:e1-07-expected-share (Ba cốc, một trung bình)
Một cốc có $N = 10$ bản sao và tỉ lệ đỏ là $p = 0.4$. Số hạt đỏ kì vọng ở thế hệ sau là $Np = 10 \times 0.4 = 4$.

Ba học sinh bốc hạt. Họ được 6, 3 và 3 hạt đỏ. Các tỉ lệ là 0,6, 0,3 và 0,3, và không ai có đúng tỉ lệ kì vọng 0,4. Trung bình của ba tỉ lệ là $(0.6 + 0.3 + 0.3)/3 = 0.4$. Các lần bốc thật với chỉ ba học sinh sẽ không khớp đẹp như vậy. Đây là một ví dụ với những lần bốc được đặt ra, chọn sao cho trung bình ra số tròn.
:::

Hãy đọc quy tắc này cẩn thận. Nó nói "kì vọng". Nó không nói rằng tỉ lệ trong cốc *của bạn* đứng yên ở 0,4. Nó nói rằng lên và xuống bù trừ cho nhau khi tính trên nhiều cốc. Trong một cốc, tỉ lệ dịch chuyển ở gần như mọi thế hệ, và một quần thể thật chỉ có một cốc.

## Bước dịch lớn đến đâu?

Một cốc 10 hạt đã cho một bước từ 0,4 lên 0,6. Còn một cốc 1 000 hạt thì sao? Bạn chờ đợi khoảng 400 hạt đỏ, và có thể bốc được 390 hoặc 415. Kết quả 600 sẽ không xảy ra trong cả đời bạn. Số đếm tuân theo [[binomial-distribution|phân bố nhị thức]] mà bạn đã gặp ở Tập G1. Ở đây chỉ cần một điều về nó: độ lớn thường gặp của bước dịch nhỏ đi khi số bản sao tăng lên. Số bản sao nhiều gấp 100 lần thì bước dịch thường gặp nhỏ đi 10 lần.

| Số bản sao trong cốc | Tỉ lệ hiện tại | Phần lớn các lượt cho tỉ lệ từ | đến |
| --- | --- | --- | --- |
| 10 | 0,4 | 0,1 | 0,7 |
| 100 | 0,4 | 0,30 | 0,50 |
| 1 000 | 0,4 | 0,37 | 0,43 |

"Phần lớn" ở đây là khoảng 95 đến 98 trong mỗi 100 lượt. Hàng thứ nhất nói rằng một cốc 10 hạt có thể đi từ bốn hạt đỏ xuống một hạt trong một thế hệ, không vì nguyên nhân nào ngoài bàn tay bạn. Ở hàng cuối, tỉ lệ hầu như đứng yên. Vậy ngẫu nhiên luôn có mặt, và kích thước của quần thể quyết định tiếng nói của nó to đến đâu.

Ở Chương 1, một cái túi làm đối chứng cho cuộc săn bướm giấy. Tỉ lệ bướm nhạt trong túi lên xuống mà không cần thợ săn nào. Bây giờ bạn biết cái túi đã làm gì. Câu hỏi tiếp theo là các quần thể sống có như thế không. Muốn trả lời, ta cần một thí nghiệm mà không ai có thể nói "có lẽ một biến thể đã tốt hơn".

::: check chk:e1-07-put-back
Một học sinh bốc 10 hạt cho thế hệ sau nhưng không bỏ hạt nào trở lại. Cốc có 10 hạt. Tỉ lệ đỏ sau "thế hệ" này là bao nhiêu, và vì sao việc này không cho thấy phiêu bạt?
:::

::: check chk:e1-07-expected-not-actual
Một người bạn nói: "Tỉ lệ kì vọng giữ nguyên, nên không có chọn lọc thì quần thể không thay đổi." Chỗ sai nằm ở đâu? Hãy trả lời trong hai hoặc ba câu.
:::

::: check chk:e1-07-neutral-where
Một biến thể làm đổi màu da của một loài cá sống trong hang không có ánh sáng. Biến thể ấy có thể trung tính ở đó và không trung tính ở một con sông nhiều nắng không? Hãy dùng các từ của @def:e1-07-neutral-variant.
:::
