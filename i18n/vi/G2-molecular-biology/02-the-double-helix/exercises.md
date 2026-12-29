---
title: Bài tập
source: content/G2-molecular-biology/02-the-double-helix/exercises.md
source_hash: "db8b7a22"
translator: agent:g2-ch02
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ.

::: exercise exr:g2-02-one-number-more {level=1 kind=computation}
Trong DNA của một con vật, 22 phần trăm số base là G.

1. Hãy cho tỉ lệ của C, A và T.
2. Tỉ lệ GC của nó là bao nhiêu?
3. Có bao nhiêu cặp là G-C trong một mẩu 5 000 cặp?
:::

::: exercise exr:g2-02-three-tubes {level=1 kind=context}
Ba ống đựng nucleic acid với những lượng sau, tính bằng phần trăm, sai số là 1.

| Ống | A | T | G | C |
| --- | --- | --- | --- | --- |
| 1 | 30 | 30 | 20 | 20 |
| 2 | 25 | 25 | 25 | 25 |
| 3 | 33 | 25 | 24 | 18 |

1. Ống nào không thể chứa DNA hai mạch?
2. Một người bạn nói rằng ống 2 ủng hộ ý tưởng về một nhóm bốn base lặp lại. Điều này có đúng không?
3. Từ ống 1 có chắc chắn rằng DNA của nó có hai mạch không?
:::

::: exercise exr:g2-02-dry-fibre {level=1 kind=computation}
Trong không khí khô hơn, sợi chuyển sang dạng A. Bước xoắn của nó là \qty{2.8}{nm}, với 11 cặp trong một vòng [@franklin1953].

1. Bậc cao bao nhiêu dọc theo trục, và một cặp xoay bao nhiêu độ so với cặp bên dưới?
2. Một sợi ở dạng B dài \qty{10.0}{cm}. Sau khi khô nó dài bao nhiêu?
:::

::: exercise exr:g2-02-write-partners {level=1 kind=computation}
Hãy viết mạch bạn ghép từ 5' đến 3'. Mạch nào là bạn ghép của chính nó?

1. 5'-ATGGCACGT-3'
2. 5'-CCGTTAAG-3'
3. 5'-TGCGCA-3'
:::

::: exercise exr:g2-02-a-third-bond-for-a {level=2 kind=context}
2-Aminoadenine là adenine có thêm một nhóm amino. Mép của nó đọc là: cho, nhận, cho.

1. Nó bắt cặp với base nào trong bốn base, và với bao nhiêu liên kết hydrogen?
2. Trong một mẩu DNA mỗi A được thay bằng nó. Bạn chờ đợi gì ở nhiệt độ nóng chảy?
3. Bây giờ một protein sẽ thấy gì trong rãnh nhỏ của một cặp như thế?
:::

::: exercise exr:g2-02-count-the-lines {level=2 kind=derivation}
Hai chuỗi như nhau nằm trên một trục, và chuỗi thứ hai được dời lên một phần $f$ của bước xoắn. Trên dòng $m$, độ mạnh của các vết khi ấy được nhân với $\cos^2(\pi m f)$, so với hai chuỗi không bị dời.

1. Hãy chứng tỏ rằng dòng 4 biến mất khi $f = 3/8$.
2. Tính thừa số cho các dòng 1, 2, 3 và 5.
3. Với dòng nào khác cho đến 12 thì thừa số bằng không?
4. Bằng cách này có phân biệt được $f = 3/8$ với $f = 5/8$ không?
:::

::: exercise exr:g2-02-two-chains-or-three {level=2 kind=estimation}
Hãy coi DNA trong một sợi ướt là một đống hình trụ có bán kính \qty{1.0}{nm}. Một sợi có khối lượng riêng khoảng 1,6 gam trong một xentimét khối. Một nucleotide cùng với natri của nó có khối lượng mol khoảng 331 gam trong một mol.

1. Tính thể tích của một vòng cao \qty{3.4}{nm}, và khối lượng mol của một hình trụ như thế.
2. Đó sẽ là bao nhiêu nucleotide, nếu hình trụ không chứa gì ngoài DNA?
3. Có bao nhiêu nucleotide trong một vòng với hai chuỗi, và với ba chuỗi?
4. Bạn phải biết thêm điều gì để quyết định giữa hai khả năng?
:::

::: exercise exr:g2-02-uneven-steps {level=2 kind=data data=b-dna-dodecamer}
Mười một bậc của tinh thể 1BNA: mỗi cặp xoay bao xa so với cặp trước, và nằm cao hơn bao nhiêu.

| Bậc | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Góc xoay (độ) | 39,4 | 38,0 | 27,6 | 36,4 | 37,3 | 32,1 | 35,8 | 40,7 | 30,3 | 40,1 | 36,6 |
| Độ cao (nm) | 0,298 | 0,289 | 0,407 | 0,306 | 0,335 | 0,326 | 0,335 | 0,302 | 0,407 | 0,297 | 0,377 |

