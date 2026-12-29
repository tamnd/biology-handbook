---
title: Một phần mười, rồi lại một phần mười
source: content/B1-microbiology/07-counting-microbes/02-one-tenth-again-and-again.md
source_hash: "e938b438"
translator: agent:b1-ch07
reviewed_by: ""
---

Trên kệ bếp có một chai siro sẫm màu. Một thìa trong một cốc nước vẫn còn đỏ. Một thìa của cốc ấy trong cốc thứ hai thì hồng, và một thìa của cốc thứ hai trong cốc thứ ba thì bạn gần như không thấy nữa. Bạn đã làm siro nhạt đi từng bước đều nhau, và ở mỗi bước bạn biết nó nhạt đi bao nhiêu lần.

Các nhà vi sinh vật học làm điều này với tế bào. Mục đích không phải là một thức uống nhạt hơn, mà là một con số người ta đếm được.

## Pha loãng để làm gì?

Một tế bào quá nhỏ để nhìn thấy. Hãy để nó nằm trên thạch có thức ăn, và nó phân chia, các tế bào con của nó phân chia, và sau một hai ngày ở đó có một đốm tròn, một *khuẩn lạc* gồm nhiều triệu tế bào. Bạn có thể đếm khuẩn lạc bằng một cây bút. Vậy hãy để các tế bào tự nhân lên cho bạn đếm, mỗi tế bào rơi xuống thành một đốm.

Cách này chỉ được khi các đốm nằm rời nhau. Một mililit sữa chua có mười triệu tế bào sống sẽ phủ kín đĩa như một bãi cỏ, và bãi cỏ thì không có con số. Vì vậy trước hết bạn làm mẫu loãng đi một số lần đã biết, cho đến khi một đĩa nhận vài chục tế bào.

::: definition def:b1-07-serial-dilution (Pha loãng liên tiếp) {lean="none: a way of working in the laboratory"}
**Pha loãng liên tiếp** là một dãy các lần pha loãng, trong đó mỗi lần được làm từ lần trước với cùng một hệ số, thường là mười. Sau $n$ bước, mỗi bước một phần trong mười phần, mẫu loãng đi $10^n$ lần.
:::

@fig:b1-07-dilution-strip cho thấy dãy ấy với cái cốc của ta.

::: mechanism mech:b1-07-dilution (Từ cái cốc đến các khuẩn lạc)
1. Một mililit của cốc được cho vào một ống có chín mililit nước sạch. Sau khi trộn, mỗi mililit trong ống chứa một phần mười số tế bào. Đó là ống $10^{-1}$.
2. Một mililit của ống này được cho vào chín mililit tiếp theo, và cứ thế. Mỗi ống loãng gấp mười lần ống trước: $10^{-2}$, $10^{-3}$.
3. Một phần mười mililit của mỗi ống được trải lên một đĩa riêng. Đĩa là lớp thạch có thức ăn.
4. Sau vài ngày nằm yên một chỗ, mỗi tế bào đã rơi xuống và mọc được đã thành một khuẩn lạc. Bạn tìm đĩa mà bạn đếm được, rồi tính ngược lại.

::: figure fig:b1-07-dilution-strip {fig=b1-07-dilution-strip width=1 panels=4 alt="Bốn khung. Khung a: một cái cốc và ống thứ nhất, với một mũi tên ghi 1 mililit vào 9 mililit. Khung b: ba ống đứng thành hàng, ghi một phần mười, một phần trăm và một phần nghìn, mỗi ống nhạt hơn ống trước, với các mũi tên ở giữa. Khung c: từ mỗi ống một mũi tên ghi 0,1 mililit đi xuống một đĩa tròn trống. Khung d: ba đĩa sau vài ngày: 40 khuẩn lạc trên đĩa thứ nhất, 4 trên đĩa thứ hai và không có trên đĩa thứ ba."}
Pha loãng liên tiếp cái cốc đặt ra của ta, từng bước một. (a) Một phần mười thứ nhất. (b) Một phần mười của một phần mười, rồi lại một lần nữa. (c) Một phần mười mililit của mỗi ống lên một đĩa. (d) Sau vài ngày: 40 khuẩn lạc, 4 khuẩn lạc và không có gì. Các khuẩn lạc được vẽ lớn hơn thực tế trên những đĩa cỡ này.
:::
:::

Vì sao mỗi bước dùng một đầu hút mới? Một giọt bám ở đầu hút cũ mang tế bào từ ống đặc sang ống loãng. Trong các ống cuối, vài kẻ đi lậu có thể nhiều hơn số tế bào thuộc về ống ấy.

## Tính ngược về cái cốc

Đường về là một phép chia. Đĩa đã nhận một phần đã biết của một mililit nước trong cốc, và bạn hỏi cả một mililit thì cho bao nhiêu tế bào.

::: example ex:b1-07-colonies-to-cup (Từ 40 khuẩn lạc về cái cốc)
*Đĩa đã nhận gì.* Nó nhận \qty{0.1}{mL} của ống $10^{-1}$. Lượng này chứa số tế bào bằng $0.1 \times 0.1 = 0.01$ mililit của cốc.

*Đường về.* Nếu 0,01 mililit cho 40 khuẩn lạc thì một mililit cho
$$ \frac{40}{0.1 \times 0.1} = 4000. $$

