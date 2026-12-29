---
title: Trả nước để lấy carbon
source: content/P1-plant-biology/07-leaves-catch-light-and-trade-gases/04-water-paid-for-carbon.md
source_hash: "1e71887d"
translator: agent:p1-ch07
reviewed_by: ""
---

Phơi một chiếc áo ướt lên dây vào một ngày khô và có gió, và hai giờ sau nó khô. Chiếc lá cũng có một bên trong ẩm ướt. Các tế bào xanh của nó đầy nước, và thành của chúng ẩm. Những căn phòng khí giữa chúng ẩm như phòng tắm sau khi có người tắm. Các lỗ khí mở nối căn phòng ấy với không khí khô của khu vườn.

## Hai chất khí, một cánh cửa

@fig:p1-07-two-gases cho thấy một lỗ khí bị cắt ngang. Hai chất khí đi qua nó, và mỗi chất đi đường của mình.

::: figure fig:p1-07-two-gases {fig=p1-07-two-gases width=1 alt="Một lỗ khí bị cắt ngang, có một tế bào xanh ẩm và một khoảng khí ở phía trên, còn không khí bên ngoài ở phía dưới. Các mũi tên nét đứt chỉ carbon dioxide đi lên qua lỗ, từ 400 phần trong một triệu ở ngoài đến 300 ở trong. Nhiều mũi tên hơn và mảnh hơn chỉ hơi nước đi xuống qua lỗ ấy, từ không khí ẩm bên trong ra không khí khô bên ngoài."}
Một lỗ khí ở lớp da dưới, bị cắt ngang. Mỗi chất khí đi từ phía có nhiều nó hơn đến phía có ít nó hơn. Con số 300 ở bên trong là một giá trị giả định cho ví dụ tính toán. Tỉ lệ thật của các mũi tên là vài trăm trên một, và không hình vẽ nào cho thấy được điều ấy.
:::

*Carbon dioxide đi vào.* Lục lạp dùng hết nó dần, nên bên trong có ít hơn bên ngoài. Chất khí khuếch tán về nơi đang thiếu.

*Hơi nước đi ra.* Bên trong lá, không khí gần như no hơi nước. Bên ngoài thì ít hơn. Vì vậy nó khuếch tán ra ngoài.

Không có gì hút chất này vào hay ép chất kia ra. Lá không thể mở một lỗ khí cho carbon dioxide mà lại đóng lỗ ấy đối với nước. Lượng nước rời cây ở thể khí, phần lớn qua các lỗ khí, được gọi là *thoát hơi nước*, và Tập P2 theo dõi nó từ rễ đến không khí ([[transpiration>|thoát hơi nước]]).

Một phân tử nhẹ đi lang thang nhanh hơn một phân tử nặng. Nước có khối lượng phân tử là 18 và carbon dioxide là 44. Trong không khí, hơi nước khuếch tán nhanh gấp khoảng 1,6 lần carbon dioxide [@ouyang2017]. Đó là phần nhỏ của cuộc mua bán lỗ vốn này. Phần lớn hơn là sự chênh lệch giữa bên trong và bên ngoài.

::: model mod:p1-07-price (Cái giá của một phân tử) {lean="none: two diffusion laws with the same path, taken as assumptions"}
*Giả định.* Hai chất khí đi cùng một đường qua cùng những lỗ khí. Lá ở trong gió, nên lớp không khí đứng yên trên bề mặt lá không làm chúng chậm lại. Với mỗi chất khí, dòng đi qua tỉ lệ với mức chênh lệch của chính nó giữa bên trong và bên ngoài. Hơi nước đi dễ hơn carbon dioxide 1,6 lần. Không có gì rò qua lớp da phủ sáp.

