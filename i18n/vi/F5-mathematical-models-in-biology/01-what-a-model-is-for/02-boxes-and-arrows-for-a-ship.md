---
title: Ô và mũi tên cho một con tàu
source: content/F5-mathematical-models-in-biology/01-what-a-model-is-for/02-boxes-and-arrows-for-a-ship.md
source_hash: "8ee5a167"
translator: agent:f5-ch01
reviewed_by: ""
---

Hãy trở lại tàu. Người đầu bếp đang cảm, thuyền trưởng thì không, và một thợ đốt lò ho hôm thứ Hai đã khoẻ lại vào thứ Năm. Bạn muốn biết một trận dịch như thế diễn ra thế nào. Con tàu đầy những sự kiện: ai ở chung phòng, ai 20 tuổi và ai 70 tuổi, bữa tối có món gì. Những điều nào được đi vào mô hình?

Hãy bắt đầu bằng câu hỏi: *mỗi ngày có bao nhiêu người bệnh?* Rồi kể câu chuyện trong một hai câu, ngắn hết mức có thể. "Người chưa mắc cảm có thể lây từ người đang cảm. Sau vài ngày họ khỏi, và từ đó họ không mắc lần thứ hai." Hai câu ấy chứa cả mô hình. Phần còn lại là vẽ, theo năm bước của @fig:f5-01-story-strip.

## Năm bước

::: mechanism mech:f5-01-story-to-boxes (Từ một câu chuyện đến ô và mũi tên)
1. Gạch chân những danh từ mà bạn muốn đếm. Trong câu chuyện có ba nhóm: người chưa mắc cảm, người đang cảm, và người đã mắc rồi.
2. Vẽ một ô góc tròn cho mỗi số đếm, và cho nó một chữ cái. Các chữ quen dùng là $S$ (*susceptible*) cho những người còn có thể lây, $I$ (*infected*) cho những người đang mắc, và $R$ (*recovered*) cho những người đã khỏi.
3. Gạch chân những động từ. Mỗi động từ đưa ai đó từ nhóm này sang nhóm khác trở thành một mũi tên liền: *lây* dẫn từ $S$ sang $I$, và *khỏi* dẫn từ $I$ sang $R$.
4. Với mỗi mũi tên, hãy hỏi: ai làm nó nhanh hơn hay chậm hơn? Càng nhiều người bệnh thì mỗi ngày càng nhiều người bị lây. Vậy một mũi tên đứt nét có dấu cộng đi từ ô $I$ đến mũi tên *lây*.
5. Kiểm tra hình vẽ. Mỗi người có ở trong đúng một ô không? Mỗi mũi tên có bắt đầu và kết thúc đúng chỗ không? Có thiếu mũi tên nào mà câu chuyện có, hay thừa mũi tên nào mà câu chuyện không có?

::: figure fig:f5-01-story-strip {fig=f5-01-story-strip width=1 alt="Năm khung. a, câu chuyện: một gương mặt khoẻ, một gương mặt mũi đỏ, và một gương mặt có dấu đánh. b, các ô S, I và R xếp hàng. c, các bước chuyển: mũi tên liền tên là lây từ S sang I và mũi tên tên là khỏi từ I sang R. d, ai tác động: một mũi tên đứt nét có dấu cộng từ ô I đến mũi tên lây. e, kiểm tra: năm người trong S, hai trong I và ba trong R, tổng cộng mười."}
Từ một câu chuyện đến một sơ đồ trong năm bước. Mỗi ô là một số đếm người. Mũi tên liền đưa người từ ô này sang ô khác. Mũi tên đứt nét không đưa ai đi đâu; nó nói rằng một con số tác động lên một dòng.
:::
:::

Hãy nhìn lại hai loại mũi tên. Dọc theo mũi tên liền có người đi: $S$ bớt một và $I$ thêm một. Dọc theo mũi tên đứt nét không ai đi. Dấu cộng nghĩa là *ở đây nhiều hơn thì ở kia nhiều hơn*. Dấu trừ sẽ có nghĩa là *ở đây nhiều hơn thì ở kia ít hơn*.

Mỗi ô chỉ thay đổi qua các mũi tên liền của nó. Vậy từ mỗi ô bạn đọc ra được một câu: $S$ giảm bằng lượng chảy theo *lây*. $I$ tăng nhờ *lây* và giảm vì *khỏi*. $R$ tăng nhờ *khỏi*. Đó là ba phương trình của hình mở đầu. Điều còn thiếu là mỗi ngày chảy bao nhiêu.

## Các ô chứa gì

Giả sử đồng hồ của tàu dừng vào trưa ngày 4, và một sĩ quan mới nhận sổ ghi của bạn. Bạn phải bàn giao những con số nào để người ấy tính tiếp được? Số người trong mỗi ô, và chỉ thế thôi. Quá khứ chỉ còn có mặt qua các con số trong ô.

::: definition def:f5-01-state-variable (Biến trạng thái) {lean="none: this is a definition in words of a part of a model; there is no statement to prove"}
**Biến trạng thái** của một mô hình là một đại lượng thay đổi trong mô hình khi thời gian trôi. Tất cả các biến trạng thái cộng lại là những gì bạn phải biết ở một thời điểm để tính thời điểm kế tiếp.
:::

Con tàu có ba biến như thế: $S$, $I$ và $R$. Với một cái ao, biến trạng thái có thể là diện tích dưới lớp bèo tấm, với dây thần kinh là điện thế, với một chất thuốc trong cơ thể là lượng thuốc trong máu. Mỗi ô trong hình vẽ là một biến trạng thái.

Điều này cho một phép thử với hình vẽ: hãy giấu quá khứ đi và hỏi xem bạn có tính tiếp được không. Giả sử không ai khỏi trước ngày thứ ba. Khi ấy ô $I$ chứa quá ít thông tin, và bạn phải tách nó ra: bệnh được một ngày, bệnh được hai ngày, và cứ thế.

::: example ex:f5-01-one-box-is-spare (Bạn có cần cả ba ô không?)
Không ai lên hay rời tàu, nên ngày nào ba con số cũng cộng lại bằng 100. Khi $S = 72.5$ và $I = 14.5$ thì $R = 100 - 72.5 - 14.5 = 13.0$. Hai ô là đủ để tính ô thứ ba. Bạn vẫn vẽ cả ba, vì hình vẽ là để cho mắt bạn.
:::

::: check chk:f5-01-arrow-or-influence
Một cái ao có súng và những con ốc ăn lá súng. Điều nào sau đây là mũi tên liền, điều nào là mũi tên đứt nét có dấu? (a) Một lá súng chết. (b) Nhiều ốc hơn thì mất nhiều lá hơn. (c) Một con ốc nở ra. (d) Nhiều lá hơn thì nhiều ốc sống sót hơn.
:::

Bạn đã có một hình vẽ nói ai có thể đi đâu. Đến lúc cho đồng hồ chạy.