*Kiểm tra bằng đĩa tiếp theo.* Ống $10^{-2}$ cho 4 khuẩn lạc. Vậy là $4/(0.1 \times 0.01) = 4000$, lại đúng như trước. Đừng chờ một sự trùng khớp như thế ngoài đời. Phần tiếp theo cho thấy 4 khuẩn lạc có thể lệch bao xa chỉ vì may rủi.
:::

Vậy câu trả lời thứ ba của ta là 4 000 trong mỗi mililit. Câu thứ nhất là 1 200 000. Trong cốc của ta cũng mở ra cái khoảng cách như ở ao của Razumov, với hệ số $1\,200\,000/4000 = 300$.

::: definition def:b1-07-viable-count (Số đếm tế bào sống) {lean="none: a term of the laboratory"}
**Số đếm tế bào sống** là số tế bào của một mẫu có thể nhân lên trong các điều kiện của phép thử. Cách thường dùng là *đếm trên đĩa*: trải một thể tích đã biết, để cho mọc, rồi đếm khuẩn lạc.
:::

Những chữ "trong các điều kiện của phép thử" là phần nặng nhất. Một đĩa có một loại thức ăn, một nhiệt độ, một lượng không khí và một thời gian chờ. Cái cốc chứa hàng nghìn loại tế bào, mỗi loại có nhu cầu riêng. Phần 5 trở lại chuyện này.

## Một khuẩn lạc, một tế bào?

Một khuẩn lạc cho bạn biết rằng có một thứ gì đó đã bắt đầu nó. Nó không cho biết thứ ấy có bao nhiêu tế bào. Hãy nhìn @fig:b1-07-colony-origins. Một cái que cho một khuẩn lạc. Một chuỗi bốn que cùng rơi xuống cũng cho một khuẩn lạc, và một cụm mười hai que trên một hạt bùn cũng vậy. Một tế bào chết không cho khuẩn lạc nào.

::: figure fig:b1-07-colony-origins {fig=b1-07-colony-origins width=1 alt="Năm cột, mỗi cột có một hình ở trên và một hình ở dưới. Hàng trên, những gì rơi xuống: một que; một chuỗi bốn que; một cụm nhiều que trên một hạt; một que chết bị rách; một que nguyên vẹn không phân chia ở đây. Hàng dưới, những gì bạn thấy sau vài ngày: một khuẩn lạc, một khuẩn lạc, một khuẩn lạc, không có gì, không có gì. Chữ dưới các hình đếm 1, 4, 12, 1 và 1 tế bào ở hàng trên, và 1, 1, 1, 0 và 0 khuẩn lạc ở hàng dưới."}
Những gì rơi xuống đĩa, và những gì bạn thấy về sau. Mười chín tế bào đã rơi xuống và ba khuẩn lạc đã mọc. Các tế bào được vẽ quá lớn so với khuẩn lạc.
:::

Vì vậy một báo cáo trung thực không nói "tế bào". Nó nói đơn vị hình thành khuẩn lạc, viết tắt là CFU.

::: definition def:b1-07-colony-forming-unit (Đơn vị hình thành khuẩn lạc) {lean="none: a term of the laboratory"}
**Đơn vị hình thành khuẩn lạc** (CFU) là bất cứ thứ gì đã bắt đầu một khuẩn lạc: một tế bào, một cặp, một chuỗi hay một cụm. Số đếm trên đĩa được cho bằng CFU trong mỗi mililit hoặc mỗi gam.
:::

*Streptococcus thermophilus*, một trong hai vi khuẩn của sữa chua, mọc thành chuỗi. Lắc mạnh một mẫu thì vài chuỗi đứt ra. Số tế bào vẫn như cũ, còn CFU đã tăng lên. Ai so sánh hai loại sữa chua thì phải lắc cả hai theo cùng một cách.

::: example ex:b1-07-chains-of-four (Số đếm nào sai?)
Hai sinh viên đếm cùng một mẻ cấy của một vi khuẩn mọc thành chuỗi, với số đặt ra. An thấy 8 000 000 tế bào trong một mililit dưới kính hiển vi. Ben thấy 2 000 000 CFU. An nói rằng cứ bốn tế bào thì ba tế bào đã chết. Có đúng không?

*Điều gì khớp.* Tế bào chết giải thích được tỉ số 4. Những chuỗi trung bình bốn tế bào sống, không có tế bào chết nào, cũng giải thích được.

*Điều gì phân biệt hai cách ấy.* Hãy nhìn lại các tế bào trên lưới và đếm số chuỗi. Nếu có khoảng 2 000 000 chuỗi trong một mililit thì không cần đến tế bào chết. Hoặc nhuộm bằng hai thuốc nhuộm, và xem có phải ba trong bốn tế bào có màu đỏ không.

*Phán quyết.* Không số đếm nào sai. Chúng đếm những thứ khác nhau.
:::

::: check chk:b1-07-back-to-the-milk
Một đĩa nhận \qty{0.1}{mL} của ống $10^{-5}$ và có 62 khuẩn lạc. Có bao nhiêu CFU trong một mililit của mẫu?
:::

::: check chk:b1-07-forgot-to-shake
Có người quên trộn ống thứ nhất và lấy mililit tiếp theo ở phía trên, nơi có ít tế bào. Kết quả thay đổi thế nào, và đĩa cuối cùng có cho thấy lỗi ấy không?
:::

Bốn đĩa từ cùng một ống, trải cẩn thận như nhau, sẽ không cho cùng một con số. Đó là làm ẩu, hay là một chuyện khác?
