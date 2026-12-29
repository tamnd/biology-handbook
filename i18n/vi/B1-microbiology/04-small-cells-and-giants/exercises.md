---
title: Bài tập
source: content/B1-microbiology/04-small-cells-and-giants/exercises.md
source_hash: "43ba959b"
translator: agent:b1-ch04
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Bài nào dùng số đặt ra thì có nói rõ. Hãy dùng $D = \qty{6.7e-10}{m^2/s}$ cho glucose, và \qty{2.0e-9}{m^2/s} cho oxygen.

::: exercise exr:b1-04-pond-sugar {level=1 kind=computation}
Một cái ao tưởng tượng chứa \qty{1.0e-3}{mol/m^3} glucose, gấp 500 lần vùng ngoài khơi. Một tế bào tròn có bán kính \qty{1.0}{\micro m}.

1. Mỗi giây có thể có bao nhiêu phân tử đến được nó?
2. Nó giữ carbon bằng 125 tế bào *Pelagibacter*, nên nó cần $125 \times 5.0 \times 10^7$ phân tử. Bắt đủ chúng thì mất bao lâu?
3. Các tế bào thật cỡ này cần ít nhất hai mươi phút, và thường lâu hơn, để tăng gấp đôi. Bạn kết luận gì về thức ăn trong cái ao này?
:::

::: exercise exr:b1-04-share-of-receptors {level=1 kind=computation}
Một tế bào tròn có bán kính \qty{500}{nm}. Mỗi thụ thể là một mảng có bán kính \qty{1}{nm}.

1. Nó được bao nhiêu phần của mẻ lưới lớn nhất khi có 500, 5 000 và 50 000 thụ thể?
2. 5 000 thụ thể che bao nhiêu phần bề mặt?
3. Tế bào có chỗ cho tất cả 50 000 thụ thể. Nó cần mười loại thức ăn. Có 50 000 thụ thể của một loại thì tốt hơn, hay 5 000 của mỗi loại?
:::

::: exercise exr:b1-04-coli-as-a-bus {level=1 kind=estimation}
Hãy vẽ *E. coli*, dài \qty{3.9}{\micro m}, to bằng một chiếc xe buýt \qty{12}{m}. Theo cùng tỉ lệ, một tế bào *Pelagibacter* \qty{0.85}{\micro m}, một ribosome \qty{20}{nm}, một con ruồi giấm \qty{2.5}{mm} và một *Thiomargarita magnifica* \qty{9.7}{mm} khi ấy dài bao nhiêu? Với mỗi thứ, hãy kể một vật hay một quãng đường có cỡ ấy.
:::

::: exercise exr:b1-04-whose-record {level=1 kind=context}
Với mỗi câu, hãy nói câu ấy nhắc đến kỉ lục nào: tế bào nhỏ nhất, bộ gene ngắn nhất của một kẻ ở nhờ, bộ gene ngắn nhất lớn lên được trong phòng thí nghiệm, hay tế bào dài nhất. Rồi hãy gọi tên kẻ giữ kỉ lục trong chương này.

1. "Nó có 112 091 cặp base và sống trong một con rầy lá."
2. "Nó lọt qua một màng lọc có lỗ \qty{0.2}{\micro m}."
3. "Người ta đã bỏ đi mọi mẩu mà nó không cần đến."
4. "Bạn có thể nhấc nó lên bằng nhíp."
:::

::: exercise exr:b1-04-sentence-with-a-wish {level=1 kind=context}
Hãy viết lại mỗi câu sao cho nó nói điều gì xảy ra, không có mong muốn hay kế hoạch.

1. "Con *Caulobacter* đói bụng làm ra một cái cuống dài vì nó muốn có thêm phosphate."
2. "*Pelagibacter* vứt bỏ những gene vô dụng để tiết kiệm thức ăn."
3. "Tế bào dị hình hi sinh vì sợi của mình."
:::

::: exercise exr:b1-04-computer-walks {level=2 kind=data}
Một máy tính cho 200 phân tử đi lang thang trong một vùng nước yên vô tận. Chúng xuất phát ở những khoảng cách khác nhau đến tâm của một tế bào có bán kính \qty{2}{\micro m}. Các con số là đặt ra, nhưng thuộc loại mà một chương trình như thế cho.

