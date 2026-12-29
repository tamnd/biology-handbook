---
title: Có bao nhiêu rễ
source: content/P1-plant-biology/05-roots-search-and-hold/01-how-much-root.md
source_hash: "15b2be2f"
translator: agent:p1-ch05
reviewed_by: ""
---

Hãy lấy từ bếp một củ cà rốt và một cây hành lá, cả hai còn nguyên đầu dưới. Củ cà rốt là một chiếc rễ to, thon dần xuống dưới, với những sợi mảnh mọc ra từ hai bên. Cây hành lá không có rễ chính. Một chùm sợi trắng, to gần như nhau, mọc ra từ cái đế dẹt của củ hành.

Đó là hai kiểu thường gặp. Ở kiểu thứ nhất, chiếc rễ mọc ra từ hạt vẫn là rễ chính, và các rễ bên rẽ nhánh từ nó. Đó là *rễ cọc*. Cây đậu có rễ cọc, cà rốt, xoài và sồi cũng thế. Ở kiểu thứ hai, chiếc rễ từ hạt sớm bị bỏ lại phía sau. Rễ mới lần lượt mọc ra từ gốc thân và làm thành một chùm, gọi là *rễ chùm*. Lúa, lúa mì, ngô, tre và mọi cây họ lúa khác đều làm theo cách này.

Ở lúa, rễ mới mọc ra từ các đốt ở gốc thân, 5 đến 25 rễ ở mỗi đốt [@yoshida1981]. Vì thế một cây lúa bị cắm quá sâu trong bùn, hoặc có rễ cũ đã chết, sẽ làm một bộ rễ mới từ thân. Hãy nhìn lại @fig:p1-05-opening-plate: cây đậu treo trên một cái neo, còn cây lúa treo trên một cái chổi.

## Đo thứ không ai thấy

Muốn đếm rễ, bạn phải lấy được chúng ra nguyên vẹn. Hãy rửa trôi đất bằng một tia nước nhẹ, trên một cái rây. Trải rễ ra một cái khay phẳng, và đo. Với một cây lớn, đó là việc của nhiều tuần, mà những sợi mảnh nhất vẫn đứt.

Trong một sách giáo khoa về lúa, Shouichi Yoshida cho biết kết quả của một cây lúa mọc một mình trong một thùng đất. Khi trổ bông, nó có hai đến ba *kilômét* rễ [@yoshida1981]. Trên ruộng cạn mà lúa mọc kín, dưới mỗi mét vuông có từ 15 đến \qty{34}{km} rễ. Mét vuông ấy bằng mặt một cái bàn nhỏ.

Còn cây lúa mạch đen của Dittmer? Tính tròn, nó có 14 triệu chiếc rễ với chiều dài khoảng \qty{620}{km}. Nếu bạn đặt chúng nối đuôi nhau, chúng sẽ đi gần hết quãng đường bộ từ Hà Nội vào Huế [@hamburgroots]. Bề mặt của rễ là khoảng 235 mét vuông, và trên đó có 14 tỉ lông hút với thêm 400 mét vuông nữa [@dittmer1937; @marin2021]. Vậy một cây cỏ có bề mặt dưới đất lớn hơn hai sân quần vợt. Đó là một cây, trong một cái thùng không có ai bên cạnh. Ngoài đồng, các cây chia nhau đất, và mỗi cây có ít hơn nhiều.

::: example ex:p1-05-rye-per-day (Cây lúa mạch đen làm rễ nhanh đến đâu?)
Cây bốn tháng tuổi, tức là khoảng 120 ngày. Trung bình mỗi ngày nó thêm $620/120 = 5.2$ kilômét rễ. Nghe như một cỗ máy. Bây giờ hãy chia đều ra. Cuối cùng có 14 triệu chiếc rễ, và \qty{5.2}{km} là 5,2 triệu milimét: $5.2/14 = 0.37$. Vậy chỉ cần mỗi rễ dài thêm khoảng một phần ba milimét mỗi ngày là đủ. Như thế là chậm. Một chiều dài lớn đã ra đời từ một số lượng lớn những đầu rễ chậm chạp.

*Phép tính bỏ qua điều gì.* Ngày đầu tiên chỉ có một rễ, còn cuối cùng có 14 triệu. Phần thêm thật sự lúc đầu thì nhỏ, và lúc cuối thì nhiều hơn 5,2 kilômét một ngày rất nhiều.
:::

## Vì sao mảnh thế?

Từ cùng một lượng vật liệu, cây lúa có thể làm một chiếc rễ to bằng ngón tay cái. Nó lại làm nhiều kilômét sợi. Lí do là rễ lấy nước và chất khoáng qua bề mặt, trong khi vật liệu phải bỏ ra thì đi theo thể tích. Bạn đã biết điều này ở tế bào: một tế bào nhỏ có nhiều bề mặt hơn cho mỗi phần thể tích, tức là có [[surface-to-volume-ratio|tỉ lệ diện tích bề mặt trên thể tích]] lớn hơn. Đây là quy tắc cho rễ.

