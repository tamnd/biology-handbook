---
title: Hai chuỗi đặt cạnh nhau
source: content/M1-proteins-and-enzymes/16-families-of-proteins/01-two-globins-side-by-side.md
source_hash: "6a78977f"
translator: agent:m1-ch16
reviewed_by: ""
---

Hãy chích đầu ngón tay, và một giọt máu chứa hai loại chuỗi với số lượng bằng nhau. Chuỗi alpha của haemoglobin có 141 amino acid, chuỗi beta có 146. Đây là đoạn đầu của mỗi chuỗi, mỗi chữ là một amino acid, như trong Chương 3, Đọc một trình tự:

`VLSPADKTNVKAAWGKVGAHAGEYGAEALERMFLSF`

`VHLTPEEKSAVTALWGKVNVDEVGGEALGRLLVVYP`

Cả hai đều có chữ `WGKV`, và xa hơn một chút là `EAL`. Nhưng những chữ ấy không đứng thẳng dưới nhau, và may rủi làm được nhiều hơn ta tưởng. Vậy bạn cần hai thứ: một cách công bằng để đặt hai chuỗi cạnh nhau, và một thước đo xem may rủi cho được bao nhiêu.

## Trượt, rồi cắt

Hãy viết hai chuỗi lên hai băng giấy. Trượt băng này dọc theo băng kia và đếm những chỗ mà chữ trên và chữ dưới giống nhau. Ở phần lớn các vị trí, bạn đếm được từ 5 đến 14. Hãy đẩy băng alpha sang phải năm chỗ, và số đếm nhảy lên 44.

Bây giờ hãy xem 44 chỗ ấy nằm ở đâu. Trừ ba chỗ, tất cả nằm trong hai phần ba cuối của hai chuỗi. Ở một phần ba đầu, đẩy một chỗ thì khớp hơn. Không có cách đẩy nào hợp với cả chuỗi, nên bạn hãy lấy kéo. Cắt băng giấy ở nơi cách khớp thay đổi, rồi dịch các mảnh ra xa nhau. Những ô bỏ trống được gọi là chỗ trống, và người ta viết một dấu gạch cho mỗi ô. @fig:m1-16-alignment cho thấy kết quả.

::: figure fig:m1-16-alignment {fig=m1-16-alignment width=1 alt="Chuỗi alpha và chuỗi beta của haemoglobin người trong ba hàng chữ đôi, alpha ở trên và beta ở dưới. Những chỗ có cùng một chữ được tô nền. Có 62 chỗ như thế. Ba chỗ trống được vẽ thành dấu gạch: một ô gần đầu chuỗi alpha, hai ô ở beta gần vị trí 20, và sáu ô ở alpha gần vị trí 50. Hai chỗ được đánh dấu là histidine ở cả hai chuỗi: histidine giữ sắt và histidine ở phía đối diện."}
Hai chuỗi haemoglobin của bạn đặt cạnh nhau. Ô tô nền: cùng một amino acid ở cả hai chuỗi, tại 62 trong 139 chỗ có chữ đứng trên chữ. Các dấu gạch là chỗ trống. Hai dấu cho thấy các histidine ở hai phía của haem.
:::

::: definition def:m1-16-sequence-alignment (Bắt cặp trình tự) {lean="none: a term of biology, not a statement of mathematics"}
**Bắt cặp trình tự** là viết hai hay nhiều trình tự, cái này dưới cái kia, theo đúng thứ tự của chúng và có chỗ trống, sao cho mỗi chữ đứng dưới chữ mà nó được so sánh.
:::

Một chỗ trống nghĩa là gì? Trong dòng dõi của các sinh vật, thỉnh thoảng một gene mất đi hoặc có thêm vài chữ. Chỗ trống nói rằng: ở đây chuỗi này có một thứ mà chuỗi kia không có. Nó không nói chuỗi nào đã thay đổi. Sáu amino acid của beta không có bạn cặp ở alpha. Chỉ từ hai chuỗi, bạn không biết được alpha đã mất chúng hay beta đã có thêm.