| Điểm xuất phát, khoảng cách đến tâm | \qty{4}{\micro m} | \qty{8}{\micro m} | \qty{16}{\micro m} |
| --- | --- | --- | --- |
| Số phân tử có lúc chạm vào tế bào | 96 | 52 | 27 |

1. Hãy tính phần chạm vào tế bào, cho mỗi điểm xuất phát.
2. Hãy tìm một quy tắc đơn giản với bán kính $R$ và điểm xuất phát $r$ mà gần đúng với cả ba.
3. Hãy đoán số lần chạm cho điểm xuất phát \qty{4}{\micro m} và một tế bào có bán kính \qty{1}{\micro m}.
:::

::: exercise exr:b1-04-width-from-a-layer {level=2 kind=derivation}
Một sợi dài là một hình trụ có bán kính $R$. Một lớp sống dày $d$ nằm vòng quanh, và không bào lấp đầy phần còn lại. Không bào chiếm phần $v$ của thể tích.

1. Hãy chứng tỏ rằng $R = d/(1 - \sqrt{v})$.
2. Với *Thiomargarita magnifica*, $d = \qty{3.34}{\micro m}$ và $v = 0.732$. Hãy tính bề rộng của sợi.
3. Một bài tổng quan cho bề rộng là \qty{50}{\micro m} [@ionescu2023]. Bề dày lớp được đo với độ không chắc chắn khoảng \qty{1.5}{\micro m}. Hai giá trị có khớp nhau không?
:::

::: exercise exr:b1-04-colony-of-one {level=2 kind=estimation}
Hãy coi *Thiomargarita magnifica* là một hình trụ, dài \qty{9.7}{mm} và rộng \qty{50}{\micro m}, với 27 phần trăm là tế bào chất sống.

1. Thể tích sống là bao nhiêu micrômét khối?
2. Bao nhiêu tế bào *E. coli* cỡ \qty{4.4}{\micro m^3} có cùng thể tích sống ấy?
3. Mỗi bản sao trong 500 000 bản sao bộ gene phục vụ bao nhiêu thể tích sống? Hãy so với 8 đến 10 micrômét khối của bài tổng quan.
:::

::: exercise exr:b1-04-shrunk-cells {level=2 kind=data}
Các tế bào *Pelagibacter* đã cố định và làm khô cho thể tích \qty{0.01}{\micro m^3}, còn tế bào đông cứng cho \qty{0.037}{\micro m^3}.

1. Nếu co lại là toàn bộ lí do, và một tế bào co theo cùng một hệ số ở mọi hướng, thì hệ số ấy cho chiều dài là bao nhiêu?
2. Một tế bào đông cứng dài \qty{900}{nm}. Sau khi cố định và làm khô, nó sẽ dài bao nhiêu?
3. Bạn đọc trong một bài báo cũ rằng một vi khuẩn dài \qty{0.6}{\micro m} "dưới kính hiển vi điện tử". Bạn muốn biết điều gì trước khi dùng con số ấy?
:::

::: exercise exr:b1-04-genes-on-a-line {level=2 kind=data}
Bảng cho chiều dài bộ gene và số gene cho protein.

| Vi khuẩn | Triệu cặp base | Số gene |
| --- | --- | --- |
| *Nasuia* | 0,112 | 137 |
| JCVI-syn3.0, mọi gene | 0,531 | 473 |
| *Pelagibacter* | 1,309 | 1 354 |
| *E. coli* | 4,639 | 4 288 |

1. Hãy tính số gene cho mỗi triệu cặp base.
2. Một vi khuẩn mới có 2,9 triệu cặp base. Bạn chờ đợi bao nhiêu gene, và trong khoảng nào?
3. *Thiomargarita magnifica* có khoảng 12 triệu cặp base, và báo chí nói nó có "số gene gấp ba lần phần lớn vi khuẩn". Theo bảng, bạn chờ đợi điều gì? Hãy lấy *E. coli* làm "phần lớn vi khuẩn".
:::

