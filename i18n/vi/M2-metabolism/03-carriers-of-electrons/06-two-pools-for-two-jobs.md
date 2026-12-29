---
title: Hai kho cho hai công việc
source: content/M2-metabolism/03-carriers-of-electrons/06-two-pools-for-two-jobs.md
source_hash: "453ffbf6"
translator: agent:m2-ch03
reviewed_by: ""
---

$\mathrm{NAD^+}$ nhận electron từ thức ăn. Cho công việc ấy, nó nên phần lớn rỗng. Nhưng một tế bào còn xây dựng. Muốn làm ra một chất béo từ những mẩu nhỏ, nó phải đưa electron *vào* carbon. Cho công việc ấy, một chất mang nên phần lớn đầy. Cùng một kho không thể vừa phần lớn rỗng vừa phần lớn đầy. Vậy nên có hai kho, với hai phân tử.

## Một phosphate làm nên khác biệt

::: definition def:m2-03-nadph (NADPH) {lean="none: a term of biochemistry, not a statement of mathematics"}
**NADPH** là NADH có thêm một nhóm phosphate, trên carbon 2 của đường nằm cạnh adenine. Dạng rỗng của nó là $\mathrm{NADP^+}$. Nó nhận và cho một hydride ở cùng chỗ như NAD.
:::

Một enzyme tên là NAD kinase gắn phosphate này vào, và lấy nó từ ATP. Người ta không biết cách nào khác để làm ra NADP, vậy mọi NADP đều bắt đầu là một NAD [@lu2025].

@fig:m2-03-two-pools cho thấy phosphate nằm ở đâu. Nó ở xa cái vòng chở hydride, tận đầu kia của phân tử. Cái vòng không cảm thấy nó. Thế chuẩn của hai cặp bằng nhau, $-0.32$ vôn (@fig:m2-03-ladder).

::: figure fig:m2-03-two-pools {fig=m2-03-two-pools width=1 alt="Ở trên: NADPH từ đầu này tới đầu kia: cái vòng có một hydrogen màu đỏ, một đường, hai phosphate, một đường thứ hai có thêm một phosphate được đánh dấu, và adenine. Ở dưới: tỉ số rỗng trên đầy trên một trục logarit. NAD đứng ở 725; một thanh cho NADP đi từ 0,001 đến 0,015."}
(a) NADPH từ đầu này tới đầu kia. Hydride đi ở một đầu, trên carbon 4. Phosphate thêm vào, được đánh dấu, nằm ở đầu kia. (b) Rỗng so với đầy trong dịch tế bào gan chuột cống. NAD được giữ phần lớn rỗng, NADP phần lớn đầy. Thanh của NADP cho thấy khoảng giá trị đo được. Số liệu từ [@williamson1967; @veech1969].
:::

Vậy vì sao phosphate ấy quan trọng? Nó là một cái nhãn. Một enzyme không chỉ giữ cái vòng. Nó giữ cả phân tử, và túi của nó cũng có chỗ cho đầu này. Nếu ở chỗ ấy có các mạch bên mang điện dương, phosphate với các điện tích âm của nó vừa khớp, và enzyme làm việc với NADP. Nếu ở đó có một mạch bên mang điện âm, phosphate bị đẩy ra, và enzyme làm việc với NAD. Trong các enzyme dùng NAD, một vị trí ở đầu này của túi thường mang một amino acid tích điện âm [@griffin2011].

Phép thử cho một ý như thế là thay đổi cái túi.

::: evidence ev:m2-03-scrutton (Có thể biến một enzyme của NADP thành một enzyme của NAD không?)
*Câu hỏi.* Có phải vài mạch bên quyết định một enzyme dùng chất mang nào trong hai chất?

*Phương pháp.* Nigel Scrutton, Alan Berry và Richard Perham lấy glutathione reductase của vi khuẩn *Escherichia coli*, enzyme làm việc với NADPH. Nhờ các mô hình máy tính, họ chọn ra một bộ mạch bên trong túi dành cho NADP. Rồi họ sửa gene và thay các amino acid ấy, hết nhóm này đến nhóm khác [@scrutton1990].

