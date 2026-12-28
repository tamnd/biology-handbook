---
title: Những tế bào thoát khỏi quy tắc
source: content/C1-cell-biology/02-why-cells-are-small/05-cells-that-escape.md
source_hash: cdf4cade
translator: agent:vi-c1-02
reviewed_by: ""
---

Năm 2022, các nhà sinh học mô tả một loài vi khuẩn mà bạn có thể gắp lên bằng nhíp. Nó là một sợi trắng dài khoảng một xentimét, và nó là một tế bào [@volland2022]. Theo các quy tắc của chương này, lẽ ra nó phải chết đói. Vậy mà nó sống trên những chiếc lá chết trong vùng biển ấm của Guadeloupe, và nó sống tốt.

Hãy nhìn cách các quy tắc được lập ra. Quy tắc về hình dạng nói "không thay đổi hình dạng". Quy tắc về thời gian nói "không có dòng chảy và không có lực kéo". Giới hạn ở @sec:what-diffusion-can-feed lấy một hình cầu ăn ở mọi phần thể tích của nó. Mỗi từ ngữ này là một cánh cửa, và @fig:escape-ways cho thấy năm loại tế bào đi qua một trong các cửa đó.

::: figure fig:escape-ways {fig=c1-02-escape-ways width=1 alt="Một hàng năm hình vẽ. Dẹt: một hồng cầu nhìn từ cạnh. Dài: một tế bào thần kinh với các động cơ trên một đường ray. Được khuấy: một ống với một dòng chảy lên một bên và xuống bên kia. Gấp nếp: một tế bào với một bàn chải gồm những ngón tay mảnh ở trên. Phần lớn rỗng: một tế bào lớn với một lớp sống mỏng quanh một kho chứa nhạt màu. Trong mỗi hình, các mũi tên ngắn gấp khúc đánh dấu quãng đường mà khuếch tán vẫn phải đi."}
Năm cách thoát ra. Trong mỗi hình, các mũi tên đánh dấu phần đường còn lại cho khuếch tán. Trong cả năm, nó đều ngắn. Không theo tỉ lệ.
:::

## Dẹt: tế bào hồng cầu

Hồng cầu của bạn mang oxygen, và chúng phải nạp và tháo oxygen nhanh. Mỗi tế bào là một đĩa rộng khoảng \qty{8}{\micro m} với một vết lõm ở cả hai mặt, như trong @fig:red-cell-photo. Không phần nào của nó cách xa da.

::: figure fig:red-cell-photo {fig=c1-02-red-cell-photo width=0.7 alt="Hình vẽ theo lối ảnh hiển vi điện tử của hồng cầu người: các đĩa với một vết lõm ở giữa, một số nằm phẳng và một số đứng cạnh."}
Hồng cầu người như kính hiển vi điện tử quét cho thấy, trong một hình vẽ. Hãy tìm một tế bào đứng cạnh: nó cho thấy đĩa mỏng đến mức nào.
:::

::: example ex:red-cell (Nó dẹt đến mức nào?)
Một hồng cầu người có thể tích $V = \qty{99}{\micro m^3}$ và diện tích bề mặt $S = \qty{149}{\micro m^2}$ [@namvar2021]. Hãy coi nó như một tấm phẳng dày $h$. Một tấm có hai mặt lớn, nên mỗi mặt có một nửa diện tích bề mặt. Thể tích là một mặt nhân với bề dày: nửa của $S$, nhân với $h$. Đảo lại:
$$ h = \frac{2V}{S} = \qty{1.3}{\micro m}. $$
Vậy không điểm nào cách da quá nhiều hơn nửa micrômét. Giờ hãy so với một hình cầu cùng thể tích. Bán kính của nó suy ra từ thể tích của một hình cầu, @prop:sphere-surface-volume:
$$ r = \sqrt[3]{\frac{3V}{4\pi}} = \qty{2.87}{\micro m}. $$
Diện tích bề mặt của nó là $4\pi r^2 = \qty{103}{\micro m^2}$. Tế bào thật có lượng da gấp 1,4 lần so với lượng cần để bọc phần bên trong của nó.
:::

Phần da dư có một công dụng thứ hai. Các mạch máu hẹp nhất thì mảnh hơn bề rộng của tế bào, nên nó phải gập lại để đi qua. Một hình cầu đầy không thể gập: nó không có da dư. Một cái túi vơi một nửa thì gập được.

