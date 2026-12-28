---
title: Các hệ đệm của cơ thể
source: content/F2-chemistry-for-biology/15-buffers/05-the-buffers-of-the-body.md
source_hash: 61dcd67b
translator: agent:f2-ch15
reviewed_by: ""
---

Cơ thể bạn chạy hoá học của nó trong một dải pH hẹp, và nó giữ dải đó bằng các hệ đệm. Dịch bên trong một tế bào được giữ gần pH 7,2, chủ yếu bởi các ion phosphate và bởi nhiều nhóm acid và base yếu trên protein. Máu được giữ gần pH 7,4, chủ yếu bởi một cặp liên hợp: acid carbonic và ion hydrogencarbonate. Hệ đệm máu này là cái ta theo dõi, vì nó làm điều mà cả tập đã nhắm tới, và vì nó làm việc theo một cách mà thoạt nhìn có vẻ bất khả.

Cặp bắt đầu từ carbon dioxide mà các tế bào của bạn tạo ra. Bạn đã gặp chuỗi này ở Chương 13. Carbon dioxide hoà tan trong máu và phản ứng với nước thành acid carbonic, acid này nhả một ion hydrogen để tạo ion hydrogencarbonate [@flowers2019]:
$$ \mathrm{CO_2} + \mathrm{H_2O} \rightleftharpoons \mathrm{H_2CO_3} \rightleftharpoons \mathrm{H^+} + \mathrm{HCO_3^-}. $$
Hãy đọc hai đầu như một cặp liên hợp. Đối tác acid là carbon dioxide hoà tan, đứng thay cho acid carbonic, vì gần như toàn bộ acid được giữ dưới dạng carbon dioxide thuần. Đối tác base là ion hydrogencarbonate. Cùng nhau chúng làm nên hệ đệm bicarbonate.

::: definition def:f2-15-bicarbonate-buffer (Hệ đệm bicarbonate) {lean="none: một thuật ngữ hoá học, không phải một phát biểu toán học"}
**Hệ đệm bicarbonate** là cặp liên hợp của acid carbonic và ion hydrogencarbonate giữ pH của máu. Carbon dioxide hoà tan đóng vai acid yếu, và ion hydrogencarbonate $\mathrm{HCO_3^-}$ đóng vai base liên hợp. Phương trình Henderson-Hasselbalch cho nó dùng lượng carbon dioxide hoà tan cho acid, lượng này được đặt bởi áp suất carbon dioxide trong phổi.
:::

## pH của máu từ hai con số

Hãy viết phương trình Henderson-Hasselbalch cho cặp này. Base là hydrogencarbonate, và acid là carbon dioxide hoà tan, nên
$$ \mathrm{pH} = \mathrm{p}K_\mathrm{a} + \log_{10}\frac{[\mathrm{HCO_3^-}]}{[\mathrm{CO_2}]}, $$
với một $\mathrm{p}K_\mathrm{a}$ biểu kiến là 6,1 cho cặp này trong máu [@flowers2019]. Lượng carbon dioxide hoà tan đi theo áp suất carbon dioxide trong phổi, qua định luật Henry của Chương 9. Giờ đặt vào các số liệu cho máu khoẻ mạnh và tìm pH của nó. Đây là phép tính mà cả tập đã hướng tới.

::: example ex:f2-15-blood-ph (pH của máu từ carbon dioxide và hydrogencarbonate của nó)
Máu động mạch khoẻ mạnh giữ hydrogencarbonate ở $[\mathrm{HCO_3^-}] = \qty{24}{mmol/L}$ [@milo2015]. Áp suất carbon dioxide khoảng 40 đơn vị trên thang mà các nhà sinh lí học dùng, và carbon dioxide hoà tan tính ra ở $[\mathrm{CO_2}] = \qty{1.2}{mmol/L}$ [@flowers2019]. Tỉ lệ base trên acid là
$$ \frac{[\mathrm{HCO_3^-}]}{[\mathrm{CO_2}]} = \frac{24}{1.2} = 20. $$
Đặt điều này vào phương trình, với $\log_{10} 20 = 1.30$:
$$ \mathrm{pH} = 6.1 + \log_{10} 20 = 6.1 + 1.30 = 7.40. $$
Vậy máu nằm ở pH 7,40, giá trị khoẻ mạnh. Bạn đã tính pH của máu từ carbon dioxide và hydrogencarbonate của nó, đó là cột mốc của tập này.
:::

## Vì sao một hệ đệm mở vượt qua quy tắc thông thường