1. Tính góc xoay trung bình và số cặp trong một vòng.
2. Tính độ cao trung bình.
3. Vẽ góc xoay theo độ cao thành mười một chấm. Bạn thấy gì?
4. @sec:grooves-that-proteins-can-read cho 10,1 cặp trong một vòng. Vì sao hai cách tính ngay thẳng có thể khác nhau?
:::

::: exercise exr:g2-02-their-own-partners {level=2 kind=derivation}
Một số trình tự là bạn ghép của chính mình.

1. Hãy chứng tỏ rằng không trình tự nào có số base lẻ làm được điều này.
2. Hãy chứng tỏ rằng có $4^{n/2}$ trình tự như thế cho mỗi độ dài chẵn $n$.
3. Có bao nhiêu trình tự như thế dài 6? Trong một văn bản ngẫu nhiên, bao nhiêu phần của mọi vị trí là chỗ bắt đầu của một trình tự như thế?
:::

::: exercise exr:g2-02-five-pairs-of-a-and-t {level=2 kind=computation}
Một phân tử phẳng và cong vừa vào rãnh nhỏ trên năm cặp, nếu mỗi cặp là A-T hoặc T-A. Nó không phân biệt được hai loại ấy.

1. Nó chấp nhận bao nhiêu trong các trình tự năm cặp, và đó là tỉ lệ bao nhiêu?
2. Trong một hệ gene ngẫu nhiên $4.6 \times 10^6$ cặp ta chờ đợi bao nhiêu chỗ?
3. Vì sao một protein trong rãnh lớn có thể kén chọn hơn?
:::

::: exercise exr:g2-02-read-a-curve {level=2 kind=data}
Một DNA tưởng tượng được hâm nóng trong dung dịch chung của @ex:g2-02-melting-temperature.

| Nhiệt độ (°C) | 80 | 82 | 84 | 86 | 88 | 90 | 92 | 94 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Độ hấp thụ | 1,00 | 1,01 | 1,05 | 1,14 | 1,26 | 1,35 | 1,39 | 1,40 |

1. Tìm nhiệt độ nóng chảy.
2. Tỉ lệ GC của nó là bao nhiêu?
3. Mức tăng của một DNA thứ hai trải ra trên 20 độ. Điều này có thể cho bạn biết gì?
:::

::: exercise exr:g2-02-less-and-less-salt {level=2 kind=estimation}
DNA của *E. coli* nóng chảy ở \qty{70.5}{°C}, \qty{87.3}{°C} và \qty{98.8}{°C} với 0,01, 0,10 và 1,0 mol potassium chloride trong một lít [@marmur1962].

1. Mỗi lần nhân mười thêm vào bao nhiêu độ?
2. Hãy ước lượng nhiệt độ nóng chảy với 0,001 mol trong một lít.
3. Một sinh viên giữ DNA trong nước tinh khiết ở một căn phòng ấm. Điều gì có thể xảy ra?
:::

::: exercise exr:g2-02-a-ring-with-too-few-turns {level=2 kind=computation}
Một vòng DNA kín có 5 200 cặp. Cả hai mạch đều là vòng liền, và mạch này quấn quanh mạch kia.

1. Trong nước, với 10,4 cặp cho một vòng xoắn, nó có bao nhiêu vòng xoắn?
2. Trong một dung dịch khác, chuỗi xoắn ưa 10,0 cặp cho một vòng xoắn. Nó muốn có bao nhiêu vòng xoắn?
3. Vì sao cái vòng kín không đổi được số vòng xoắn của mình? Thay vào đó nó làm được gì?
:::

::: exercise exr:g2-02-address-on-two-strands {level=2 kind=derivation}
Một hệ gene có $G$ cặp, và một trình tự $n$ base có thể đứng trên bất kì mạch nào trong hai mạch.

1. Hãy chứng tỏ rằng một trình tự cho trước được kì vọng khoảng $2G/4^n$ lần trong một văn bản ngẫu nhiên.
2. Tìm $n$ nhỏ nhất để con số này nhỏ hơn 1, cho người và cho *Escherichia coli*.
3. Một địa chỉ phải dài hơn bao nhiêu, nếu hệ gene lớn gấp 4 lần?
:::

::: exercise exr:g2-02-two-species-in-a-tube {level=3 kind=context}
Bạn có DNA tinh khiết của hai loài chim. Bạn có thể đun nóng, làm nguội và đo độ hấp thụ, và bạn có thể đánh dấu một DNA bằng một nhãn.

1. Hãy lập kế hoạch cho một thí nghiệm cho thấy các mạch của hai loài có bắt cặp với nhau không.
2. Bạn chờ đợi gì ở nhiệt độ nóng chảy của một chuỗi xoắn có một mạch từ mỗi loài?
3. Hãy nêu hai đối chứng.
4. Bạn dùng kết quả ấy thế nào để nói con nào trong ba loài chim là họ hàng gần nhất của nhau?
:::
