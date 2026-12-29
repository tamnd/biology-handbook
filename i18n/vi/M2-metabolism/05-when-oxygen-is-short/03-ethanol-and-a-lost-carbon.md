---
title: Ethanol và một carbon mất đi
source: content/M2-metabolism/05-when-oxygen-is-short/03-ethanol-and-a-lost-carbon.md
source_hash: "af08b990"
translator: agent:m2-ch05
reviewed_by: ""
---

Hãy ngửi một khối bột để quá lâu. Mùi ngọt và hăng ấy là rượu, tên đầy đủ là ethanol. Chính loài nấm men làm nở bánh mì cũng tạo ra rượu trong bia và rượu vang. Khí và ethanol được tạo ra cùng nhau, một đổi một, và mục này cho thấy vì sao thứ này không thể có mà thiếu thứ kia.

## Hai con đường từ một nơi

Nấm men gặp đúng vấn đề của cơ đùi: NADH cần được dỡ electron. Nó cũng có đúng phân tử pyruvate ấy, nhưng con đường của nó dài hơn một bước. @fig:m2-05-two-roads đặt hai con đường cạnh nhau.

::: figure fig:m2-05-two-roads {fig=m2-05-two-roads width=1 alt="Trên cùng là một hàng sáu nguyên tử carbon đánh số từ 1 đến 6, tức glucose; hai hình tròn 3 và 4 có màu đỏ gỉ sắt. Một mũi tên đi xuống pyruvate với các carbon 1, 2 và 3. Bên trái là con đường lactate: NADH thành NAD cộng, và lactate giữ các carbon 1, 2 và 3. Bên phải là con đường ethanol với hai bước: carbon 3 rời đi thành carbon dioxide và acetaldehyde giữ các carbon 1 và 2; rồi NADH thành NAD cộng và ethanol được tạo ra. Những hydrogen đến từ NADH nằm trên nền xanh nhạt. Bên dưới là các tổng: hai lactate và hai proton, hoặc hai ethanol và hai carbon dioxide."}
Hai con đường đi từ pyruvate. Các số là số của carbon trong glucose. Hình chỉ vẽ một trong hai nửa, với các carbon 1, 2 và 3; nửa kia đưa 6, 5 và 4 vào đúng những vị trí ấy. Ba hydrogen trên carbon 1 không được vẽ. Hydrogen trên nền xanh nhạt đến từ NADH dưới dạng hydride. Mũi tên hai chiều chỉ một bước mà enzyme chạy được cả hai chiều; việc mất carbon dioxide chỉ chạy một chiều [@nelson2021].
:::

Trên con đường bên trái, một enzyme làm tất cả. Trên con đường bên phải có hai enzyme. Enzyme thứ nhất, pyruvate decarboxylase, gỡ nhóm carboxyl ra, đúng như tên của nó.

$$\mathrm{CH_3COCOO^- + H^+ \rightarrow CH_3CHO + CO_2}$$

Carbon dioxide để lại một cặp electron, và thiamine diphosphate giữ cặp ấy trong chốc lát, như Chương 13 của Tập M1 đã vẽ. Thứ còn lại là acetaldehyde, một aldehyde nhỏ với hai carbon.

Enzyme thứ hai, alcohol dehydrogenase, đặt hydride của NADH lên carbon có liên kết đôi với oxygen.

$$\mathrm{CH_3CHO + NADH + H^+ \rightleftharpoons CH_3CH_2OH + NAD^+}$$

Vậy trên cả hai con đường, các electron đều đáp xuống cùng một carbon, số 2 trong hình. Hai con đường khác nhau ở carbon 3: bên trái nó ở lại, bên phải nó đã bay đi thành khí.

::: definition def:m2-05-alcoholic-fermentation (Lên men rượu) {lean="none: a term of biochemistry, not a statement of mathematics"}
**Lên men rượu** là một kiểu lên men mà trong đó pyruvate trước hết mất carbon dioxide, rồi acetaldehyde còn lại nhận electron của NADH và trở thành ethanol. Một glucose cho hai ethanol và hai carbon dioxide.
:::

Tổng của mọi bước:

$$\mathrm{C_6H_{12}O_6 \rightarrow 2\,CH_3CH_2OH + 2\,CO_2}$$

Mỗi bên có sáu carbon, mười hai hydrogen và sáu oxygen, và không có điện tích. Lần này không thừa proton nào, vì mỗi lần mất carbon dioxide đã nhận vào một proton.

## Carbon nào là khí?

Hãy đi theo các carbon với những con số của Chương 4. @fig:m2-05-gas-steps cho thấy chúng qua bốn bước.

