---
title: Nơi việc sao chép bắt đầu
source: content/G2-molecular-biology/03-copying-dna/06-where-copying-begins.md
source_hash: "ea233e74"
translator: agent:g2-ch03
reviewed_by: ""
---

Hãy lấy lại bức ảnh cũ nhất của chương này: một vòng hạt tách làm đôi trên một quãng đường. Có hai chỗ mà các vệt gặp nhau. Phải chăng một chỗ là điểm xuất phát đứng yên, và chỗ kia là một cái chạc đang chạy? Hay cả hai đều chạy?

Cairns nghĩ đến một chạc chạy hết cả vòng [@cairns1963b]. Bức ảnh của một khoảnh khắc không trả lời được. Tấm ảnh chụp hai người trên đường không nói ai đang bước đi.

## Hai chạc, không phải một

David Prescott và Peter Kuempel tìm ra cách đưa thời gian vào bức ảnh. Họ để *E. coli* bắt đầu sao chép trong thức ăn phóng xạ yếu, rồi cho nó thức ăn phóng xạ mạnh trong vài phút. DNA làm ra trước cho những hàng hạt thưa, và DNA làm ra sau cho những hàng dày. Nếu một chạc chạy, vệt có *một* đầu dày. Nếu cả hai chạy, vệt có đầu dày ở *hai* bên. Họ thấy hạt dày ở cả hai đầu [@prescott1972]. Cả hai chạc đều chạy, rời xa nhau.

::: definition def:g2-03-origin-of-replication (Điểm khởi đầu tái bản) {lean="none: a place on a chromosome, found by experiment"}
**Điểm khởi đầu tái bản** là một chỗ trên nhiễm sắc thể, nơi chuỗi xoắn kép được mở ra và việc sao chép bắt đầu. Hai chạc rời khỏi nó, mỗi chạc một hướng.
:::

Vòng của *E. coli* có một điểm khởi đầu (@fig:g2-03-origins, bên trái). Nó dài khoảng 250 cặp. Có những protein nhận ra các chữ của nó. Chúng gắn vào đó, bẻ cong DNA và mở ra một quãng giàu A và T. Từ Chương 2, Chuỗi xoắn kép, bạn biết vì sao một quãng như thế dễ rời ra hơn. Rồi hai helicase vào chỗ, và hai chạc lên đường.

::: figure fig:g2-03-origins {fig=g2-03-origins width=1 alt="Trái: vòng DNA của E. coli, mở ra ở phía trên, với hai chạc rời một điểm khởi đầu theo hai hướng và sẽ gặp nhau ở phía dưới. Vòng có 4,64 triệu cặp base. Phải: một quãng nhiễm sắc thể người ở ba thời điểm. Trước hết hai bong bóng ngắn mở ra, rồi bốn bong bóng to nhỏ khác nhau, và cuối cùng các bong bóng đã gặp nhau và quãng ấy là hai chuỗi xoắn kép."}
Trái: một điểm khởi đầu và hai chạc trên vòng của *E. coli*. Phải: một quãng nhiễm sắc thể người có nhiều điểm khởi đầu, ở ba thời điểm. Các bong bóng gặp nhau thì nhập làm một.
:::

## Thời gian của một vi khuẩn

Bây giờ bạn đổi được chiều dài thành thời gian. Hãy nghĩ đến hai đội sơn hàng rào quanh một cánh đồng. Họ bắt đầu ở cùng một cái cổng, đi ngược chiều nhau, và xong việc khi gặp nhau. Mỗi đội sơn một nửa hàng rào. Vậy

$$ t = \frac{L}{2 v}, $$

trong đó $L$ là chiều dài của vòng tính bằng cặp, $v$ là tốc độ của một chạc tính bằng cặp trên giây, và 2 là số chạc.

::: estimate est:g2-03-time-ecoli (*E. coli* cần bao lâu?)
Vòng có $L = 4639221$ cặp [@blattner1997]. Trong thức ăn tốt ở 37 °C, một chạc đi được khoảng 1 000 cặp mỗi giây [@okazaki2017]. Vậy
$$ \frac{4639221}{2 \times 1000} = 2320 $$
giây, và $2320/60 = 38.7$ phút.

Stephen Cooper và Charles Helmstetter đo thời gian này ở tế bào đang lớn và được khoảng 40 phút [@cooper1968]. Nếu bạn đưa 40 phút vào và hỏi tốc độ, bạn được $4639221/(2 \times 2400) = 966$ cặp mỗi giây.
:::