::: proposition prop:p1-05-thin-roots (Rễ mảnh hơn, bề mặt lớn hơn)
Cho một thể tích rễ $V$, lớn hơn 0, được làm thành các hình trụ đều có bán kính $r$, lớn hơn 0. Bỏ qua hai đầu của các hình trụ. Khi ấy diện tích xung quanh của chúng là $2V/r$. Vậy bán kính giảm một nửa thì bề mặt tăng gấp đôi.
:::

::: proof
Gọi $L$ là tổng chiều dài của các hình trụ. Thể tích của chúng là $V = \pi r^2 L$, nên $L = V/(\pi r^2)$. Mặt xung quanh của một hình trụ trải ra thành một dải rộng $2\pi r$. Tổng diện tích xung quanh là $2\pi r L = 2\pi r V/(\pi r^2) = 2V/r$. Thay $r$ bằng $r/2$ ta được $4V/r$, gấp đôi lúc trước.
:::

@fig:p1-05-thin-roots cho thấy quy tắc ấy với ba bó. Mỗi bó có cùng một lượng rễ.

::: figure fig:p1-05-thin-roots {fig=p1-05-thin-roots width=1 alt="Ba nhóm hình trụ dài bằng nhau, tất cả có cùng tổng thể tích. Trái: một hình trụ to có bán kính r và bề mặt S. Giữa: bốn hình trụ có bán kính bằng một nửa và bề mặt 2S. Phải: mười sáu hình trụ có bán kính bằng một phần tư và bề mặt 4S. Bên dưới mỗi nhóm có vẽ các đầu cắt của nó."}
Cùng một thể tích rễ, ba lần. Từ trái sang phải, bán kính giảm một nửa và bề mặt tăng gấp đôi. Để giữ thể tích ở cùng chiều dài, một rễ phải thành bốn, và bốn rễ phải thành mười sáu.
:::

::: example ex:p1-05-gram-of-rice-root (Một gam rễ lúa)
Một gam rễ lúa khô, tính trung bình, là một sợi dài 300 mét và rộng \qty{0.2}{mm} [@yoshida1981]. Bề mặt của nó lớn bao nhiêu?

Thể tích là $\pi \times (0.0001)^2 \times 300 = 9.4 \times 10^{-6}$ mét khối, tức là 9,4 xentimét khối. Một gam chất khô ấy khi còn tươi nặng khoảng mười gam, và phần lớn là nước.

Quy tắc cho bề mặt: $2 \times 9.4 \times 10^{-6}/0.0001 = 0.19$ mét vuông. Đó là ba tờ giấy A4.

Bây giờ hãy làm *một* chiếc rễ to bằng cây bút chì, bán kính \qty{3.5}{mm}, từ chính 9,4 xentimét khối ấy. Bề mặt của nó là $2 \times 9.4 \times 10^{-6}/0.0035 = 0.0054$ mét vuông, chưa bằng một phần mười của một tờ. Sợi mảnh có nhiều gấp $0.0035/0.0001 = 35$ lần.
:::

## Thế thì sao không mảnh hơn nữa?

Một sợi mảnh có cái giá của nó. Nó chóng khô, nó đứt, và nó bị ăn. Nó chỉ đủ chỗ cho vài ống nước hẹp, nên không chở được nhiều trên quãng đường dài. Phần lớn các cây có cả hai. Ở lúa, rễ chính rộng đến một milimét. Các nhánh mảnh dần từ cấp này sang cấp khác, xuống đến \qty{0.04}{mm} [@yoshida1981]. Rễ to thì giữ và chuyên chở, rễ mảnh thì lấy vào.

Tất cả những thứ này tốn đường. Ở cây mạ, khoảng một phần năm khối lượng khô là rễ, và khi cây trổ bông thì còn khoảng một phần mười [@yoshida1981]. Lá trả tiền cho từng milimét. Cái mà cây nhận lại là sự tiếp xúc với đất mới.

::: check chk:p1-05-tap-or-tuft
Bạn nhổ hai cây cỏ dại. Một cây để lại trong đất một cái lỗ như ngón tay, còn cây kia bứt lên cả một mảng đất. Cây nào trong hai cây có nhiều khả năng thuộc họ lúa hơn, và vì sao?
:::

::: check chk:p1-05-half-the-width
Một cây làm rễ mới rộng \qty{0.1}{mm} thay vì \qty{0.3}{mm}, từ cùng một thể tích mô. Bề mặt của chúng lớn gấp mấy lần? Chiều dài gấp mấy lần?
:::
