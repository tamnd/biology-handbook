---
title: Ba mươi, không phải ba mươi tám
source: content/M2-metabolism/07-the-respiratory-chain/04-thirty-not-thirty-eight.md
source_hash: "f054b4d6"
translator: agent:m2-ch07
reviewed_by: ""
---

Hãy hỏi một người học sinh học vào thập niên 1980 rằng một glucose cho bao nhiêu ATP. Câu trả lời đến ngay, như một số điện thoại: 38. Có người nói 36. Hỏi một sinh viên ngày nay, và bạn nghe 30 hoặc 32. Đường không thay đổi, ti thể cũng không. Vậy cái gì đã đổi?

## Đó là những electron nào?

Trước hết, hãy chắc chắn rằng không thiếu electron nào. Chương 3, Các chất mang electron, đã chỉ cách đếm xem mỗi nguyên tử carbon cho đi bao nhiêu electron trên đường trở thành carbon dioxide.

::: example ex:m2-07-which-carbon-gave (Carbon nào cho bao nhiêu electron?)
Trong carbon dioxide, carbon có số oxi hoá +4.

*Carbon 1* của glucose là carbon của một aldehyde, +1. Nó cho $4 - 1 = 3$ electron.

*Carbon 2, 3, 4 và 5* mỗi carbon giữ một OH và một H, thành 0. Mỗi carbon cho 4 electron, nên cả nhóm cho $4 \times 4 = 16$.

*Carbon 6* là một nhóm CH₂OH, −1. Nó cho $4 + 1 = 5$ electron.

*Gộp lại.* $3 + 16 + 5 = 24$ electron, hay 12 cặp. Mỗi cặp cần một chất mang, nên ta phải tìm 12 chất mang. Mỗi O₂ nhận bốn electron, nên $24/4 = 6$ phân tử oxygen được dùng, đúng như phương trình đốt cháy nói.

*Chúng đến khi nào?* Carbon 3 và 4 rời đi thành carbon dioxide trước khi chu trình bắt đầu. Carbon 2 và 5 rời đi ở vòng thứ hai, còn carbon 1 và 6 từ vòng thứ ba trở đi (Chương 6, Chu trình Krebs).
:::

Giờ hãy tìm mười hai chất mang ấy. Đường phân nạp đầy 2 NADH trong bào tương. Hai pyruvate nạp thêm 2 trên đường tới [[acetyl-coa|acetyl-CoA]]. Hai vòng của chu trình nạp 6 NADH và 2 FADH₂. Cộng lại là $2 + 2 + 6 + 2 = 12$. Đủ cả.

## Điền vào bảng

::: check chk:m2-07-fill-the-table
Chép bảng này ra và điền vào các chỗ trống.

| Nơi chất mang được nạp đầy | Chất mang | Số lượng | Proton cho mỗi chất | Số proton |
| --- | --- | --- | --- | --- |
| đường phân, trong bào tương | NADH | 2 | ? | ? |
| pyruvate tới acetyl-CoA | NADH | ? | 10 | ? |
| chu trình Krebs | NADH | ? | 10 | ? |
| chu trình Krebs | FADH₂ | ? | 6 | ? |
| tất cả | | 12 | | ? |

Rồi chia tổng cho 4. Sau cùng, cộng thêm số ATP được làm ra mà không cần chuỗi: 2 trong đường phân và 2 trong chu trình, ở đó GTP được tính như ATP. Với dấu hỏi ở hàng đầu, hãy thử 10 trước, rồi thử 6.
:::

Vì sao phải thử hai giá trị? NADH làm ra trong bào tương không qua được màng trong. Electron của nó phải được trao lại, và Mục 5 cho thấy hai cách. Một cách giao electron dưới dạng NADH trong chất nền, đáng giá 10 proton. Cách kia giao chúng cho ubiquinone, như FADH₂ làm, đáng giá 6. Vì vậy bảng này có hai đáp số.

::: proposition prop:m2-07-thirty-or-thirty-two (Ba mươi hay ba mươi hai)
Giả sử electron của mỗi NADH trong chất nền chuyển 10 proton ra ngoài, electron của mỗi FADH₂ chuyển 6, và cứ mỗi ATP có 4 proton trở vào. Giả sử không proton nào bị rò và proton không trả cho việc gì khác. Hãy đốt một glucose với 8 NADH và 2 FADH₂ được nạp trong chất nền, 2 NADH được nạp trong bào tương, và 4 ATP được làm ra mà không cần chuỗi.

Khi ấy glucose cho 32 ATP nếu electron từ bào tương đi vào dưới dạng NADH, và 30 ATP nếu chúng đi vào dưới dạng FADH₂.
:::

::: proof
Hãy đếm số proton đi ra. Các chất mang được nạp trong chất nền cho cùng một tổng ở cả hai trường hợp:
$$8 \times 10 + 2 \times 6 = 92.$$
Hai NADH của bào tương thêm mỗi chất 10 proton ở trường hợp thứ nhất và 6 ở trường hợp thứ hai:
$$92 + 2 \times 10 = 112, \qquad 92 + 2 \times 6 = 104.$$
Không proton nào bị rò và không proton nào dùng vào việc khác, nên tất cả trở vào qua việc làm ra ATP, 4 proton cho mỗi ATP. Từ đó
$$\frac{112}{4} = 28, \qquad \frac{104}{4} = 26.$$
Bốn ATP được làm ra mà không cần chuỗi. Vậy các tổng là $28 + 4 = 32$ và $26 + 4 = 30$.
:::

Một chứng minh như thế kiểm tra phép đếm chứ không kiểm tra tế bào. Việc ti thể chuyển 10 proton là điều biết được từ phòng thí nghiệm, với độ bất định của phòng thí nghiệm.

