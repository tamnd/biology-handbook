---
title: Năm loài chim chích trong một cây vân sam
source: content/L1-ecology/08-competition/05-five-warblers-in-one-spruce.md
source_hash: "fa89c36e"
translator: agent:l1-ch08
reviewed_by: ""
---

Đang là tháng sáu trong một khu rừng vân sam trắng cao gần Bass Harbor, trên bờ biển Maine. Robert MacArthur đứng dưới một cái cây với ống nhòm và đếm thành tiếng: một nghìn lẻ một, một nghìn lẻ hai. Một con chim nhỏ màu vàng đang kiếm ăn ở tận trên tán. Việc đếm kéo dài chừng nào con chim còn trong tầm mắt [@macarthur1958].

Năm loài chim chích sinh sản trong những khu rừng như thế. Chúng gần như cùng cỡ và cùng dáng, và tất cả đều ăn côn trùng trên cùng những cái cây. Chúng trông như một ngoại lệ của nguyên lí loại trừ.

MacArthur chia mỗi cây trong ý nghĩ thành các lớp dày mười foot, khoảng 3 m, từ ngọn xuống mặt đất. Phần còn lại là chuyện của những giây đồng hồ, hàng nghìn giây. @fig:l1-08-five-warblers cho thấy chúng rơi vào đâu.

::: figure fig:l1-08-five-warblers {fig=l1-08-five-warblers width=1 alt="Năm hình vẽ cùng một cây vân sam đặt cạnh nhau, mỗi hình cho một loài chim chích, mỗi cây cắt thành sáu lớp từ ngọn xuống mặt đất. Lớp càng sẫm thì chim ở đó càng nhiều thời gian. Cape May: 63,1, 28,9, 4,5, 0, 0 và 3,5 phần trăm từ ngọn xuống đất. Blackburn: 48,5, 26,1, 24,8, 0,6, 0 và 0. Họng đen xanh: 17,8, 26,8, 37,4, 15,4, 2,6 và 0. Ngực hạt dẻ: 6,8, 20,4, 43,6, 26,6, 2,6 và 0. Mông vàng: 11, 14, 22,7, 8,1, 16,5 và 27,7."}
Nơi năm loài chim chích dành thời gian trên cây, tính bằng phần trăm số giây quan sát, cho sáu lớp dày khoảng 3 m [@macarthur1958]. Đằng sau mỗi cây là 1 631 đến 4 777 giây. Từ trái sang phải: *Setophaga tigrina* (chích Cape May), *S. fusca* (chích Blackburn), *S. virens* (chích xanh họng đen), *S. castanea* (chích ngực hạt dẻ) và *S. coronata* (chích mông vàng). Cái cây là hình vẽ; các con số là dữ liệu.
:::

Chích Cape May dành 92 phần trăm thời gian ở hai lớp trên cùng. Chích ngực hạt dẻ kiếm ăn nhiều nhất ở giữa cây, còn chích mông vàng đi khắp nơi, xuống tận mặt đất. Chúng còn khác nhau ở những điểm khác. Có loài di chuyển dọc theo cành, có loài chuyền từ cành này sang cành khác, và không phải tất cả đều làm tổ trong cùng những tuần. Không có hai loài nào làm y như nhau, dù loài nào cũng có phần chung với mọi loài khác.

::: definition def:l1-08-partitioning (Sự phân chia nguồn sống) {lean="none: a definition of life science with no formal content"}
**Sự phân chia nguồn sống** là khác biệt giữa các loài sống cùng nhau ở phần nguồn sống mà chúng dùng, hoặc ở nơi, lúc hay cách chúng dùng nó.
:::

Vì sao điều này giúp chúng ở lại cùng nhau? Khi một loài chim của tán cao trở nên phổ biến, nhiều con cùng loài lùng sục cùng những cành ngọn, và mỗi con được ít hơn. Một loài chim của tầng giữa lấy rất ít ở ngọn. Vậy mỗi loài kìm hãm chính mình nhiều hơn kìm hãm các loài khác. Đó là điều kiện ở @sec:when-one-takes-all, và MacArthur đã viết nó ra trong chính bài báo này.

::: lab lab:l1-08-overlap (Hai loài chim chích dùng chung bao nhiêu?) {kind=data data=macarthur-warblers minutes=45}
Bạn cần giấy, bút chì và một máy tính bỏ túi. Các con số nằm trong `data/L1/macarthur-warblers/extract/zones.csv` và ở đây, tính bằng phần trăm thời gian.

| Lớp | Cape May | Blackburn | Xanh họng đen | Ngực hạt dẻ | Mông vàng |
| --- | --- | --- | --- | --- | --- |
| 1 (ngọn) | 63,1 | 48,5 | 17,8 | 6,8 | 11,0 |
| 2 | 28,9 | 26,1 | 26,8 | 20,4 | 14,0 |
| 3 | 4,5 | 24,8 | 37,4 | 43,6 | 22,7 |
| 4 | 0 | 0,6 | 15,4 | 26,6 | 8,1 |
| 5 | 0 | 0 | 2,6 | 2,6 | 16,5 |
| 6 (mặt đất) | 3,5 | 0 | 0 | 0 | 27,7 |

