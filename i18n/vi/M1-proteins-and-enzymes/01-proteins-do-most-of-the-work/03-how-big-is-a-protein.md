---
title: Một protein lớn bao nhiêu?
source: content/M1-proteins-and-enzymes/01-proteins-do-most-of-the-work/03-how-big-is-a-protein.md
source_hash: "ea9947e5"
translator: agent:m1-ch01
reviewed_by: ""
---

Hãy phóng mọi thứ to lên một triệu lần. Phân tử amylase trong miệng bạn bây giờ là một hạt đậu, bề ngang 5 milimét. Một hồng cầu là một cái đĩa rộng hơn căn phòng, khoảng 7,5 mét. Sợi tóc trên đĩa của bạn là một ngọn tháp nằm nghiêng, dày 70 mét. Còn bạn sẽ cao 1 750 kilômét, khoảng một nửa bề rộng của Mặt Trăng.

Một protein nhỏ đến đâu, và ta biết điều đó bằng cách nào? Bạn có thể đi từ khối lượng của nó đến bề rộng của nó qua ba bước ngắn, và ba bước ấy đúng cho gần như mọi protein gọn.

## Từ chuỗi đến bề rộng

*Bước một: từ chiều dài chuỗi đến khối lượng.* Hai mươi loại gốc có khối lượng khác nhau, từ 57 ở glycine đến 186 ở tryptophan. Trong một chuỗi dài chúng bù trừ cho nhau. Với keratin của tóc, haemoglobin và amylase, giá trị trung bình nằm giữa 107 và 114. Hãy lấy 110 gam trong một mol cho mỗi gốc.

*Bước hai: từ khối lượng đến thể tích.* Các protein đã gấp được xếp rất chặt, bên trong ít chỗ trống. Một gam protein chiếm khoảng \qty{0.73}{cm^3} trong nước, và giá trị này ít thay đổi từ protein này sang protein khác [@erickson2009].

*Bước ba: từ thể tích đến bề rộng.* Hãy coi protein là một quả cầu. Khi đó bề rộng của nó suy ra từ thể tích.

::: model mod:m1-01-smooth-ball (Protein như một quả cầu nhẵn) {lean="none: a formula for the volume of a ball with a measured density, a model of a thing"}
Giả sử một protein là một quả cầu không có nước bên trong, và mỗi gam chiếm \qty{0.73}{cm^3}. Một mol có khối lượng $M$, nên một phân tử có thể tích
$$ V = \frac{\qty{0.73}{cm^3/g} \times M}{N_\mathrm{A}}. $$
Với khối lượng mol \qty{10000}{g/mol}, đó là \qty{12.1}{nm^3}. Một quả cầu có thể tích ấy rộng
$$ d = \left( \frac{6V}{\pi} \right)^{1/3}. $$
Đây là bề rộng nhỏ nhất mà một protein có khối lượng ấy có thể có. Một protein dài, dẹt hoặc đầy khe thì vươn xa hơn theo một hướng nào đó.
:::

::: example ex:m1-01-width-of-amylase (Amylase rộng bao nhiêu?)
Chuỗi có 496 gốc. Khối lượng là khoảng
$$ 496 \times 110 = 54560, $$
nên ta lấy \qty{55000}{g/mol}. (Tổng chính xác theo trình tự là 55 909.) Thể tích là
$$ V = \qty{12.1}{nm^3} \times \frac{55000}{10000} = \qty{66.6}{nm^3}. $$
Bề rộng của quả cầu là
$$ d = \left( \frac{6 \times \qty{66.6}{nm^3}}{3.1416} \right)^{1/3} = \left( \qty{127.2}{nm^3} \right)^{1/3} = \qty{5.0}{nm}. $$

Hãy so với cấu trúc. Theo toạ độ của tinh thể (1MFV), phân tử đo được khoảng 8 nhân 5 nhân 5 nanomet, kể cả mạch bên. Vậy quả cầu là một câu trả lời đầu tiên tốt, còn phân tử thật vươn xa hơn theo một hướng.
:::

Hãy nhìn lại bước cuối. Bề rộng tăng theo căn bậc ba của thể tích. Một chuỗi dài gấp tám lần cho một quả cầu có thể tích gấp tám, và $8^{1/3} = 2$. Quả cầu chỉ rộng gấp đôi. Đây là câu trả lời cho dự đoán thứ hai của bạn. Vì vậy rất nhiều protein có kích thước gần như nhau: một chuỗi 100 gốc cho quả cầu rộng khoảng \qty{2.9}{nm}, và một chuỗi 800 gốc cho quả cầu rộng khoảng \qty{5.9}{nm}.