## Giá của mỗi chỗ trống

Nếu chỗ trống không mất gì, bạn có thể làm cho bất kì hai trình tự nào khớp nhau. Bạn chỉ việc đẩy mỗi chữ đi cho tới khi gặp chữ giống nó. Vì vậy chỗ trống phải có giá. Một cặp tốt được cộng điểm, một cặp xấu bị trừ điểm.

Các điểm số đến từ kinh nghiệm. Năm 1992, Steven và Jorja Henikoff đếm trong những khối protein họ hàng xem một amino acid đứng vào chỗ của một amino acid khác thường xuyên đến đâu [@henikoff1992]. Leucine và isoleucine đều kị nước, cùng cỡ, và chúng hay thế chỗ nhau. Cặp ấy được 2 điểm. Hai leucine như nhau được 4 điểm. Leucine gặp aspartate, kị nước gặp mang điện, mất 4 điểm. Trong chương này, một chỗ trống mất 11 điểm, cộng thêm một điểm cho mỗi ô của nó.

Rồi máy tính tìm cách bắt cặp có tổng điểm cao nhất. Có quá nhiều cách để thử hết. Vì vậy nó điền một cái bảng từ góc này sang góc kia, và ở mỗi bước nó giữ lại con đường tốt nhất tính đến đó. Saul Needleman và Christian Wunsch công bố phương pháp này năm 1970 [@needleman1970].

::: definition def:m1-16-sequence-identity (Độ đồng nhất trình tự) {lean="none: a term of biology, not a statement of mathematics"}
**Độ đồng nhất trình tự** của hai trình tự đã bắt cặp là số chỗ có cùng một chữ, chia cho số chỗ có chữ đứng trên chữ.
:::

::: example ex:m1-16-identity (Độ đồng nhất của alpha và beta)
Cách bắt cặp có ba chỗ trống, dài một ô, hai ô và sáu ô. Còn lại $N = 139$ chỗ có chữ đứng trên chữ. Ở $n = 62$ chỗ trong số đó, hai chữ giống nhau. Độ đồng nhất là
$$ I = \frac{n}{N} = 0.45, $$
tức 45 phần trăm. Có chương trình chia cho chiều dài của chuỗi ngắn hơn, ở đây là 141, và được 44 phần trăm. Vì thế người viết cẩn thận nói rõ dưới vạch phân số là gì.
:::

## May rủi cho được bao nhiêu

45 phần trăm có nhiều không? Có 20 loại amino acid, nên bạn có thể nghĩ hai chuỗi không họ hàng trùng nhau ở một chỗ trong hai mươi. Nhưng có những amino acid phổ biến hơn những amino acid khác nhiều. Và chương trình được tự do đẩy các chỗ trống tới nơi có lợi nhất. Ai cố tìm thì sẽ thấy. Vậy hãy để may rủi cho xem nó làm được gì.

::: evidence ev:m1-16-scrambled (Sự giống nhau của alpha và beta có vượt quá may rủi không?)
*Câu hỏi.* Hai chuỗi có thành phần như alpha và beta có thể tình cờ trùng nhau ở 62 chỗ không?

*Phương pháp.* Một chương trình xáo trộn các chữ của chuỗi beta, như bạn tráo một cỗ bài. Rồi nó tìm cách bắt cặp tốt nhất của chuỗi đã xáo với alpha, theo cùng những quy tắc, và đếm. Nó làm việc này 1 000 lần. Các trình tự lấy từ UniProt [@uniprotm1ch16].

*Đối chứng.* Chuỗi đã xáo là đối chứng. Nó dài bằng beta và có cùng số lượng mỗi loại amino acid. Chỉ có thứ tự bị mất.

*Kết quả.* Các chuỗi đã xáo trùng với alpha ở trung bình 30 chỗ, và ở 43 chỗ trong trường hợp tốt nhất. Chuỗi beta thật trùng ở 62 chỗ. Điểm của nó là 277. Chuỗi tốt nhất trong 1 000 chuỗi đã xáo được 4 điểm.