1. Lấy chích Cape May và chích ngực hạt dẻ. Ở mỗi lớp, hãy ghi số nhỏ hơn trong hai số, rồi cộng sáu số lại. Tổng này là phần chung: 100 nếu hai loài dùng các lớp như nhau, 0 nếu chúng không bao giờ chung một lớp.
2. Trước khi tính tiếp, hãy đoán cặp nào có phần chung lớn nhất. Sau đó tính phần chung của Cape May với Blackburn, và của xanh họng đen với ngực hạt dẻ.
3. Phần chung lớn nhất là 83 phần trăm. Hãy viết hai khác biệt giữa hai loài chim đó mà cách đếm theo lớp không thấy được. Bài báo của MacArthur nêu một số; hãy nghĩ thêm.
4. Hãy chia cây chỉ thành hai nửa, lớp 1 đến 3 và lớp 4 đến 6, rồi tính lại phần chung của chích Cape May và chích ngực hạt dẻ. So sánh với bước 1.
:::

::: check chk:l1-08-overlap-found
Bạn tìm thấy gì trong bốn bước của @lab:l1-08-overlap? Vì sao khi báo cáo một phần chung, bạn phải nói mình đã chia cây thế nào?
:::

## Một kiểu phân bố chưa phải là nguyên nhân

Rất dễ dừng lại ở đây: các loài chim chia nhau cái cây vì chúng cạnh tranh. Nhưng không con chim nào bị bỏ đi cả. Phép đếm cho thấy năm loài khác nhau. Nó không cho thấy chúng sẽ làm hại nhau nếu giống nhau, cũng không cho thấy cạnh tranh đã làm chúng khác nhau.

Có ít nhất ba con đường dẫn đến bức tranh này. Các loài chim có thể đang cạnh tranh hôm nay và bị đẩy vào những lớp khác nhau, như *Chthamalus* bị đẩy lên cao trên bờ. Tổ tiên của chúng có thể đã cạnh tranh từ lâu, và những con khác biệt để lại nhiều con hơn; chim sẻ trong Tập E1 có câu chuyện như thế. Hoặc các loài có thể đã trở nên khác nhau trong những khu rừng khác nhau, vì những lí do riêng, rồi sau này mới gặp nhau.

## Hai hòn đảo có thằn lằn

Muốn đi từ kiểu phân bố đến nguyên nhân, bạn phải thêm vào hoặc bỏ đi một trong các loài. Stephen Pacala và Jonathan Roughgarden làm việc đó với những con thằn lằn nhỏ, thuộc chi *Anolis*, trên hai hòn đảo của vùng biển Caribe [@pacala1982; @pacala1985]. Mỗi đảo có một loài lớn hơn và một loài nhỏ hơn.

- Trên đảo St. Maarten, loài lớn *Anolis gingivinus* và một loài nhỏ, một dạng của *Anolis wattsii*, ăn gần như cùng con mồi và đậu ở gần như cùng những chỗ.
- Trên đảo St. Eustatius, loài lớn *Anolis bimaculatus* và láng giềng nhỏ của nó, một dạng khác của *A. wattsii*, khác nhau nhiều hơn ở cả hai điểm.

Trên mỗi đảo, họ rào bốn ô rộng 12 m nhân 12 m. Hai ô chứa loài lớn cùng loài nhỏ, và hai ô chứa loài lớn mà không có loài nhỏ.

::: evidence ev:l1-08-anoles (Các loài dùng chung nhiều hơn có làm hại nhau nhiều hơn không?)
*Câu hỏi.* Nếu sự phân chia nguồn sống làm cạnh tranh yếu đi, thì cặp dùng chung nhiều hơn phải cho thấy phần mất lớn hơn. Có đúng thế không?

*Phương pháp.* Các ô có rào trên hai đảo, với loài thằn lằn lớn được nuôi có hoặc không có loài nhỏ, vào năm 1980 và 1981 [@pacala1985].

*Đối chứng.* Trên mỗi đảo, hai ô chỉ chứa loài thằn lằn lớn.

*Kết quả.* Trên đảo St. Maarten, nơi hai loài dùng chung nhiều hơn, thằn lằn lớn lớn chậm hơn khi ở cạnh loài nhỏ. Dạ dày nó có ít con mồi hơn, trứng đang phát triển nhỏ hơn, và nó đậu cao hơn trong bụi cây. Trên đảo St. Eustatius, không tìm thấy tác động nào đều đặn.

*Loại trừ.* Ý kiến cho rằng riêng sự có mặt của một loài thằn lằn thứ hai đã gây hại. Nó gây hại trên một đảo và không gây hại trên đảo kia.

*Còn bỏ ngỏ.* Mỗi loại hai ô là ít, nên một tác động nhỏ trên đảo St. Eustatius có thể đã bị bỏ sót. Và đây là hai cặp loài trên hai đảo: ngoài việc dùng chung, giữa hai đảo còn có những khác biệt khác.
:::

Vậy mối liên hệ này đứng vững trong phép thử này. Nó vẫn không nói khác biệt giữa hai loài đã xuất hiện thế nào.

::: check chk:l1-08-three-stories
Phát hiện nào dưới đây ủng hộ câu chuyện "chúng đang bị đẩy ra xa nhau hôm nay" hơn hai câu chuyện kia về chim chích?

- (a) Chích Cape May kiếm ăn ở trên cao trong mỗi khu rừng, dù có hay không có các loài khác.
- (b) Ở nơi vắng chích Blackburn, chích Cape May kiếm ăn thấp hơn.
- (c) Năm loài có mỏ dài hơi khác nhau.
:::

::: check chk:l1-08-own-kind
Hai loài chim chích dùng cùng một lớp, vào cùng một lúc, và ăn cùng những con sâu. Mỗi loài có kìm hãm chính loài mình nhiều hơn loài kia không? Bạn chờ đợi điều gì nếu thức ăn khan hiếm trong nhiều năm?
:::