Nhìn lại tỉ lệ đó. Base gấp hai mươi lần acid. Theo quy tắc dải hữu ích của @sec:buffer-capacity-and-the-useful-range, một dung dịch đệm lệch như vậy lẽ ra phải kém. Nó nằm hơn một bậc trên pKa của nó là 6,1, với ít acid trong dự trữ, nên một acid thêm vào lẽ ra phải áp đảo nó. Trong một bình kín thì nó sẽ vậy. Máu không phải là một bình kín. Nó là một hệ mở, như Chương 13 đã trình bày, và điều đó thay đổi mọi thứ.

Hai cơ quan nuôi cặp từ bên ngoài. Phổi đặt đối tác acid. Chúng thổi bớt carbon dioxide ra nhanh như nó tích lại, nên chúng giữ carbon dioxide hoà tan ở một mức ổn định, thấp. Thận đặt đối tác base. Chúng thêm hoặc lấy đi hydrogencarbonate qua nhiều giờ, giữ nó gần mức ổn định của nó. Vì phổi bơm đầy đối tác acid từ không khí và thận bơm đầy đối tác base, không cái nào từng bị cạn. Dung dịch đệm không thể cạn. Tỉ lệ lệch, cái sẽ làm tê liệt một dung dịch đệm kín, được giữ mở suốt ngày bởi hai cơ quan thay thế những gì mà bất kì acid hay base thêm vào dùng hết.

::: principle prin:f2-15-open-buffer (Một hệ đệm mở mạnh hơn nhiều một hệ kín) {scope="the bicarbonate buffer of blood, with the lungs and the kidneys holding its two partners"}
Một dung dịch đệm trong một bình kín chỉ làm việc trong vòng một bậc quanh pKa của nó và chỉ cho tới khi một đối tác bị cạn. Một dung dịch đệm được giữ mở, với một nguồn bên ngoài thay thế mỗi đối tác, không bị giữ ở giới hạn đó. Hệ đệm bicarbonate của máu chạy ở một tỉ lệ xa 1, ngoài dải của dung dịch đệm kín, thế mà nó bảo vệ pH mạnh mẽ. Phổi không ngừng thay thế carbon dioxide, và thận không ngừng thay thế hydrogencarbonate. Một đối tác mở biến một dung dịch đệm yếu thành một dung dịch mạnh.
:::

## Hơi thở đặt ra acid

Phổi cho một điều khiển nhanh và mạnh, vì chúng đặt một đối tác của cặp từng phút một. @fig:f2-15-bicarbonate-buffer vẽ điều đó. Thở nhanh và mạnh, không vận động thêm, và bạn thổi ra nhiều carbon dioxide hơn các tế bào của bạn tạo ra. Carbon dioxide hoà tan, đối tác acid, rơi. Theo phương trình, một acid nhỏ hơn nâng tỉ lệ base trên acid, nên pH dâng: máu bớt acid hơn. Điều này trả lời câu hỏi dự đoán thứ hai. Thở nhanh không vận động nâng pH của máu, một trạng thái gọi là nhiễm kiềm hô hấp. Thở quá chậm, hay nín thở, và carbon dioxide tích lại, đối tác acid dâng, và pH rơi. Đây là lý do một người hoảng loạn, thở quá mức, có thể thấy chóng mặt, và vì sao thở vào một túi giấy, cái trả lại một phần carbon dioxide, có thể làm dịu nó.

::: figure fig:f2-15-bicarbonate-buffer {fig=f2-15-bicarbonate-buffer width=1 alt="Hai khung. Khung trái cho thấy cặp bicarbonate trong máu: một cột cao cho base hydrogencarbonate ở 24 đơn vị và một cột thấp cho acid carbon dioxide hoà tan ở 1,2 đơn vị, một tỉ lệ 20 trên 1, và bên dưới nó là tổng pH bằng 6,1 cộng log của 20, bằng 7,40. Khung phải cho thấy một thang pH thẳng đứng từ 6,8 tới 8 với kim chỉ ở 7,4. Một mũi tên hướng lên ghi thở nhanh, ít carbon dioxide hơn chỉ tới một pH cao hơn; một mũi tên hướng xuống ghi thở chậm, nhiều carbon dioxide hơn chỉ tới một pH thấp hơn. Một ghi chú ghi phổi đặt ra đối tác acid."}
Hệ đệm bicarbonate của máu. Trái: base, hydrogencarbonate, đứng ở khoảng hai mươi lần acid, carbon dioxide hoà tan, và phương trình Henderson-Hasselbalch cho pH 7,40. Phải: phổi đặt đối tác acid bằng lượng carbon dioxide mà chúng lấy đi. Thở nhanh hạ carbon dioxide và nâng pH; thở chậm nâng carbon dioxide và hạ pH. Các con số là cho máu động mạch khoẻ mạnh.
:::

