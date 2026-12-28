---
title: Ngẫu nhiên nghĩa là gì
source: content/E1-evolution/04-where-variation-comes-from/06-what-random-means.md
source_hash: 8e13cdfe
translator: agent:e1-ch04
reviewed_by: ""
---

Một người nghe nói đột biến là ngẫu nhiên có thể nghĩ tới một con xúc xắc cân đối, với sáu mặt xuất hiện thường xuyên như nhau. Hãy nhìn vào các đột biến thật, và hình ảnh ấy hỏng ngay. Heewook Lee và các cộng sự nuôi 59 dòng *Escherichia coli* qua hàng nghìn thế hệ, theo một cách để cho gần như mọi đột biến đều được giữ lại, dù tốt hay xấu cho tế bào. Sau đó họ đọc toàn bộ DNA của mỗi dòng. Họ tìm thấy 233 chỗ mà một cặp base đã bị thay bằng một cặp khác [@lee2012].

Có sáu loại thay thế. Nếu con xúc xắc cân đối, mỗi loại sẽ có khoảng $233/6 = 39$ trường hợp. @fig:e1-04-spectrum cho thấy điều họ tìm được. Thay đổi từ G:C sang A:T có 82 trường hợp, còn hai loại khác mỗi loại có 17. Con xúc xắc bị lệch.

::: figure fig:e1-04-spectrum {fig=e1-04-spectrum width=0.95 alt="Một biểu đồ cột của sáu loại thay đổi cặp base cùng số trường hợp. Từ trái sang phải: G:C sang A:T 82, A:T sang G:C 49, A:T sang C:G 38, G:C sang T:A 30, A:T sang T:A 17, G:C sang C:G 17. Một đường đứt nét ở 39 đánh dấu độ cao mà mọi cột sẽ có nếu các loại thường gặp như nhau. Cột thứ nhất vượt cao hẳn trên đường ấy và hai cột cuối thấp hẳn dưới nó."}
Các loại thay đổi cặp base trong 233 đột biến ở 59 dòng *Escherichia coli* [@lee2012]. Đường đứt nét cho thấy trường hợp sáu loại bằng nhau. Hai cột đầu là các thay thế một purin bằng một purin và một pyrimidin bằng một pyrimidin; cùng nhau chúng chiếm 56 phần trăm số trường hợp, dù chỉ là hai trong sáu loại.
:::

Các lí do nằm ở hoá học và ở việc sửa chữa. Một số base dễ bị hư hại hơn các base khác, và một số cặp sai vừa với enzyme sao chép hơn các cặp khác. Một số lỗi được tìm thấy và sửa thường xuyên hơn. Mỗi điều ấy cho một số đột biến một xác suất lớn hơn.

::: definition def:e1-04-mutation-bias (Thiên lệch đột biến) {lean="none: a definition of life science with no formal content"}
**Thiên lệch đột biến** là một khác biệt lâu dài về tần số của các đột biến khác nhau: giữa các loại thay đổi, giữa các vị trí trong hệ gene, hoặc giữa hai giới của cha mẹ. Nó phụ thuộc vào cách DNA được sao chép, bị hư hại và được sửa chữa, chứ không phụ thuộc vào việc một đột biến làm gì cho sinh vật.
:::

Vậy từ *ngẫu nhiên* nói gì? Trong sinh học nó có một nghĩa hẹp, và nghĩa ấy nói về nhu cầu. Xác suất để một đột biến xảy ra không phụ thuộc vào việc nó có giúp sinh vật mang nó trong điều kiện lúc đó hay không. Một tế bào gặp phage không đột biến về phía đề kháng với phage ấy nhiều hơn về bất kì phía nào khác. Từ này không nói gì về các xác suất bằng nhau, và nó không nói rằng một đột biến không có nguyên nhân.

::: principle prin:e1-04-random (Đột biến là ngẫu nhiên đối với nhu cầu) {scope="cells and viruses, with the special systems named in the text" evidence=ev:e1-04-fluctuation}
Xác suất để một đột biến xảy ra không phụ thuộc vào việc đột biến ấy có ích cho sinh vật mang nó trong điều kiện hiện tại hay không. Đột biến có nguyên nhân, tần số của chúng khác nhau theo vị trí và theo loại, và điều kiện sống có thể nâng hay hạ tần số tổng cộng. Điều mà các điều kiện không làm là nâng tần số của những đột biến có ích lên trên tần số của những đột biến khác.
:::

Hãy giữ từ này đúng nghĩa của nó, và ba điều nghe như lời phản bác hoá ra không phải.

1. **Tần số khác nhau theo vị trí.** Ở trẻ em Iceland, một phần của nhiễm sắc thể số 8 thu nhận một số loại đột biến mới thường xuyên hơn tới 50 lần so với phần còn lại của hệ gene [@jonsson2017]. Đó là một thiên lệch. Không có gì gợi ý rằng một đứa trẻ *cần* các thay đổi ở đó.
2. **Tần số khác nhau giữa cha và mẹ.** Cũng nghiên cứu ấy đã đọc hệ gene của 1548 người con và cha mẹ của họ. Một người con có khoảng 70 đột biến mới. Mỗi năm tuổi thêm của người cha cộng thêm 1,51 đột biến, và mỗi năm tuổi thêm của người mẹ cộng thêm 0,37.
3. **Điều kiện làm thay đổi tổng số.** Tia X nâng tần số của mọi đột biến, như bạn đã thấy ở Tập G1. Việc mất một hệ thống sửa chữa cũng vậy: một chủng *Escherichia coli* không sửa được các cặp sai có tần số thay cặp base cao gấp khoảng 140 lần kiểu dại [@lee2012]. Nhiều vé số được mua hơn, nhưng không ai chọn các con số.

