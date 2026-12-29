---
title: Ribonuclease gấp trở lại
source: content/M1-proteins-and-enzymes/06-the-sequence-holds-the-fold/02-ribonuclease-folds-again.md
source_hash: "d1bde606"
translator: agent:m1-ch06
reviewed_by: ""
---

Vào thập niên 1940 một công ty thịt, Armour, đã giúp khoa học một việc tốt. Họ tinh sạch một kilôgam của một enzyme duy nhất từ tuyến tụy gia súc, và bán mẫu với giá thấp cho bất cứ ai muốn nghiên cứu nó [@wikirnase]. Enzyme ấy là ribonuclease A. Trong ruột bò nó cắt RNA của thức ăn. Nó chỉ có 124 amino acid, khối lượng mol khoảng \qty{13700}{g/mol}, và chịu nhiệt khá tốt. Việc của nó dễ đo: cho nó RNA và xem RNA rã ra nhanh thế nào. @fig:m1-06-ribonuclease cho thấy hình dạng của nó.

::: figure fig:m1-06-ribonuclease {fig=m1-06-ribonuclease width=1 alt="Trái: hình vẽ dạng dải băng của ribonuclease A với ba xoắn và một phiến cong gồm nhiều sợi, cùng bốn thanh ngắn nối các phần của chuỗi. Hai đầu chuỗi ghi N và C. Phải: cùng chuỗi ấy là một đường thẳng đứng từ 1 tới 124. Bốn cung nối các số 26 với 84, 40 với 95, 58 với 110, và 65 với 72."}
Ribonuclease A của bò. Trái: hình vẽ từ toạ độ của mục 7RSA trong Ngân hàng Dữ liệu Protein [@wlodawer1988]. Bốn thanh là các cầu sulfur của nó. Phải: cùng chuỗi ấy được kéo thẳng. Mỗi cung nối hai mắt xích mà một cây cầu buộc vào nhau.
:::

## Bốn cây cầu sulfur

Bốn thanh trong hình là liên kết cộng hoá trị, và chúng không chạy dọc theo chuỗi mà bắc ngang qua nó. Chúng đến từ amino acid cysteine, có mạch bên kết thúc bằng một [[thiol-group|nhóm thiol]], $\mathrm{-SH}$.

Khi hai nhóm như thế nằm cạnh nhau, một chất oxi hoá như oxygen của không khí có thể lấy hai nguyên tử hydrogen đi. Khi đó hai nguyên tử sulfur nối với nhau:

$$ \mathrm{R{-}SH} + \mathrm{HS{-}R'} \rightarrow \mathrm{R{-}S{-}S{-}R'} + 2\,\mathrm{H^+} + 2\,e^-. $$

Đây là một [[redox-reaction|phản ứng oxi hoá - khử]]: sulfur mất electron, và một chất khác phải nhận chúng. Một thiol nhỏ dùng dư chạy phản ứng theo chiều ngược và cắt cây cầu.

::: definition def:m1-06-disulfide-bond (Liên kết disulfide) {lean="none: a term of chemistry"}
**Liên kết disulfide** là một liên kết cộng hoá trị giữa hai nguyên tử sulfur, mỗi nguyên tử thuộc mạch bên của một cysteine. Nó buộc hai chỗ của một chuỗi vào nhau, hoặc hai chuỗi vào nhau. Người ta cũng gọi nó là cầu disulfide.
:::

Ribonuclease có tám cysteine và bốn cây cầu. Chúng có thể bắt cặp theo bao nhiêu cách? Cysteine thứ nhất chọn được 7 bạn. Cysteine kế tiếp còn tự do có 5, cysteine sau nữa có 3, và hai cái cuối không còn gì để chọn. Như vậy là $7 \times 5 \times 3 \times 1 = 105$ cách. Trong protein tự nhiên chỉ thấy một trong 105 cách ấy: 26 với 84, 40 với 95, 58 với 110, và 65 với 72 [@uniprotrnas1]. **Ai lo việc bắt cặp?**

## Mở nó ra, rồi để nó khép lại

Christian Anfinsen và cộng sự ở Viện Y tế Quốc gia Hoa Kì, tại Bethesda, đã hỏi chính cái chuỗi. @fig:m1-06-anfinsen-strip cho thấy bốn trạng thái đáng chú ý.

::: figure fig:m1-06-anfinsen-strip {fig=m1-06-anfinsen-strip width=1 alt="Bốn khung. Khung a: chuỗi ribonuclease theo đường gấp của nó với bốn cây cầu, ghi 100 phần trăm. Khung b: chuỗi là một sợi mở với tám chấm và không có cầu, ghi 0 phần trăm. Khung c: đường gấp với đúng bốn cây cầu như ở khung a, ghi khoảng 95 phần trăm. Khung d: một sợi rối với bốn cây cầu ở những chỗ khác với khung a, ghi khoảng 1 phần trăm."}
Chuỗi của ribonuclease ở bốn trạng thái, cùng hoạt tính enzyme của nó. Đường gấp ở (a) và (c) được vẽ từ mục 7RSA. Các sợi ở (b) và (d) được vẽ tự do. Chấm là cysteine, thanh là cầu nối.
:::

::: evidence ev:m1-06-anfinsen (Chuỗi có tự tìm được hình dạng mà không cần giúp không?)
*Câu hỏi.* Để lấy hình dạng tự nhiên, một protein có cần một cái khuôn hay một phần của tế bào không, hay chỉ chuỗi là đủ?

*Phương pháp.* Anfinsen và cộng sự cho ribonuclease vào urea đậm đặc, thứ làm nếp gấp lỏng ra, cùng với một thiol nhỏ, thứ cắt bốn cây cầu. Enzyme mất hết hoạt tính, và chuỗi của nó cư xử như một sợi lỏng. Rồi họ lấy cả urea lẫn thiol đi và để oxygen của không khí khép các cây cầu lại [@anfinsen1961; @anfinsen1973]. Một ống thứ hai được tiếp xúc với không khí trong khi urea vẫn còn đó [@haber1962].