::: evidence ev:red-cell-tubes (Cái gì cho phép một hồng cầu đi qua ống hẹp?)
*Câu hỏi.* Có phải phần da dư cho phép một hồng cầu đi qua một kênh hẹp, hay là độ mềm của tế bào?

*Phương pháp.* Các nhà nghiên cứu đẩy từng hồng cầu người một vào các kênh hình nêm. Nơi một tế bào bị kẹt cho biết ống hẹp nhất mà nó có thể đi qua. Họ cũng đo diện tích bề mặt và thể tích của chính các tế bào đó, 2 562 tế bào.

*Đối chứng.* Họ làm một số tế bào cứng lại bằng một hoá chất buộc các protein lại với nhau. Các tế bào này đi vào cùng những kênh đó, trộn với các tế bào không xử lí, để tất cả gặp cùng điều kiện.

*Kết quả.* Các tế bào không xử lí có thể đi qua một ống rộng \qty{3.0}{\micro m}. Các tế bào bị làm cứng với liều nhỏ cũng vậy. Nhưng các tế bào có ít diện tích bề mặt hơn so với thể tích thì bị kẹt sớm hơn [@namvar2021].

*Loại trừ.* Trong khoảng độ cứng này, độ mềm không phải là cái quyết định. Tỉ lệ diện tích bề mặt trên thể tích mới quyết định.

*Còn bỏ ngỏ.* Các kênh không phải là mạch sống, và một tế bào trong cơ thể đi qua chúng trong một dòng chảy. Các tế bào cứng hơn nhiều có thể hành xử theo cách khác.
:::

Điều gì xảy ra với một người mà hồng cầu mất phần da dư này?

::: case case:round-red-cells (Một bé gái có hồng cầu tròn)
Một bé gái ra đời ở Maroc sau một thời gian bình thường trong bụng mẹ. Vào ngày thứ hai, da của bé vàng. Máu của bé chứa nhiều chất thải vàng được tạo ra khi hồng cầu vỡ. Vào ngày 30, bé có chưa tới một nửa sắc tố đỏ của máu so với lúc mới sinh. Mẹ của bé cũng mắc cùng bệnh, bệnh hồng cầu hình cầu di truyền, và các bác sĩ đã cắt lá lách của bà nhiều năm trước [@mbarki2026]. Trong bệnh này, màng của hồng cầu bám kém vào lưới protein bên dưới nó. Nó bị mất dần từng mảnh nhỏ, và các tế bào trở nên tròn, như trong @fig:spherocyte-photo. Bé gái nhận hồng cầu từ một người hiến, và máu của bé hồi phục. Câu chuyện này giải thích một bệnh. Nó không phải là lời khuyên y khoa.
:::

::: figure fig:spherocyte-photo {fig=c1-02-spherocyte-photo width=0.7 alt="Hình vẽ một tiêu bản máu nhuộm. Phần lớn hồng cầu nhạt màu ở giữa. Vài tế bào nhỏ hơn, sẫm hơn và màu đều, vì chúng tròn."}
Máu của một bệnh nhân mắc bệnh hồng cầu hình cầu di truyền, trong một hình vẽ. Các tế bào nhỏ sẫm màu không có tâm nhạt là những tế bào tròn. Tâm nhạt của các tế bào khác là vết lõm của đĩa.
:::

::: example ex:chain-round-cell (Từ một mảnh màng bị mất tới da vàng)
Hãy lần theo chuỗi, và đọc to từng mắt xích. Màng mất đi những mảnh nhỏ, nên diện tích bề mặt giảm. Thể tích giảm ít hơn, nên tỉ lệ diện tích bề mặt trên thể tích giảm. Tế bào trở nên tròn hơn và không có da dư. Nó không thể gập qua các khe hẹp trong lá lách, nên nó bị giữ lại đó và bị phá huỷ. Số tế bào vỡ nhiều hơn số mà cơ thể có thể thay thế: máu mang ít oxygen hơn, và đứa trẻ xanh xao và mệt mỏi. Sắc tố đỏ của các tế bào vỡ biến thành một sắc tố vàng, nhanh hơn mức gan có thể dọn: da chuyển vàng. Còn vì sao lá lách của người mẹ bị cắt bỏ? Các tế bào tròn vẫn tròn, nhưng nơi phá huỷ chúng đã không còn.
:::

## Dài: tế bào thần kinh

Các tế bào thần kinh điều khiển ngón chân của bạn bắt đầu ở lưng và kết thúc ở bàn chân. Mỗi tế bào có một cánh tay, sợi trục, dài tới một mét [@maday2014]. Sợi trục chỉ dày vài micrômét, nên thức ăn băng qua cạnh của nó không khó khăn gì. Nhưng phần lớn protein của nó được tạo ra ở đầu kia, ở lưng.