*Kết quả.* Gọi $\Delta p_{\mathrm{w}}$ là mức chênh lệch của hơi nước và $\Delta p_{\mathrm{c}}$ là mức chênh lệch của carbon dioxide, cả hai tính bằng áp suất. Khi ấy, với mỗi phân tử carbon dioxide nhận được, lá mất đi
$$ n = 1.6 \times \frac{\Delta p_{\mathrm{w}}}{\Delta p_{\mathrm{c}}} $$ {#eq:p1-07-price}
phân tử nước.

*Mô hình sai ở đâu.* Khi trời ẩm ướt hoặc lặng gió, không khí sát lá không giống không khí của khu vườn. Trong bóng tối lá không lấy carbon dioxide vào, và khi ấy $n$ không có nghĩa.
:::

::: example ex:p1-07-price-of-one (Cái giá lúc giữa trưa)
*Nước.* Trong các thí nghiệm với lúa mà ta dùng ở dưới, mức chênh lệch của hơi nước nằm trong khoảng từ 1,0 đến \qty{1.6}{kPa} [@ouyang2017]. Lấy giá trị giữa, \qty{1300}{Pa}.

*Carbon dioxide.* Bên ngoài có khoảng 400 phần trong một triệu. Giả sử bên trong là 300. Mức chênh lệch là 100 phần trong một triệu của áp suất không khí, tức của \qty{101300}{Pa}. Như thế là $101300 \times 100/1000000 = 10.1$ pascal.

*Tỉ số.* $\Delta p_{\mathrm{w}}/\Delta p_{\mathrm{c}} = 1300/10.1 = 129$. Con dốc của nước dốc hơn nhiều.

*Cái giá.* $n = 1.6 \times 129 = 206$ phân tử nước cho một phân tử carbon dioxide.
:::

Mô hình cho khoảng hai trăm. Lá thật trả bao nhiêu? Ouyang và các đồng nghiệp đo từng chiếc lá của nhiều giống lúa ở nhiệt độ 25 độ, trong ánh sáng mạnh. IR64 nhận 2,09 phân tử carbon dioxide cho mỗi nghìn phân tử nước. Vậy nó trả $1000/2.09 = 478$. Giống Salumpikit nhận 4,02 cho một nghìn, và trả $1000/4.02 = 249$ [@ouyang2017].

## Nước làm được gì trên đường đi

Nước ấy có bị phí không? Đối với cây thì nó đã mất, nhưng nó làm được hai việc trong lúc đi.

Nó làm mát. Một gam nước nhận vào nhiều nhiệt khi biến thành hơi, và chính lá cho phần nhiệt ấy. Vì thế bóng râm dưới tán cây mát hơn bóng râm dưới mái tôn. Dưới nắng, một chiếc lá héo ấm hơn chiếc lá tươi bên cạnh, và trong một phép thử năm 1909 mức chênh lệch lên đến bốn độ [@darwinacton1909].

Nó cũng giữ cho dòng nước chảy tiếp, và dòng ấy mang nước cùng chất khoáng từ rễ lên. Chương 6, Thân vận chuyển và nâng đỡ, đã cho thấy lực kéo bắt đầu ở lá như thế nào. Nhưng đừng coi đó là lí do của việc mất nước. Một cây sống trong không khí ẩm, mất ít nước, cũng vẫn lớn. Sự mất nước xảy ra trước hết vì cánh cổng phải mở để lấy carbon.

## Cây có thể trả ít hơn không?

Một lỗ khí cho cả hai chất khí đi qua. Nhưng hai chất không phụ thuộc vào nó như nhau. Trên đường của nước chỉ có lỗ khí. Trên đường của carbon dioxide có lỗ khí, rồi thành tế bào ẩm, rồi các màng, rồi hoá học của lục lạp. Khi lỗ khí ít đi, dòng nước giảm ngay. Lượng carbon có thể giảm ít hơn, chừng nào các bước khác còn quyết định nhịp của nó.

::: evidence ev:p1-07-fewer-pores (Có ít lỗ khí hơn thì cây lúa phải trả giá gì?)
*Câu hỏi.* Lúa có ít lỗ khí hơn có tiết kiệm nước không, và nó có phải trả giá bằng mùa gặt không?

*Phương pháp.* Robert Caine và các đồng nghiệp cho lúa giống IR64 làm ra nhiều hơn một tín hiệu của chính nó, một protein nhỏ ngăn các tế bào da biến thành tế bào khí khổng. Họ chọn ba dòng, với tác dụng yếu, vừa và mạnh. Lá của cây con có 62, 46 và 33 lỗ khí trong một milimét vuông, so với 127 ở cây gốc [@caine2019].

*Đối chứng.* IR64 không bị thay đổi, trong cùng những phòng trồng cây, với cùng lượng nước, ánh sáng và không khí.

*Kết quả.* Trong tuần thứ tư và thứ năm, hai trong ba dòng dùng khoảng 60 phần trăm lượng nước của đối chứng. Trong ánh sáng đến khoảng một nửa nắng gắt, chúng lấy vào lượng carbon dioxide như trước. Trong ánh sáng mạnh hơn thì chúng lấy vào ít hơn. Lá của chúng ấm hơn khoảng 0,3 độ. Khi đủ nước, sản lượng hạt vẫn như cũ. Sau một đợt khô hạn lúc trổ bông, một dòng cho nhiều hạt hơn đối chứng 27 phần trăm. Trong hạn hán và ở 40 độ, các cây đã thay đổi sống lâu hơn.

*Loại trừ.* Rằng mỗi lỗ khí mất đi là một phần carbon mất đi. Trong ánh sáng vừa, lỗ khí không phải là chỗ hẹp.

*Còn bỏ ngỏ.* Đây là cây trong phòng trồng, không phải trên ruộng với gió, sâu bệnh và những tuần nóng. Một chiếc lá làm mát kém hơn có thể khổ trong một đợt nóng. Lúa như thế có giúp được nông dân hay không thì phải thử trên ruộng và qua nhiều năm.
:::

::: principle prin:p1-07-one-door (Một cánh cửa cho hai chất khí) {scope="lá có lớp da phủ sáp, trong không khí khô hơn bên trong lá" evidence=ev:p1-07-fewer-pores lean="none: a statement on leaves that follows from measurements"}
Chiếc lá mở lỗ khí để lấy carbon dioxide thì mất nước qua chính những lỗ ấy. Điều gì làm chất khí vào dễ hơn cũng làm nước ra dễ hơn, nhưng hai thứ không thay đổi cùng một lượng.
:::

## Không khí làm thay đổi chiếc lá

Mức ở bên ngoài đang thay đổi. Năm 2022, không khí chứa trung bình 417 phần carbon dioxide trong một triệu, và năm 2025 là 426 [@noaaco2b]. Hai trăm năm trước con số ấy chưa đến 300. Chiếc lá có nhận ra không?

F. I. Woodward đếm lỗ khí trên lá ép của tám loài cây gỗ vùng ôn đới, được sưu tập trong khoảng hai trăm năm. Số lỗ trên mỗi đơn vị diện tích đã giảm khoảng 40 phần trăm, trong khi carbon dioxide tăng khoảng 60 phần trong một triệu [@woodward1987]. Trong phòng trồng cây, cây cũng làm ra ít lỗ khí hơn khi không khí được đổi từ 280 sang 340 phần trong một triệu.

Điều này khớp với cuộc mua bán: khi chất khí bớt loãng, ít cửa hơn cũng cho vào đủ. Nhưng hãy cẩn thận với hai điều. Lá trong một bộ sưu tập cũ không được hái theo kế hoạch nào, và lá ngoài nắng có nhiều lỗ khí hơn lá trong bóng râm. Và không phải loài nào cũng theo. Một số loài hầu như không đổi số lỗ của mình.

::: check chk:p1-07-cheaper-water
Không khí ẩm hơn, và mức chênh lệch của hơi nước giảm một nửa. Mọi thứ khác giữ nguyên. Cái giá bằng nước ra sao? Điều gì xảy ra khi mức chênh lệch của carbon dioxide giảm một nửa?
:::