::: mechanism mech:m2-05-gas-of-the-dough (Từ một glucose tới một bọt khí)
1. *Một glucose.* Sáu carbon thành một chuỗi. Carbon 3 và carbon 4 đứng ở giữa.
2. *Hai nửa.* Aldolase cắt giữa 3 và 4, và phần còn lại của đường phân biến cả hai nửa thành pyruvate. Một nửa có các carbon 1, 2 và 3, nửa kia có 6, 5 và 4. Ở cả hai, carbon vốn ở giữa giờ là đầu acid.
3. *Khí rời đi.* Pyruvate decarboxylase gỡ đầu acid khỏi mỗi nửa. Carbon 3 và carbon 4 đi mất dưới dạng carbon dioxide. Hai cặp 1 với 2 và 6 với 5 ở lại thành acetaldehyde.
4. *Bọt khí lớn lên.* Khí đi qua vách vào bọt gần nhất. Acetaldehyde nhận electron của NADH và ở lại trong vách thành ethanol.

::: figure fig:m2-05-gas-steps {fig=m2-05-gas-steps width=1 alt="Bốn ô. (a) Sáu nguyên tử carbon thành một hàng, từ 1 đến 6; 3 và 4 có màu đỏ gỉ sắt. (b) Hai nửa: các carbon 1, 2, 3 và các carbon 6, 5, 4; những nguyên tử đỏ đứng ở đầu. (c) Các nguyên tử đỏ rời hai nửa, mỗi nguyên tử theo một mũi tên; bốn carbon ở lại, thành hai cặp. (d) Hai nguyên tử đỏ nằm trong một bọt khí tròn của bột nhào; hai cặp 1, 2 và 6, 5 ở lại trong vách thành ethanol."}
Từ một glucose tới khí của bột nhào. Chỉ có các nguyên tử carbon được vẽ, với số của chúng trong glucose. Khí là carbon 3 và carbon 4. Không theo tỉ lệ.
:::
:::

Hình này đưa ra một dự đoán rõ ràng. Hãy đánh dấu carbon 1 của glucose, và trong khí sẽ không có chút dấu nào.

::: evidence ev:m2-05-marked-carbon (Carbon 1 của glucose đi đâu?)
*Câu hỏi.* Carbon 1 của glucose cuối cùng nằm trong ethanol hay trong khí?

*Phương pháp.* Daniel Koshland và Frank Westheimer cho nấm men một loại glucose có carbon 1 phóng xạ, tức carbon 14 thay cho carbon 12. Họ để nó lên men, thu ethanol và khí, rồi đo bức xạ trong từng phần [@koshland1950].

*Đối chứng.* Những vị trí khác. Dấu có thể xuất hiện trong khí, trong nhóm methyl của ethanol hoặc trong carbon còn lại của nó, và từng nơi đều được đo.

*Kết quả.* Khoảng 95 phần trăm dấu nằm trong nhóm methyl của ethanol. Khoảng 3 phần trăm nằm trong carbon dioxide.

*Loại trừ.* Khả năng hai carbon bất kì trở thành khí một cách ngẫu nhiên. Khi ấy một phần ba dấu phải nằm trong khí.

*Còn bỏ ngỏ.* 3 phần trăm kia. Một ít đường có thể đi lối khác: Chương 10, Con đường khác của glucose, có một con đường mà trong đó carbon 1 đúng là rời đi thành carbon dioxide.
:::

Vậy các lỗ trong bánh mì của bạn chứa đầy hai carbon ở giữa của đường.

## Pasteur cân đường và nấm men

Sống không có oxygen khiến nấm men tốn kém bao nhiêu? Vào những năm quanh 1860, Louis Pasteur hỏi có bao nhiêu nấm men mới mọc lên từ một khối lượng đường cho trước.

::: evidence ev:m2-05-pasteur-flasks (Không có không khí, nấm men có dùng nhiều đường hơn không?)
*Câu hỏi.* Bao nhiêu gam đường bị dùng hết trong khi một gam nấm men khô mọc lên, khi có không khí và khi không có?

*Phương pháp.* Pasteur nuôi nấm men ở \qty{25}{°C} trong một cái bình ba lít đựng nước đường, một lần với ít không khí và một lần không có chút nào. Trong những lần khác, chất lỏng nằm thành một lớp mỏng, hoặc trong một cái chậu phẳng chỉ sâu vài milimét, để không khí tới được mọi chỗ. Pasteur đo lượng đường còn lại, rồi sấy khô và cân nấm men.

*Đối chứng.* Hai cái bình có cùng loại chất lỏng và cùng nhiệt độ, chỉ khác nhau ở không khí. Cái chậu là một lần chạy khác, trong một năm khác, với một loại nấm men bia, nên phép so sánh ấy yếu hơn.