## Làm một dung dịch đệm trong bếp

Bạn có thể cho thấy toàn bộ ý của chương này bằng thực phẩm. Baking soda là sodium hydrogencarbonate, một nguồn của đối tác base. Giấm là acid acetic loãng, một acid yếu. Trộn chúng theo lượng đúng và bạn giữ cả một acid và base liên hợp của nó trong một cái cốc: một dung dịch đệm. Đặt nó đối lại nước thường và thêm một acid, từng giọt, vào mỗi cái. Nước nhường ngay; dung dịch đệm giữ vững.

::: lab lab:f2-15-kitchen-buffer (Một dung dịch đệm trong bếp đối lại một lượng acid) {kind=home kit=kitchen number=1 hazard=1 minutes=30 days=1 replicates=2 people=self organisms="" control="a glass of plain water with the same red cabbage indicator added, which takes the acid with no buffer to resist it"}
*Câu hỏi.* Một dung dịch đệm baking soda và giấm có chống lại acid thêm vào tốt hơn nước thường không?

*Dự đoán của bạn.* Hãy viết ra bạn nghĩ mỗi cốc sẽ nhận bao nhiêu giọt nước chanh trước khi màu của nó chuyển, và vì sao.

::: safety
Thực hành này chỉ dùng thực phẩm và đồ uống: baking soda, giấm, nước chanh, nước và bắp cải tím. Tất cả đều an toàn khi cầm. Đừng uống cốc nào một khi đã cho chất chỉ thị vào. Không bao giờ thêm bất kì sản phẩm tẩy rửa, thuốc tẩy hay chất thông cống nào vào các cốc, và không bao giờ trộn các sản phẩm tẩy rửa với nhau, vì một số cặp toả ra một khí nguy hiểm. Chỉ dùng các vật dụng bếp được nêu tên ở đây.
:::

Làm một chất chỉ thị bắp cải tím bằng cách ngâm vài lá thái nhỏ trong nước ấm cho tới khi nước chuyển tím sẫm, rồi gạn lấy phần chất lỏng có màu. Trong một cốc, khuấy một thìa cà phê baking soda vào nửa cốc nước. Rồi thêm giấm từng ít một cho tới khi bọt ga gần như ngừng. Đây là dung dịch đệm của bạn, giữ hydrogencarbonate và acid carbonic cùng nhau. Trong một cốc thứ hai, cho cùng thể tích nước thường làm đối chứng. Thêm một ít chất chỉ thị vào mỗi cốc, để cả hai cho cùng màu ban đầu. Giờ thêm nước chanh vào mỗi cốc, từng giọt, đếm các giọt, và khuấy sau mỗi giọt. Theo dõi màu. Nước thường chuyển về phía hồng hay đỏ sau vài giọt. Dung dịch đệm giữ màu của nó thêm nhiều giọt nữa, vì hydrogencarbonate của nó nhận lấy acid, cho tới khi cuối cùng nó cũng cạn và màu chuyển.
:::

Dung dịch đệm và đối chứng bắt đầu ở cùng màu. Đối chứng dịch chuyển sau vài giọt; dung dịch đệm dịch chuyển chỉ sau nhiều giọt. Bạn đang xem dung lượng đệm cạn dần. Hydrogencarbonate nhận lấy mỗi lượng acid, như ở @sec:how-the-pair-holds-the-line, cho tới khi nó bị dùng hết, và chỉ khi đó pH mới rơi như nó đã rơi trong nước từ giọt đầu tiên.

::: check chk:f2-15-blood-ratio
Máu khoẻ mạnh giữ hydrogencarbonate ở khoảng hai mươi lần carbon dioxide hoà tan, với một pKa biểu kiến là 6,1. Dùng phương trình Henderson-Hasselbalch để tìm pH.
:::

::: check chk:f2-15-fast-breathing
Bạn thở nhanh và mạnh không vận động và thổi bớt carbon dioxide ra. Dùng cặp bicarbonate, hãy nói đối tác nào rơi, pH nhích về chiều nào, và gọi tên trạng thái.
:::

::: check chk:f2-15-why-open
Một tỉ lệ 20 trên 1 sẽ làm nên một dung dịch đệm kém trong một bình kín. Vì sao hệ đệm bicarbonate của máu làm việc tốt đến vậy ở tỉ lệ này? Hãy trả lời trong một hoặc hai câu.
:::