::: simulation sim:m2-07-yield (Một glucose cho bao nhiêu ATP?) {sim=yield}
Chương trình `yield` đếm proton. Chuỗi hô hấp chuyển 10 proton cho một NADH và 6 cho một FADH₂. Với 4 proton cho một ATP, hai chất mang này cho 2,5 và 1,5 ATP. Khi ấy một glucose cho 32 ATP với con thoi malate-aspartate và 30 với con thoi glycerol 3-phosphate. Hai số nguyên cũ, 3 và 2, cho 38 và 36. Chương trình còn đếm từ cái vòng của ATP synthase, vốn có 8 phần ở bò [@watt2010]. Một lượt quay trọn đưa 8 proton qua và tạo ra 3 ATP, và mỗi ATP tốn thêm 1 proton cho việc vận chuyển. Như vậy là 8/3 + 1 = 3,67 proton cho một ATP, chứ không phải 4. Khi ấy sản lượng là 34,55 hoặc 32,36 ATP. Chương trình in cả hai kết quả và không chọn bên nào, vì các số 10, 6 và 1 cũng là mô hình. Nó ghi các bảng vào `sims/M2/yield/out/`.

*Điều nó bỏ qua.* Những con số này là mức cao nhất mà phép đếm cho phép. Trong tế bào, gradient còn làm những việc khác, như đưa phosphate và pyruvate vào chất nền. Một phần glucose được dùng để xây dựng và không cho ATP theo cách này.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./M2/yield -leak 0.2`. Bây giờ một phần năm số proton quay về mà không tạo ra ATP. Số 32 giảm xuống 26,4 và số 30 giảm xuống 24,8, tức là giảm chưa đến một phần năm. Sự rò không chạm tới những ATP nào? Sau đó hãy chạy với `-ring 9`. Khi vòng có thêm một phần, một ATP tốn 4 proton, và hai cách đếm khớp nhau.
:::

## Số 38 từ đâu ra

Hãy lấy vẫn mười hai chất mang ấy và các số nguyên cũ, 3 ATP cho NADH và 2 cho FADH₂:

$$ 10 \times 3 + 2 \times 2 + 4 = 38. $$

Khi electron của bào tương đi vào ở chỗ thấp hơn thì bớt đi hai, và ta có 36. Ba bậc cao của cầu thang trông như ba nơi làm ra ATP, và một giá trị đo được dưới 3 thì được đọc là 3, vì một phân số không có nghĩa gì [@hinkle2005]. Với kho proton của Mitchell, phân số trở thành điều có thể, và các phép đo tốt hơn vẫn nằm dưới 3. Từ khoảng năm 1990, sách đổi con số của mình thành 30 tới 32 [@call2026].

::: compare cmp:m2-07-three-counts (Cùng một glucose, đếm ba lần)
| | Sách cũ | Số proton tròn | Vòng tám |
| --- | --- | --- | --- |
| ATP cho một NADH trong chất nền | 3 | 2,5 | 2,7 |
| ATP cho một FADH₂ | 2 | 1,5 | 1,6 |
| ATP làm ra không cần chuỗi | 4 | 4 | 4 |
| ATP cho một glucose, lối vào cao | 38 | 32 | 34,5 |
| ATP cho một glucose, lối vào thấp | 36 | 30 | 32,4 |
:::

## Vì sao nó chưa bao giờ là số nguyên

Cột cuối là gì? Năm 2010 nhóm của John Walker xem xét ATP synthase từ tim bò, và thấy rằng tám proton là đủ cho ba ATP [@watt2010]. Tức là $8/3 \approx 2.67$ proton cho một ATP. Cộng thêm một proton cho việc vận chuyển phosphate và ADP, bạn được khoảng 3,67.

::: example ex:m2-07-ring-of-eight (Phép đếm với vòng tám)
Dùng $11/3 \approx 3.67$ proton cho mỗi ATP thay cho 4.

*Lối vào cao.* $112 \times 3/11 \approx 30.5$, cùng với 4 ATP kia là 34,5.

*Lối vào thấp.* $104 \times 3/11 \approx 28.4$, cùng với 4 ATP kia là 32,4.

*Nhìn lại.* Phép đếm đổi đi khoảng hai ATP, mà không tế bào nào thay đổi cả.
:::

Vậy sao phần lớn sách vẫn giữ 30 tới 32? Có thêm ba lý do khiến một tế bào sống được ít hơn phép đếm.

*Màng bị rò.* Một số proton tìm được đường trở vào mà không qua synthase. Ở tế bào gan chuột cống lúc nghỉ, khoảng một phần tư lượng oxygen được dùng để bù cho chỗ rò này [@call2026]. Tính cả phần rò, những tế bào ấy chỉ làm được khoảng 1,3 ATP cho mỗi nguyên tử oxygen [@brand1993].

*Proton trả cho những việc khác.* Pyruvate và calcium đi vào chất nền cũng nhờ rút từ kho ấy.

*Electron rời khỏi hàng.* Một tế bào đang lớn lấy carbon và electron ra để xây dựng.

Vì vậy hãy nói "khoảng 30", hoặc nói "30 hay 32, nếu 10, 6 và 4 là đúng và không có gì bị rò".

Bao nhiêu năng lượng được giữ lại? $30 \times 30.5 = 915$ kilôjun trên một mol glucose, trong 2 840, là khoảng 32 phần trăm ở điều kiện chuẩn [@nelson2021]. Trong tế bào, một mol ATP đáng giá 50 kilôjun hoặc hơn (Chương 2, ATP chi trả cho công việc), và khi ấy $30 \times 50 = 1500$ là khoảng một nửa.