## Một phòng tranh cùng tỉ lệ

@fig:m1-01-size-gallery cho thấy bảy protein và một ribosome theo cùng một tỉ lệ. Insulin thuộc loại nhỏ. Collagen là một thanh, và chỉ một mẩu ngắn của nó vừa với hình. Ribosome là cỗ máy nối các amino acid thành chuỗi. Nó được làm từ cả RNA và protein, và nó đứng ở đây để so sánh.

::: figure fig:m1-01-size-gallery {fig=m1-01-size-gallery width=1 alt="Các đường viền theo cùng một tỉ lệ, phía trên một vạch dài 10 nanomet. Từ trái sang phải ở hàng trên: insulin, lysozyme, haemoglobin, amylase, một kháng thể hình chữ Y, và một mẩu ngắn của thanh collagen. Ở hàng dưới là một phức hợp rubisco và một ribosome vi khuẩn, lớn nhất trong tất cả. Dưới mỗi hình là tên và số gốc của nó, và dưới ribosome là các chữ RNA và protein."}
Bảy protein và một ribosome theo cùng một tỉ lệ. Các đường viền được vẽ từ toạ độ trong Protein Data Bank. Con số dưới mỗi tên đếm mọi gốc của mọi chuỗi trong hình vẽ.
:::

Phòng tranh có một ngoại lệ cho quy tắc của ta. Một thanh hay một tấm lưới không theo quả cầu. Thanh collagen của gân dày 1,5 nanomet và dài 300 nanomet [@nelson2021]. Vì vậy trước hết hãy hỏi một protein có gọn hay không, rồi mới dùng quả cầu.

## Các chuỗi dài bao nhiêu?

Amylase là một chuỗi dài hay ngắn? Cơ sở dữ liệu UniProt giữ một danh sách có một protein cho mỗi gene của người làm ra protein: 20 414 protein trong bản mà chúng tôi dùng [@uniprot2025]. @fig:m1-01-length-histogram xếp chúng theo chiều dài và làm như vậy với vi khuẩn *Escherichia coli*.

::: figure fig:m1-01-length-histogram {fig=m1-01-length-histogram width=1 alt="Hai biểu đồ cột, cái này trên cái kia, có cùng trục ngang: số gốc trong chuỗi từ 0 đến 2000 theo từng bậc 100. Biểu đồ trên, người, 20 414 protein: các cột lên đến đỉnh 3354 ở khoảng 300 đến 399 gốc rồi thấp dần, với một cái đuôi vượt quá 2000. Một đường đánh dấu trung vị ở 415. Biểu đồ dưới, E. coli, 4403 protein: đỉnh 975 nằm ở khoảng 200 đến 299, ít chuỗi vượt 1000, và trung vị là 271."}
Các chuỗi dài bao nhiêu? Mỗi cột đếm số protein trong một bậc 100 gốc. (a) Người, 20 414 protein. (b) Vi khuẩn *E. coli*, 4 403 protein. Đường thẳng đứng là trung vị. Không vẽ: 467 chuỗi của người và một chuỗi của *E. coli* có từ 2 000 gốc trở lên. Dữ liệu từ UniProt [@uniprot2025].
:::

Điểm giữa của một danh sách như thế là trung vị: một nửa số chuỗi ngắn hơn, và một nửa dài hơn. Trung vị của người là 415 gốc, và của *E. coli* là 271. Vậy amylase, với 496 gốc, dài hơn điểm giữa một chút, còn mỗi chuỗi của haemoglobin thì ngắn.

Sự khác nhau này không phải chuyện riêng của hai loài ấy. Một phép so sánh 2 326 loài tìm thấy chiều dài ở giữa là 270 gốc ở vi khuẩn và 353 gốc ở sinh vật nhân thực, nhóm có động vật, thực vật và nấm [@nevers2023]. Vì sao thì người ta vẫn đang nghiên cứu.

Cái đuôi của danh sách ở người rất dài. Ở tận cùng là titin, một protein của cơ, với 34 350 gốc. Số ấy gấp 83 lần trung vị. Những kẻ khổng lồ như thế kéo giá trị trung bình lên, ở đây là đến 559. Đó là lí do ta dùng trung vị.

## Chuỗi sẽ vươn xa đến đâu?