*Đối chứng.* Enzyme tự nhiên, thứ ưa chất mang có phosphate. Cơ chất kia của enzyme, glutathione dạng oxi hoá, dùng để kiểm tra rằng phần còn lại của protein không bị hỏng.

*Kết quả.* Enzyme đã sửa ưa NAD rõ rệt. Cách nó chọn cơ chất kia vẫn như trước.

*Loại trừ.* Nó loại trừ ý cho rằng cần cả nếp gấp mới phân biệt được hai chất mang. Vài chỗ trong túi mang sự khác biệt ấy.

*Còn bỏ ngỏ.* Các quy tắc đúng cho enzyme này không đúng cho mọi enzyme. Những họ khác đọc cái nhãn bằng những mạch bên khác [@griffin2011].
:::

::: check chk:m2-03-label-reader
Bạn tìm thấy một enzyme mới. Túi của nó có hai arginine, những mạch bên mang điện dương, sát chỗ mà carbon 2 của đường cạnh adenine sẽ nằm. Bạn chờ đợi chất mang nào? Bạn sẽ thử điều đó trong ống nghiệm ra sao, với ánh sáng 340 nanômét?
:::

## Hai kho cách nhau bao xa?

Hai năm sau bài báo về NAD, phòng thí nghiệm của Krebs làm cùng việc ấy cho NADP. Robert Veech, Leonard Eggleston và Krebs dùng hai enzyme của gan làm việc với $\mathrm{NADP^+}$, và đo các bạn phản ứng khác của chúng trong gan đông lạnh. Tỉ số giữa $\mathrm{NADP^+}$ tự do và NADPH tự do nằm giữa 0,001 và 0,015. Họ viết rằng con số này thấp hơn khoảng 100 000 lần so với tỉ số của NAD trong cùng dịch tế bào ấy [@veech1969].

::: example ex:m2-03-gap-between-pools (Khoảng cách tính bằng vôn và bằng kilôjun)
*NADP.* Hãy lấy tỉ số 0,01, nằm trong khoảng mà họ tìm được. $\ln 0.01 = -4.61$. Ở 38 °C, $E' = -0.32 - 0.0134 \times 4.61 = -0.38$ vôn.

*NAD.* Từ @ex:m2-03-potential-in-liver, nó là $-0.23$ vôn.

*Khoảng cách.* 0,15 vôn giữa hai phân tử có cùng thế chuẩn, tan trong cùng một giọt.

*Tính bằng kilôjun.* $2F \times 0.15$ vôn là 29 kilôjun cho mỗi mol cặp electron. Đó là phần tế bào được lợi khi nó xây dựng bằng NADPH chứ không bằng NADH.
:::

Khoảng cách ấy sẽ biến mất nếu có một enzyme tự do chuyển hydride từ kho này sang kho kia. Trong dịch tế bào, cái nhãn giữ hai kho tách nhau. Một số bạn phản ứng, như pyruvate, vẫn phản ứng với cả hai, qua những enzyme khác nhau. Con đường làm đầy phần lớn kho thứ hai nằm ở Chương 10, Con đường khác của glucose; chương ấy cũng nói NADPH được dùng làm gì.

Đây có phải là thói quen riêng của gan chuột không? Không. Trong *Escherichia coli* lớn lên nhờ glucose, Bryson Bennett và các cộng sự đo lượng tổng của cả bốn chất [@bennett2009].

| Chất mang | Lượng, mmol/L |
| --- | --- |
| $\mathrm{NAD^+}$ | 2,6 |
| NADH | 0,083 |
| $\mathrm{NADP^+}$ | 0,0021 |
| NADPH | 0,12 |

NAD rỗng khoảng 31 trên 1. NADP đầy 57 trên 1. Vậy vi khuẩn cũng giữ hai kho tách nhau. Đây là các lượng tổng, gồm cả phần bị giữ và phần tự do, nên không thể so từng con số với chuột.