*Loại trừ.* May rủi, và cả ý cho rằng sự giống nhau chỉ đến từ cùng một hỗn hợp amino acid.

*Còn bỏ ngỏ.* Phép thử cho thấy hai chuỗi có chung thứ tự các chữ. Nó không cho thấy vì sao lại như thế. Hai bản sao của một tổ tiên là lời giải thích giản dị, và các mục sau đưa ra những dấu hiệu độc lập của điều đó.
:::

Ba mươi chỗ nhờ may rủi là hơn một phần năm của chuỗi. Hãy nhớ con số ấy khi ai đó nói với bạn rằng hai protein "giống nhau 20 phần trăm". @fig:m1-16-luck cho thấy phép thử với ba cặp.

::: figure fig:m1-16-luck {fig=m1-16-luck width=1 alt="Ba biểu đồ cột xếp chồng lên nhau, có cùng một trục: số chỗ trùng nhau, từ 10 đến 70. Mỗi biểu đồ cho thấy 1 000 chuỗi đã xáo, với cái gò ở gần 28 đến 30. Một vạch đứng đánh dấu chuỗi thật. Alpha và beta: vạch đứng ở 62, xa về bên phải cái gò. Alpha và myoglobin: vạch đứng ở 38, sát mép phải của cái gò. Leghaemoglobin và myoglobin: vạch đứng ở 28, giữa cái gò."}
May rủi cho được bao nhiêu. Màu xám: số chỗ trùng nhau trong 1 000 lần bắt cặp với một chuỗi đã xáo. Vạch: chuỗi thật. (a) Alpha và beta của người. (b) Alpha của người và myoglobin của người. (c) Leghaemoglobin của đậu tương, *Glycine max*, và myoglobin của người.
:::

Ở (a) không còn gì để nghi ngờ. Ở (b), số đếm 38 nằm sát mép: 4 trong 1 000 chuỗi đã xáo cũng làm được như thế. Điểm số là thước đo tinh hơn số đếm, vì nó còn thấy được chỗ kị nước đứng trên kị nước. Ở đây cặp thật được 101 điểm, còn không chuỗi đã xáo nào vượt quá không điểm. Ở (c), số đếm chẳng nói lên điều gì. Hơn một nửa số chuỗi đã xáo làm được bằng hoặc hơn chuỗi thật.

Thế nhưng ngay trang đầu bạn đã thấy leghaemoglobin có nếp gấp của globin. Vậy độ đồng nhất thấp không cho thấy hai protein không có họ hàng. Nó cho thấy phép thử này đã đến giới hạn của mình.

::: remark rem:m1-16-twilight
Burkhard Rost so sánh hơn một triệu cặp protein có nếp gấp đã biết. Trên khoảng 30 phần trăm đồng nhất, cứ mười cặp thì chín cặp có họ hàng. Dưới 25 phần trăm, con số ấy chưa tới một phần mười [@rost1999]. Khoảng nằm giữa, từ chừng 20 đến 35 phần trăm, được gọi là vùng chạng vạng. Các giới hạn này đúng cho những đoạn dài. Một từ ngắn năm chữ có thể tình cờ trùng nhau tới 100 phần trăm.
:::

::: check chk:m1-16-small-alignment
Hãy đặt hai mảnh này cạnh nhau với một chỗ trống: `HGKKVADAL` và `HGKKVLGADAL`. Chỗ trống dài bao nhiêu? Độ đồng nhất là bao nhiêu?
:::

::: check chk:m1-16-which-pair
Hai cặp chuỗi cùng có độ đồng nhất 26 phần trăm. Ở cặp thứ nhất, đoạn bắt cặp dài 145 chỗ, ở cặp thứ hai dài 19 chỗ. Bạn tin sự giống nhau nào hơn, và bạn sẽ làm gì để kiểm tra nó?
:::