Một chuỗi đã gấp che đi chiều dài của nó. Trong toạ độ của amylase, một carbon alpha cách carbon alpha kế tiếp \qty{0.38}{nm}. Chuỗi chạy theo đường zigzag, nên một chuỗi kéo căng dài thêm ít hơn một chút với mỗi gốc, khoảng \qty{0.36}{nm}. 496 gốc của amylase sẽ vươn tới
$$ 496 \times \qty{0.36}{nm} = \qty{179}{nm}. $$
Chuỗi này nằm gọn trong một quả cầu 5 nanomet. Bạn có thể cảm nhận tỉ lệ ấy bằng một miếng bột nhào.

::: lab lab:m1-01-dough-chain (Một chuỗi và quả cầu của nó) {kind=home kit=kitchen hazard=1 minutes=60 days=1 replicates=3 people=none organisms="none" control="quả cầu cỡ giữa, có bề rộng và chiều dài mà bạn tính từ quả nhỏ trước khi đo"}
*Câu hỏi.* Bề rộng của quả cầu và chiều dài của chuỗi tăng thế nào khi một protein có nhiều gốc hơn?

*Dự đoán của bạn.* Quả cầu lớn có lượng bột nhào gấp mười lần quả nhỏ. Nó sẽ rộng gấp mấy lần? Khi bạn lăn nó thành một chuỗi thì chuỗi sẽ dài gấp mấy lần?

::: safety
Bột mì sống có thể mang mầm bệnh, nên không ai ăn miếng bột nhào, và thú nuôi cũng không được ăn. Sau đó hãy rửa tay, thước và bàn. Bột mì không dành cho người dị ứng với nó. Hãy dùng bột gạo hoặc đất nặn.
:::

*Bạn cần.* Bộ 0, căn bếp: 120 gam bột mì, 20 gam muối, khoảng 65 mililít nước, một cái cân nhà bếp, một cây thước và một tờ giấy nướng bánh.

*Các bước.*

1. Nhào bột mì, muối và nước thành một khối bột chắc và mịn. Thêm bột nếu nó dính.
2. Cân ba miếng: \qty{8}{g} cho insulin (51 gốc), \qty{23}{g} cho một chuỗi beta của haemoglobin (146 gốc), và \qty{78}{g} cho amylase (496 gốc). Tỉ lệ của mô hình này là 0,16 gam cho một gốc.
3. Vo mỗi miếng thành một quả cầu. Đặt quả cầu giữa hai quyển sách và đo khoảng hở. Xoay nó, đo tất cả ba lần, và lấy giá trị trung bình.
4. Từ bề rộng của quả nhỏ, tính bề rộng của hai quả kia bằng căn bậc ba. Viết ra trước khi bạn đo.
5. Lăn mỗi quả cầu thành một chuỗi dày bằng ngón tay út, khoảng \qty{1}{cm}, và đều hết mức có thể. Đo chiều dài của nó.
6. Vo cả ba thành quả cầu lần nữa và lặp lại bước 3 và 5 hai lần.

| Miếng | Khối lượng | Bề rộng quả cầu | Chiều dài chuỗi |
| --- | --- | --- | --- |
| insulin | \qty{8}{g} | | |
| chuỗi beta | \qty{23}{g} | | |
| amylase | \qty{78}{g} | | |

*Từ số đếm đến câu trả lời.* Chia mỗi số của miếng lớn cho số của miếng nhỏ. Khối lượng cho $78/8 = 9.75$. Nếu quy tắc quả cầu đúng, bề rộng cho khoảng $9.75^{1/3} = 2.1$, và chiều dài cho khoảng 9,75.

*Điều gì có thể sai.* Một quả cầu mềm bị xẹp xuống và trở nên quá rộng. Một chuỗi có chỗ dày hơn thì quá ngắn. Cân nhà bếp có thể lệch một gam, điều này đáng kể với miếng nhỏ và hầu như không đáng kể với miếng lớn.

*Chất thải.* Bột nhào bỏ vào rác thực phẩm hoặc thùng rác, không đổ xuống bồn rửa, vì nó sẽ dính ở đó.

Chúng tôi chưa thử bài này trên bàn. Với bột nhào nặng 1,2 gam trong mỗi xentimét khối, các quả cầu sẽ rộng 2,3, 3,3 và 5,0 xentimét. Các chuỗi sẽ dài khoảng 8, 24 và 83 xentimét.
:::

::: check chk:m1-01-width-of-lysozyme
Lysozyme của trứng gà có 129 gốc. Hãy ước lượng khối lượng của nó và bề rộng của quả cầu.
:::

::: check chk:m1-01-median-or-mean
Một danh sách có năm chuỗi gồm 100, 200, 300, 400 và 34 000 gốc. Hãy cho biết trung vị và giá trị trung bình. Số nào nói với bạn nhiều hơn về một chuỗi thường gặp?
:::