::: example ex:axon (Một mét nhờ ngẫu nhiên, một mét nhờ động cơ)
Một protein có $D = \qty{1.0e-11}{m^2/s}$, tức là \qty{10}{\micro m^2/s}, và sợi trục có $L = \qty{1.0}{m}$. Bằng khuếch tán, protein cần
$$ t = \frac{L^2}{2D} = \qty{5.0e10}{s}, $$
tức là khoảng 1 600 năm. Bằng động cơ thì lại là chuyện khác. Một protein động cơ đi dọc sợi trục cùng hàng hoá của nó với tốc độ khoảng $v = \qty{1.0e-6}{m/s}$, một micrômét trong mỗi giây [@maday2014]. Khi đó
$$ t = \frac{L}{v} = \qty{1.0e6}{s}, $$
tức là 12 ngày. Hàng hoá nhanh nhất đi nhanh gấp mấy lần.
:::

Các động cơ dùng nhiên liệu ở mỗi bước, còn khuếch tán thì miễn phí. Khi nào nhiên liệu đáng bỏ ra? Thời gian của một chuyến đi có đích tăng theo $L$, còn thời gian của một bước đi ngẫu nhiên tăng theo $L^2$. Trong @fig:motor-or-diffusion, hai đường cắt nhau nơi $L/v = L^2/(2D)$, tại $L = 2D/v$. Với protein của ta, đó là \qty{20}{\micro m}, cỡ của một tế bào bình thường. Dưới mức đó, con đường miễn phí cũng là con đường nhanh. Trên mức đó nhiều thì chỉ động cơ tới được.

::: figure fig:motor-or-diffusion {fig=c1-02-motor-or-diffusion width=0.85 alt="Một biểu đồ với luỹ thừa của mười trên cả hai trục, khoảng cách từ 1 micrômét tới 1 mét và thời gian. Đường của khuếch tán lên hai bước cho mỗi bước ngang, đường của động cơ lên một bước. Chúng cắt nhau tại 20 micrômét. Tại một mét, khuếch tán đọc là 1 600 năm và động cơ 12 ngày. Một hình vẽ tế bào thần kinh với sợi trục dài của nó chạy dọc trục khoảng cách."}
Thời gian mang một protein qua một khoảng cách, bằng khuếch tán và bằng một động cơ ở \qty{1}{\micro m/s}. Các đường cắt nhau tại \qty{20}{\micro m}. Hãy theo cả hai tới chiều dài của một tế bào thần kinh ở chân bạn.
:::

## Được khuấy: tảo vòng và rong biển

Tảo vòng mọc như một khu rừng nhỏ trên đáy các hồ nước sạch. Giữa hai vòng nhánh, thân của *Chara corallina* là một tế bào duy nhất, dài tới \qty{10}{cm} và dày tới \qty{1}{mm} [@goldstein2015]. Đặt một cây dưới kính hiển vi học đường và bạn thấy phần bên trong của nó chảy, lên một bên và xuống bên kia, suốt cả ngày. Dòng chảy này gọi là **dòng tế bào chất**. @fig:chara-streaming theo nó qua bốn bước.

::: mechanism mech:streaming (Một tế bào tảo vòng tự khuấy mình thế nào)
1. Các bó sợi mảnh của protein actin nằm dọc thành tế bào. Protein động cơ myosin ngồi trên các túi nhỏ trong tế bào chất và đi dọc các sợi đó. Nhiên liệu của nó, ATP, thúc đẩy nó.
2. Các túi di chuyển, và chúng kéo theo chất lỏng quanh chúng. Nhờ vậy cả lớp tế bào chất trượt dọc thành. Các sợi hướng lên ở một nửa tế bào và hướng xuống ở nửa kia, nên có hai dòng.
3. Lớp đang chuyển động kéo theo phần bên trong của không bào lớn ở giữa. Ma sát giữa các lớp thúc đẩy dòng này, không có động cơ nào trong đó.
4. Một phân tử đi dọc tế bào theo dòng. Nó chỉ băng qua quãng ngắn cuối cùng, từ dòng tới nơi nó được dùng, bằng chuyển động ngẫu nhiên.