## Thường xuyên đến mức nào

Bản thân các tần số thì nhỏ, và biết độ lớn của chúng là điều có ích. Bảng dưới đây đặt bốn tần số cạnh nhau, mỗi tần số tính cho một lần sao chép hoặc một thế hệ.

| Đối tượng | Mỗi chữ cái | Cả hệ gene | Nguồn |
| --- | --- | --- | --- |
| *Escherichia coli*, mỗi lần phân chia | $2.2 \times 10^{-10}$ | 0,001 | [@lee2012] |
| Vi sinh vật có DNA, mỗi lần sao chép | thay đổi theo cỡ hệ gene | khoảng 1/300 | [@drake1998] |
| Virus RNA làm vỡ tế bào chủ, mỗi lần sao chép | thay đổi theo cỡ hệ gene | khoảng 1 | [@drake1998] |
| Người, mỗi thế hệ | $1.2 \times 10^{-8}$ | khoảng 70 ở một người con | [@kong2012] và [@jonsson2017] |

Tần số trên mỗi chữ cái ở người trông lớn gấp năm mươi lần của vi khuẩn. Nhưng một thế hệ người chứa nhiều vòng sao chép trong các tế bào dẫn đến trứng và tinh trùng, còn con số của vi khuẩn là cho một vòng.

Một tần số nhỏ xíu với một tế bào không nhất thiết nhỏ xíu với một quần thể. Đó là lí do một quần thể có vẻ như tìm ra được cái nó cần.

::: estimate est:e1-04-every-letter (Một quần thể lớn có thử mọi chữ cái không?)
Một lít dịch cấy vi khuẩn đặc chứa khoảng $10^{12}$ tế bào. Để tạo ra chúng cần khoảng $10^{12}$ lần phân chia. Xác suất để một chữ cái nhất định thay đổi trong một lần phân chia là $2.2 \times 10^{-10}$. Vậy số lần chữ cái này đã thay đổi ở đâu đó trong lít ấy vào khoảng
$$ 10^{12} \times 2.2 \times 10^{-10} = 220. $$
Điều này cũng đúng với từng chữ cái trong hàng triệu chữ cái của hệ gene. Trong một lít, mỗi chữ cái đã bị thay đổi, nhiều lần, ở một tế bào nào đó. Nếu một thay đổi ở một chữ cái cho tính đề kháng, thì các tế bào đề kháng đã ở đó. Không cần sự nhìn trước nào khi gần như mọi thứ cách một bước đều đã được thử.
:::

## Câu hỏi đã khép lại chưa?

Nó được mở lại năm 1988. John Cairns và các cộng sự nghiên cứu những tế bào bị đói trên đĩa và không phân chia. Họ lập luận rằng các tế bào như vậy có thể có cách chọn đột biến nào xảy ra [@cairns1988]. Khẳng định ấy được xem xét nghiêm túc và được kiểm tra. Trong một phép thử, làm với cùng loại tế bào bị đói, người ta đếm đột biến của một gene thứ hai, một gene mà đột biến của nó không giúp gì trong các điều kiện đó. Những đột biến vô ích ấy cũng tích tụ dần trong lúc bị đói [@foster1997]. Điều kiện khắc nghiệt đã nâng tần số cho cả thay đổi có ích lẫn vô ích. Đó là một thay đổi của tổng số, chứ không phải một sự nhắm đích.

Cũng có những hệ thống có ghi các thay đổi có ích vào DNA. Nhiều vi khuẩn giữ những đoạn ngắn DNA của phage trong hệ gene của mình, trong dãy gọi là CRISPR, và dùng chúng để nhận ra phage ấy về sau. Các tế bào con thừa hưởng các đoạn đó. Đây là một đáp ứng di truyền được trước sự tiếp xúc, và nó có ích. Nó không phải là đột biến theo nghĩa của chương này: nó là một bộ gene đặc biệt biết cắt và cất giữ, và bộ gene ấy có lịch sử đột biến và chọn lọc của riêng nó. Chủng vi khuẩn năm 1943 đã trở nên đề kháng theo cách kia, bằng những thay đổi có từ trước.

Vậy phát biểu cẩn thận có một đường biên. Với các lỗi sao chép và hư hại của DNA, nguồn gốc của gần như mọi biến thể mới, chưa phép thử nào cho thấy một sự nhắm đích vào nhu cầu. Một vài hệ thống đặc biệt, mỗi hệ thống gồm những bộ phận đã biết, thêm vào các thay đổi di truyền được để đáp ứng sự tiếp xúc.

::: check chk:e1-04-loaded-die
Một bạn cùng lớp nói: "Thay đổi từ G:C sang A:T là thường gặp nhất, nên đột biến không ngẫu nhiên." Điều gì đúng trong câu này, và điều gì sai?
:::

::: check chk:e1-04-stress-rate
Một điều kiện khắc nghiệt nâng tần số đột biến của một chủng lên mười lần, và các tế bào đột biến đề kháng trở nên thường gặp hơn mười lần. Bạn sẽ đếm thêm gì để quyết định xem điều kiện ấy có *nhắm* các đột biến hay không?
:::

::: check chk:e1-04-older-father
Hãy dùng các con số của nghiên cứu Iceland. Bạn trông đợi một người con có thêm khoảng bao nhiêu đột biến mới khi người cha 45 tuổi thay vì 25, với người mẹ cùng tuổi?
:::