*Kết quả.* Với ít không khí, 150 gam đường cho 1,970 gam nấm men. Không có không khí, 145,4 gam cho 1,638 gam. Sau ba tháng không có không khí, 45 gam cho 0,255 gam. Trong lớp mỏng, 10 gam cho 0,44, và trong chậu phẳng, 1,04 gam cho 0,127 [@pasteur1879].

*Loại trừ.* Khả năng mỗi gam nấm men dùng một lượng đường cố định.

*Còn bỏ ngỏ.* Vì sao. Pasteur gọi lên men là hệ quả của sự sống không có không khí, và chưa biết gì về ATP.
:::

@fig:m2-05-pasteur cho biết số gam đường cho một gam nấm men.

::: figure fig:m2-05-pasteur {fig=m2-05-pasteur width=1 alt="Một biểu đồ cột với năm cột, mỗi cột có hình vẽ nhỏ của bình đựng: số gam đường dùng cho một gam nấm men khô. Chậu phẳng nhiều khí, 8. Lớp mỏng có khí, 23. Bình có ít khí, 76. Bình không có khí, 89. Bình không có khí trong ba tháng, 176."}
Lượng đường dùng cho mỗi gam nấm men khô mọc lên, trong năm lần chạy của Pasteur. Các tỉ số được tính từ những khối lượng trong bản tiếng Anh của cuốn sách [@pasteur1879]. Các lần chạy được làm trong những năm khác nhau.
:::

::: example ex:m2-05-atp-ratio (ATP có giải thích được các cột không?)
*Tế bào của bạn.* Trong phần lớn giáo trình, một glucose cho 30 đến 32 ATP khi có oxygen, và 2 khi không có. Chương 7, Chuỗi hô hấp, có phép đếm ấy. Vậy để có cùng lượng ATP, một tế bào thiếu oxygen cần gấp $30/2 = 15$ đến $32/2 = 16$ lần lượng đường.

*Nấm men.* Chuỗi của nấm men bánh mì chuyển ít proton hơn. Nó thu được khoảng 16 ATP từ một glucose, gấp tám lần so với lên men [@vos2016].

*Các cột.* Từ bình không có khí tới chậu phẳng, tỉ số là $89/8.2 \approx 11$, và với bình ba tháng là $176/8.2 \approx 21$.

*Kết luận.* Tỉ số đo được có độ lớn đúng. Nó không nhất thiết phải trùng từng chữ số, vì ATP chỉ là một trong những thứ thay đổi.
:::

Còn điều gì khác thay đổi? Những nghiên cứu về sau tìm ra ba điều.

*Đường cũng là vật liệu xây dựng.* Khi có đủ không khí và mỗi lúc chỉ có ít đường, nấm men tạo ra 0,5 gam tế bào từ một gam glucose [@vos2016]. Không có oxygen, nó tạo ra nhiều nhất là 0,10 [@verduyn1990]. Đó là hệ số năm chứ không phải tám.

*Oxygen cũng là một nguyên liệu.* Nấm men cần nó để tạo ergosterol, chất đứng trong màng của nó ở nơi cholesterol đứng trong màng của bạn, và để đặt liên kết đôi vào các acid béo. Hoàn toàn không có oxygen, nó ngừng mọc sau vài lượt, trừ khi có người cho nó cả hai thứ [@andreasen1953; @andreasen1954]. Nấm men trong bình không có khí của Pasteur có thể đã thiếu chúng.

*Nấm men cũng tạo rượu khi có không khí.* Khi đường dồi dào, nấm men bánh mì lên men phần lớn số đường ấy, dù bạn thổi vào bao nhiêu không khí [@malina2021]. @sec:living-with-little-oxygen sẽ trở lại thói quen lạ này.

## Hai con đường trong một bảng

::: compare cmp:m2-05-two-roads (Tới lactate hay tới ethanol)
| | Tới lactate | Tới ethanol |
| --- | --- | --- |
| Số bước từ pyruvate | một | hai |
| Chất nhận electron | pyruvate | acetaldehyde |
| Từ một glucose | hai lactate, hai proton | hai ethanol, hai carbon dioxide |
| ATP cho mỗi glucose | hai | hai |
| Ai dùng | cơ, hồng cầu, nhiều vi khuẩn | nấm men, vài loài thực vật, một ít loài cá |
:::

Hãy nhìn hàng nói về ATP. Hai con đường kiếm được như nhau, và chúng kiếm được trước khi tách ra. Thứ mà cả hai tạo ra là một chất mang rỗng.

::: check chk:m2-05-marked-three
Bạn cho nấm men ăn glucose chỉ được đánh dấu ở carbon 3. Sau đó dấu nằm ở đâu? Còn trong một bắp cơ đang chạy nước rút thì nó nằm ở đâu?
:::