::: figure fig:chara-streaming {fig=c1-02-chara-streaming width=1 alt="Bốn ô của một tế bào dài. 1: một động cơ với một túi trên một sợi actin gần thành. 2: lớp tế bào chất trượt lên ở bên trái và xuống ở bên phải. 3: kho chứa ở giữa quay theo nó. 4: một phân tử đi xa dọc tế bào rồi theo một đường gấp khúc ngắn tới thành."}
Số của mỗi ô là số của bước. Trong ba ô đầu, hãy nhìn cái gì kéo cái gì. Không theo tỉ lệ.
:::
:::

Dòng chảy đạt tới \qty{100}{\micro m/s}. Ở tốc độ đó, \qty{10}{cm} mất \qty{1000}{s}, khoảng 17 phút. Một phân tử nhỏ với $D$ khoảng \qty{1000}{\micro m^2/s} sẽ cần 58 ngày bằng khuếch tán.

Một loài rong biển nhiệt đới còn đi xa hơn nữa. *Caulerpa taxifolia* có một thân bò, lá xanh trông như lông vũ, và giác bám như rễ, như trong @fig:caulerpa-photo. Thân có thể dài hơn một mét. Không có một vách nào cắt ngang nó từ đầu tới cuối: cả cây rong là một tế bào, với rất nhiều nhân [@ranjan2015]. Một tế bào như vậy gọi là cộng bào. Các dải tế bào chất chạy qua nó theo cả hai chiều [@goldstein2015].

::: figure fig:caulerpa-photo {fig=c1-02-caulerpa-photo width=0.75 alt="Hình vẽ một thảm dày những tán lá màu xanh tươi hình lông vũ trên đáy biển cát. Những thân bò trên cát nối các tán lá với nhau."}
*Caulerpa taxifolia*, trong một hình vẽ. Năm 2000 nó là loài xâm lấn trong một đầm phá ở California. Mỗi lá lông vũ, cùng với thân nối nó với lá kế tiếp, là một phần của một tế bào.
:::

## Gấp nếp: lớp lót ruột

Các tế bào lót ruột non của bạn phải thu nhận thức ăn cho cả cơ thể. Mặt của mỗi tế bào quay về phía thức ăn là một bàn chải gồm hàng nghìn ngón tay mảnh, như trong @fig:microvilli-photo. Một ngón tay là một **vi nhung mao**. Màng của nó được nâng đỡ bởi các sợi actin bên trong. Thành ruột cũng có những nếp gấp lớn hơn. Ở người, các ngón tay lớn của thành và các vi nhung mao cùng nhau làm diện tích bề mặt lớn gấp 60 tới 120 lần [@helander2014].

::: figure fig:microvilli-photo {fig=c1-02-microvilli-photo width=0.7 alt="Hình vẽ theo lối ảnh hiển vi điện tử, phần đỉnh của các tế bào từ ruột. Một bàn chải dày và đều gồm những ngón tay mảnh song song phủ mép trên của mỗi tế bào."}
Bàn chải của một tế bào ruột như kính hiển vi điện tử cho thấy, trong một hình vẽ. Mỗi ngón tay là một vi nhung mao. Thể tích của tế bào gần như không đổi, còn diện tích bề mặt tăng lên nhiều lần.
:::

## Phần lớn rỗng: hành tây và vi khuẩn khổng lồ

Hãy nhìn một tế bào biểu bì của hành tây trong @fig:onion-section. Nó là một cái hộp dài khoảng một phần ba milimét, và nó trông khổng lồ bên cạnh các tế bào của chính bạn. Nhưng phần lớn của nó là một [không bào]{.idx}, một cái túi nước với muối và đường. Tế bào chất, nơi công việc được làm, là một lớp áo mỏng ở mặt trong của thành. Về thức ăn, chỉ lớp áo là đáng kể.

::: figure fig:onion-section {fig=c1-02-onion-section width=0.85 alt="Một tế bào hành tây dài cắt dọc. Một thành dày, một lớp áo tế bào chất mỏng với nhân bị ép sang một bên, và một không bào lớn nhạt màu chiếm phần giữa. Mũi tên từ da tới điểm sống xa nhất rất ngắn."}
Một tế bào biểu bì hành tây, cắt mở ra. Màu đánh dấu lớp sống. Mũi tên chỉ con đường dài nhất mà một phân tử thức ăn phải đi để tới một nơi nó được dùng. Không theo tỉ lệ.
:::

Vi khuẩn của chiếc nhíp dùng cùng cách thoát ra đó, và nhiều hơn nữa. Đây là thẻ của nó.