::: exercise exr:b1-04-glow-comes-back {level=2 kind=data}
Một tia laser làm tối một tế bào của một chuỗi. Bảng cho chênh lệch ánh sáng giữa tế bào tối và các hàng xóm, tính bằng phần trăm của chênh lệch lúc đầu. Các con số là đặt ra.

| Thời gian, tính bằng giây | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Chuỗi A | 100 | 75 | 56 | 42 | 32 | 24 |
| Chuỗi B | 100 | 100 | 99 | 100 | 99 | 100 |

1. Mỗi giây, chênh lệch của chuỗi A được nhân với hệ số nào?
2. Sau bao lâu thì nó còn khoảng một nửa?
3. Một chuỗi là *Anabaena* bình thường và một chuỗi thiếu một gene cho những cánh cửa. Chuỗi nào là chuỗi nào?
4. Vì sao các nhà nghiên cứu phải kiểm tra rằng tia laser không giết chết tế bào?
:::

::: exercise exr:b1-04-mat-in-the-dark {level=2 kind=estimation}
Buổi tối, \qty{2}{mm} trên cùng của một tấm thảm chứa \qty{0.50}{mol/m^3} oxygen. Trong bóng tối không có gì làm ra oxygen. Các tế bào của lớp này dùng \qty{5.0e-4}{mol/(m^3 s)}. Con số cuối cùng này là đặt ra.

1. Kho dự trữ đủ dùng bao lâu, nếu không có oxygen mới từ trên xuống?
2. Trung bình oxygen cần bao lâu để khuếch tán qua \qty{2}{mm}?
3. Hãy so hai thời gian. Phép so sánh nói gì về oxygen ở đáy lớp này lúc nửa đêm?
:::

::: exercise exr:b1-04-headline {level=2 kind=context}
Một tờ báo in thế này. "Vi khuẩn khổng lồ phá vỡ các định luật của tự nhiên! Con quái vật to gấp 5 000 lần vi khuẩn bình thường. Với các bào quan của mình, nó là bậc thang còn thiếu giữa vi khuẩn và chúng ta."

Hãy tìm ba câu đi xa hơn bằng chứng trong chương này. Hãy viết cho tờ báo một đoạn ngắn vừa đúng vừa vẫn làm người ta tò mò.
:::

::: exercise exr:b1-04-thickest-layer {level=3 kind=derivation}
Một lớp sống phẳng có bề dày $L$. Oxygen có nồng độ $c$ chỉ chạm vào một mặt của nó, còn mặt kia bị bịt kín. Mỗi đơn vị thể tích dùng lượng $m$ mỗi giây.

1. Hãy chứng tỏ rằng oxygen đến được mặt kín chừng nào $L \le \sqrt{2Dc/m}$.
2. Hãy tính $L$ lớn nhất cho $c = \qty{0.23}{mol/m^3}$ và mức dùng oxygen của các tế bào ung thư trong Tập C1, $m = \qty{0.037}{mol/(m^3 s)}$.
3. Bề dày này gấp bao nhiêu lần lớp sống của *Thiomargarita magnifica*? Điều đó có chứng tỏ rằng việc thiếu oxygen không giới hạn lớp sống của kẻ khổng lồ không?
:::

::: exercise exr:b1-04-race-of-the-stalks {level=3 kind=context}
Hãy thiết kế một thí nghiệm kiểm tra xem cuống dài có giúp *Caulobacter vibrioides*, một vi khuẩn nước vô hại, để lại nhiều con cháu hơn khi thiếu phosphate hay không. Một phòng thí nghiệm được công nhận sẽ làm nó, còn bạn viết kế hoạch trên một trang.

1. Hãy nêu câu hỏi và hai loại tế bào mà bạn so sánh. Điều gì phải giống nhau ở cả hai?
2. Bạn đếm cái gì, và khi nào?
3. Hãy nêu hai đối chứng. Một trong hai phải cho thấy sự khác biệt có liên quan đến phosphate.
4. Kết quả nào sẽ chống lại ý cho rằng cái cuống là một cánh tay lấy thức ăn?
:::