Giờ đến một câu đố. Trong nước dùng giàu dinh dưỡng, *E. coli* cứ 20 phút phân chia một lần. Sao chép mất 40 phút, và tế bào còn cần khoảng 20 phút nữa để phân chia. Làm sao một tế bào ra đời nhanh hơn thời gian chép DNA của nó?

Cooper và Helmstetter đã giải được câu đố. Tế bào không chờ. Nó bắt đầu vòng kế tiếp trong khi vòng trước còn đang chạy. Vì vậy trong nước dùng giàu dinh dưỡng, một tế bào ra đời với DNA đã chép được một nửa, và các bản chép ấy cũng đang được chép. Thời gian cho *một* vòng vẫn là 40 phút. Thời gian *giữa* hai lần bắt đầu là 20 phút. Người thợ làm bánh cũng làm thế với loại bánh cần nướng 40 phút: cứ 20 phút cho vào một ổ, thì cứ 20 phút lại ra một ổ.

## Thời gian của một con người

Joel Huberman và Arthur Riggs kéo căng DNA của tế bào chuột hamster và tế bào người trên phiến kính, sau một thời gian ngắn trong thức ăn phóng xạ. Họ không thấy một vệt dài. Họ thấy nhiều vệt ngắn thành hàng trên cùng một sợi, như những mũi khâu [@huberman1968]. Nhiễm sắc thể của động vật được sao chép từ nhiều điểm khởi đầu, và từ mỗi điểm có hai chạc đi ra.

::: estimate est:g2-03-time-human (Một nhiễm sắc thể người cần bao lâu?)
Vadim Chagin và các cộng sự đo các chạc ở một dòng tế bào người, HeLa. Một chạc làm được 1,65 nghìn cặp trong một phút, tức là $1650/60 = 27.5$ cặp trong một giây [@chagin2016]. Chậm hơn ở *E. coli* 35 lần.

*Một điểm khởi đầu.* Nhiễm sắc thể 1 có khoảng 248 triệu cặp [@nurk2022]. Với một điểm khởi đầu ở giữa, mỗi chạc phải đi 124 triệu cặp:
$$ \frac{124000}{1.65} = 75200 $$
phút, hay $75200/1440 = 52$ ngày. Các tế bào ấy chép toàn bộ DNA của mình trong 570 phút, chín giờ rưỡi.

*Ít nhất phải có bao nhiêu?* Trong 570 phút, một cặp chạc đi được $2 \times 1.65 \times 570 = 1880$ nghìn cặp. Vậy nhiễm sắc thể 1 cần ít nhất $248000/1880 = 132$ điểm khởi đầu, nếu tất cả bắt đầu ngay phút đầu tiên.

*Thật ra có bao nhiêu?* Nghiên cứu tìm thấy trung bình cứ 189 nghìn cặp có một điểm khởi đầu. Như thế có $248000/189 = 1310$ điểm trên nhiễm sắc thể 1. Nếu tất cả bắt đầu cùng lúc, các chạc sẽ gặp nhau sau $189/(2 \times 1.65) = 57$ phút.
:::

Vậy tế bào có số điểm khởi đầu gấp mười lần mức tối thiểu, mà lại mất thời gian gấp mười lần mức có thể. Hai con số nói cùng một điều: các điểm khởi đầu không bắt đầu cùng lúc. Ở mỗi thời điểm, cứ mười điểm thì khoảng một điểm đang làm việc. Có những phần của nhiễm sắc thể luôn được chép sớm và những phần khác luôn được chép muộn. Vì sao tế bào làm theo thứ tự ấy là một câu hỏi đến nay vẫn còn bỏ ngỏ một phần.

Mỗi điểm khởi đầu chỉ được bắt đầu một lần trong một vòng. Nếu nó bắt đầu hai lần, một quãng sẽ được chép hai lần, và các tế bào con sẽ nhận những lượng DNA khác nhau. Tế bào động vật và thực vật chuẩn bị mọi điểm khởi đầu trước khi việc sao chép bắt đầu, và không chuẩn bị được điểm mới nào cho đến khi đã phân chia. Tập G9 kể cách chúng làm.

::: check chk:g2-03-three-origins
Một vòng tưởng tượng có 6 triệu cặp và tốc độ chạc 1 000 cặp mỗi giây. Sao chép mất bao lâu với một điểm khởi đầu? Còn với ba điểm khởi đầu cách đều nhau?
:::

::: check chk:g2-03-stuck-fork
Trong một tế bào *E. coli*, một trong hai chạc bị kẹt ngay sau khi xuất phát. Chạc kia đi tiếp. Bây giờ vòng này mất bao lâu? Vì sao một chạc kẹt gây hại ít hơn trên nhiễm sắc thể người?
:::