::: organism org:t-magnifica {organism=thiomargarita-magnifica fig=fig:thiomargarita}
Kích thước: một sợi dài trung bình \qty{9.7}{mm}, và tới \qty{20}{mm} [@volland2022]. Hệ gene: khoảng 12 triệu cặp base, trong hàng trăm nghìn bản sao trong một tế bào. Nơi sống: lá chìm của cây đước đỏ ở Guadeloupe. Vì sao các nhà sinh học nghiên cứu nó: nó lớn hơn nhiều so với kích thước mà các tính toán đã đưa ra làm giới hạn cho một vi khuẩn. Nó chưa mọc được trong phòng thí nghiệm.
:::

::: figure fig:thiomargarita {fig=c1-02-thiomargarita width=0.9 alt="Bên trái, một sợi trắng đứng trên một chiếc lá nâu, với một thước 2 milimét, và các chồi ở đầu ngọn. Bên phải, một lát cắt ngang nó cho thấy một không bào rộng nhạt màu và một lớp ngoài mỏng với những chấm nhỏ, một số được đánh dấu là túi chứa DNA. Lớp này được ghi là 3 micrômét."}
*Thiomargarita magnifica*. Bên trái: cả tế bào. Bên phải: một lát cắt qua nó. Lớp sống ở mép chỉ dày khoảng \qty{3}{\micro m}. Các chấm là các túi chứa DNA của nó.
:::

Một không bào chiếm 73 phần trăm tế bào. Tế bào chất ở mép của nó là một lớp dày khoảng \qty{3.3}{\micro m} [@volland2022]. Một vi khuẩn không có động cơ chở hàng dọc bên trong. Nhưng một protein băng qua lớp này trong khoảng nửa giây. Và nó không phải tới từ nơi xa: các bản sao của DNA nằm dọc khắp tế bào trong những túi nhỏ, cùng với ribosome. Nhờ vậy mỗi phần của tế bào tự tạo protein của mình.

## Năm cách, một ý

::: compare cmp:ways-out (Năm cách lách giới hạn)
| | Cái gì khác biệt | Ví dụ | Cái gì còn lại cho khuếch tán |
| --- | --- | --- | --- |
| Dẹt | Mỏng theo một chiều | Tế bào hồng cầu | Khoảng nửa micrômét |
| Dài | Mỏng theo hai chiều; động cơ cho chiều thứ ba | Tế bào thần kinh ở chân | Bề rộng của sợi trục |
| Được khuấy | Một dòng chảy mang hàng hoá | Tảo vòng, *Caulerpa* | Từ dòng tới nơi sử dụng |
| Gấp nếp | Nhiều da hơn trên cùng thể tích | Tế bào ruột | Vẫn con đường như trước, qua nhiều cửa hơn |
| Phần lớn rỗng | Một lớp sống mỏng quanh một kho chứa | Tế bào hành tây, *Thiomargarita magnifica* | Bề dày của lớp |
:::

Không tế bào nào trong số này phá vỡ định luật khuếch tán. Mỗi tế bào giữ cho bước cuối cùng ngắn. Một số làm nhiều hơn một việc: tế bào hành tây cũng có dòng chảy, và vi khuẩn khổng lồ vừa dài vừa phần lớn rỗng.

Những gã khổng lồ này có đến từ một tổ tiên khổng lồ chung không? Hãy đặt chúng lên cây sự sống. Vi khuẩn khổng lồ, hai loài tảo lục và các loài động vật nằm trên những nhánh cách xa nhau, và phần lớn họ hàng của chúng có tế bào nhỏ. Cách đọc đơn giản nhất là tế bào lớn đã xuất hiện nhiều lần. Mỗi dòng tìm ra một cách với những bộ phận mà nó có: tảo thì dùng động cơ, vi khuẩn thì không có động cơ nhưng có nhiều bản sao DNA của mình.

::: check chk:which-way
Một tế bào cơ ở đùi bạn có thể dài vài xentimét, và nó có hàng trăm nhân dọc chiều dài. Nó giống gã khổng lồ nào ở trên, và nhiều nhân giúp ích cho việc gì?
:::

::: check chk:stream-stops
Một loại thuốc chặn myosin của một tế bào tảo vòng, và dòng chảy đứng yên. Những phần nào của tế bào gặp rắc rối trước? Bạn cần biết gì để nói sớm đến mức nào?
:::

::: check chk:flat-limit
Một tế bào dẹt có thể rộng bằng một cái đĩa ăn mà vẫn sống bằng khuếch tán không? Hãy nói quy tắc nào cho phép điều đó, và còn gì khác có thể trục trặc.
:::