*Đối chứng.* Có hai đối chứng. Ribonuclease chưa từng bị mở cho giá trị 100 phần trăm. Ống khép cầu trong urea có cùng chuỗi ấy, cùng tám cysteine và cùng không khí, nhưng nếp gấp của nó bị giữ ở trạng thái lỏng.

*Kết quả.* Khi không có urea, các chuỗi gấp lại trong khoảng 20 giờ, và khoảng 95 phần trăm của sự thay đổi được đảo ngược, theo nhiều phép đo: hoạt tính, cách protein làm quay ánh sáng phân cực, và những phép khác. Trong urea các cây cầu cũng khép, nhưng gần như ngẫu nhiên, và sản phẩm có khoảng 1 phần trăm hoạt tính [@mullane2020].

*Loại trừ.* Một cái khuôn, vì chẳng có khuôn nào ở đó. Nó cũng loại trừ việc các cây cầu chọn nếp gấp. Khi các lực yếu bị urea tắt đi, các cây cầu khép ở những chỗ sai. Các lực yếu chọn trước, và các cây cầu cài chặt điều đã được chọn.

*Còn bỏ ngỏ.* Enzyme này đã từng gấp một lần, trong con bò. Có thể nào một phần nhỏ của chuỗi vẫn giữ hình dạng và làm hạt mầm không?
:::

Hãy so 1 phần trăm ấy với 105 cách. Nhờ may rủi, cứ 105 chuỗi thì một chuỗi đúng. Đó là 0,95 phần trăm.

Rồi họ làm thêm một việc. Họ lấy protein bị nối lộn xộn từ urea ra, với những cây cầu sai của nó, cho vào nước sạch và thêm một *lượng vết* thiol. Một lượng vết không cắt được mọi cây cầu. Nó mở một cái ở đây, một cái ở kia, và để chúng khép lại. Theo thời gian các cây cầu sai được đổi lấy cây cầu đúng, và protein lộn xộn trở lại thành ribonuclease có hoạt tính [@haber1962]. Mỗi lần một cây cầu mở, chuỗi có thể chuyển sang một hình dạng có [[gibbs-free-energy|năng lượng tự do]] thấp hơn, và nó ở lại lâu nhất trong hình dạng thấp nhất.

## Chuỗi làm bằng tay

Còn một nỗi ngờ để ngỏ: hạt mầm. Nó sụp đổ vào năm 1969. Bernd Gutte và Robert Merrifield dựng chuỗi 124 amino acid từ mắt xích đầu tới mắt xích cuối bằng hoá học, không cần con bò nào [@gutte1969]. Chuỗi ấy chưa từng ở trong một tế bào. Nó khép các cây cầu của mình và cắt RNA. Sản phẩm đầu tiên còn bẩn. Hai năm sau, một mẻ sạch hơn có 78 phần trăm hoạt tính của enzyme từ gia súc [@gutte1971].

::: principle prin:m1-06-sequence-fold (Trình tự nắm giữ nếp gấp) {scope="protein nhỏ trong dung dịch loãng, ở nhiệt độ, pH và lượng muối gần giống nơi chúng làm việc; hình dạng đã gấp được coi là trạng thái có năng lượng tự do thấp nhất" evidence=ev:m1-06-anfinsen}
Hình dạng tự nhiên của một protein nhỏ do trình tự amino acid của nó quyết định, cùng với nước, muối và nhiệt độ quanh nó. Không cần khuôn nào.
:::

Vì công trình này Anfinsen nhận một nửa giải Nobel Hoá học năm 1972. Nửa kia thuộc về Stanford Moore và William Stein, vì công trình của họ trên cùng enzyme ấy [@anfinsenbiography].

## Nguyên lí này dừng ở đâu

- *Có protein bị cắt sau khi đã gấp.* Insulin được làm ra dưới dạng một chuỗi dài hơn. Nó gấp và khép các cây cầu, rồi một đoạn ở giữa bị cắt bỏ. Hai chuỗi còn lại không mang trọn trình tự ban đầu [@nelson2021].
- *Có chuỗi cần hàng xóm tránh xa.* Các chuỗi của quả trứng có trình tự của chúng, và chúng không gấp lại, vì chúng gặp nhau trước đã.
- *Có trình tự không có một hình dạng duy nhất.* Nhiều protein trong tế bào chúng ta có những đoạn dài luôn lỏng lẻo trong nước, và một số đoạn chỉ gấp khi gặp bạn ghép [@wright2015b].
- *Có trình tự có hai hình dạng.* Ở một vài protein đã biết, cùng một chuỗi chuyển qua lại giữa hai nếp gấp khác nhau, và nhiệt độ là một trong những thứ làm nó chuyển [@liwang2025].

Trong mỗi trường hợp, trình tự vẫn định đoạt chuỗi lấy những hình dạng nào trong những điều kiện nào.

::: check chk:m1-06-what-if-template
Giả sử một protein chỉ gấp được trên một cái khuôn trong tế bào. Anfinsen sẽ đo được gì trong ống ở khung (c)?
:::

::: check chk:m1-06-trace-of-thiol
Vì sao họ chỉ thêm một lượng vết thiol vào protein bị nối lộn xộn? Điều gì sẽ xảy ra nếu không thêm chút nào, và nếu thêm thật nhiều?
:::

::: check chk:m1-06-urea-control
Một học sinh nói: "Ống có urea và không khí chỉ cho thấy rằng urea phá hỏng enzyme." Quan sát nào chống lại lời này?
:::
