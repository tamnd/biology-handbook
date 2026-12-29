---
title: Bài tập
source: content/G2-molecular-biology/10-gene-control-in-bacteria/exercises.md
source_hash: "be6868b3"
translator: agent:g2-ch10
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ.

::: exercise exr:g2-10-four-meals {level=1 kind=context}
Một *E. coli* bình thường đã lớn nhiều giờ trong mỗi bình sau. Với mỗi bình, hãy nói protein ức chế có ngồi trên operator không, CAP có giữ AMP vòng của nó không, và bạn chờ đợi bao nhiêu LacZ: nhiều, ít hay hầu như không có.

1. Chỉ có glucose.
2. Chỉ có lactose.
3. Glucose cùng IPTG.
4. Chỉ có glycerol. (Nó làm tăng AMP vòng.)
:::

::: exercise exr:g2-10-where-is-the-pause {level=1 kind=computation}
Một bình chứa \qty{0.8}{g/L} glucose và \qty{1.2}{g/L} lactose. Mỗi gam trong một lít cho mật độ quang 1,2. (Các con số đặt ra.)

1. Bạn chờ đợi quãng ngừng ở mật độ quang nào?
2. Sinh trưởng kết thúc ở mật độ quang nào, nếu không có gì khác cạn?
3. Bạn thấy quãng ngừng ở 0,96, nhưng sinh trưởng kết thúc ở 1,6. Hãy nêu một nguyên nhân có thể.
:::

::: exercise exr:g2-10-lifetime-of-ten {level=1 kind=computation}
Một RNA thông tin có thời gian sống trung bình \qty{10}{min}. (Con số đặt ra.)

1. Thời gian bán huỷ của nó là bao nhiêu?
2. Các gene đóng. Phần nào của RNA thông tin còn lại sau ba thời gian bán huỷ, và đó là bao nhiêu phút?
3. Một người bạn viết "thời gian sống là 10 phút, nên sau 10 phút không còn gì". Thật ra còn lại phần nào?
:::

::: exercise exr:g2-10-name-the-mutant {level=1 kind=context}
Bốn thể đột biến của operon *lac* cư xử như sau trong các tế bào có một bản. Hãy gọi tên bộ phận có khả năng bị hỏng nhất.

1. LacZ, LacY và LacA được làm ra suốt. Một DNA thứ hai có *lacI* lành làm việc ấy dừng lại.
2. LacZ, LacY và LacA được làm ra suốt. Một DNA thứ hai có *lacI* lành không làm việc ấy dừng lại.
3. LacY và LacA được làm ra khi có IPTG, nhưng không có LacZ hoạt động.
4. Khi có IPTG và không có glucose, cả ba protein được làm ra, nhưng chưa tới một phần trăm lượng bình thường. AMP vòng bình thường.
:::

::: exercise exr:g2-10-how-dilute {level=1 kind=estimation}
Một tế bào *E. coli* có thể tích khoảng \qty{1}{µm^3}, tức \qty{1e-15}{L}. Nó có 8,8 protein ức chế của operon lac, mỗi cái bốn chuỗi.

1. Nồng độ của protein ức chế là bao nhiêu nanomol trong một lít?
2. Nồng độ của một operator duy nhất trong tế bào là bao nhiêu?
3. Protein ức chế giữ operator của nó với hằng số phân li thấp hơn nhiều so với một nanomol trong một lít. Bạn có chờ đợi operator thường xuyên trống không?
:::

::: exercise exr:g2-10-one-that-never-lets-go {level=2 kind=context}
Có một loại thể đột biến *lacI* thứ ba, $I^\mathrm{S}$. Protein ức chế của nó giữ operator tốt, nhưng cái túi cho chất cảm ứng bị hỏng. Hãy điền *bật* và *tắt* vào bảng. Không có glucose.

| DNA thứ nhất | DNA thứ hai | Không có chất cảm ứng | Có chất cảm ứng |
| --- | --- | --- | --- |
| $I^\mathrm{S}\,O^+\,Z^+$ | không có | ? | ? |
| $I^\mathrm{S}\,O^+\,Z^+$ | $I^+\,O^+\,Z^-$ | ? | ? |
| $I^\mathrm{S}\,O^\mathrm{c}\,Z^+$ | $I^+\,O^+\,Z^+$ | ? | ? |

$I^\mathrm{S}$ có trội so với $I^+$ không? Nó có đi được không?
:::

::: exercise exr:g2-10-run-three {level=2 kind=data}
Đây là ba cột của lần chạy thứ ba trong bài thực hành [@mostovenko2011]. GltB là một phần của một enzyme làm ra một amino acid.

| Phút | Mọi protein ($10^9$) | LacZ ($10^6$) | GltB ($10^6$) |
| --- | --- | --- | --- |
| -60 | 30,6 | 67 | 366 |
| -30 | 31,9 | 63 | 444 |
| 0 | 33,0 | 106 | 407 |
| 10 | 31,3 | 97 | 334 |
| 20 | 39,7 | 127 | 470 |
| 30 | 30,3 | 150 | 350 |
| 40 | 33,8 | 165 | 347 |
| 60 | 30,2 | 203 | 409 |

1. Tính phần của LacZ và của GltB trong mỗi hàng, theo phần nghìn.
2. Trung bình của ba hàng cuối gấp bao nhiêu lần trung bình của hai hàng đầu, với mỗi protein?
3. Bước lớn nhất của LacZ nằm giữa hai hàng nào? Điều này khớp với một quãng ngừng 20 đến 30 phút ra sao?
4. GltB cho bạn biết điều gì mà riêng LacZ thì không?
:::

::: exercise exr:g2-10-same-level-other-pace {level=2 kind=computation}
RNA thông tin A được làm ra 3,465 bản mỗi phút và có thời gian bán huỷ \qty{2}{min}. RNA thông tin B được làm ra 0,693 bản mỗi phút và có thời gian bán huỷ \qty{10}{min}. (Các con số đặt ra.) Cả hai gene mở ở thời điểm không.

1. Mức ổn định của mỗi loại là bao nhiêu?
2. Có bao nhiêu bản của mỗi loại sau \qty{2}{min}, và sau \qty{10}{min}?
3. Ở mức ổn định, tế bào làm ra bao nhiêu bản của mỗi loại trong một giờ? Tế bào mua được gì với phần tốn thêm?
:::

::: exercise exr:g2-10-perfect-operator {level=2 kind=data}
DNA trong tinh thể của Lewis và cộng sự có mạch này [@lewis1996]:

5'-GAATTGTGAGCGCTCACAATT-3'

1. Bỏ chữ G đầu tiên. Viết mạch kia của 20 chữ còn lại, bắt đầu từ đầu 5' của chính nó. Bạn thấy gì?
2. Nửa nào của operator tự nhiên, 5'-TGGAATTGTGAGCGGATAACAATT-3', đã được dùng hai lần để dựng nên nó?
3. Trong operator tự nhiên, nửa thứ hai khác nửa thứ nhất. Khác ở bao nhiêu trong mười chữ AATTGTGAGC?
:::

::: exercise exr:g2-10-time-to-ninety {level=2 kind=derivation}
Các gene mở ở thời điểm không, và chưa có RNA thông tin nào.

1. Dùng @prop:g2-10-steady-message để tìm thời gian tới khi RNA thông tin đạt 90 phần trăm mức ổn định của nó.
2. Chứng minh rằng thời gian này bằng khoảng 3,3 thời gian bán huỷ, dù tốc độ tổng hợp là bao nhiêu.
3. Một tế bào cần RNA thông tin đạt 90 phần trăm trong vòng \qty{5}{min}. Thời gian bán huỷ dài nhất mà nó có thể có là bao nhiêu?
:::

::: exercise exr:g2-10-inducer-pays {level=2 kind=data}
Dùng bảng của Kuhlman và cộng sự ở @sec:glucose-has-the-first-word.

1. Phần nào của hoạt tính cao nhất còn lại nếu một tế bào mất AMP vòng nhưng giữ chất cảm ứng? Và nếu nó mất chất cảm ứng nhưng giữ AMP vòng?
2. Một người bạn nói: "Một trong hai tín hiệu là đủ, vì mỗi tín hiệu đem lại hệ số hơn 200." Sai ở đâu?
:::

::: exercise exr:g2-10-starter-or-stopper {level=2 kind=context}
Ở một vi khuẩn khác, ba gene dùng loại đường X chỉ được đọc khi có X. Một gene *xreg* nằm cạnh chúng. Ở một thể đột biến không có *xreg*, ba gene ấy không bao giờ được đọc, có X hay không cũng vậy.

1. Sản phẩm của *xreg* giống protein ức chế của operon lac hơn hay giống CAP hơn?
2. Bạn chờ đợi gì ở một thể lưỡng bội từng phần có một *xreg* hỏng và một *xreg* lành?
3. Bạn chờ đợi gì từ một thay đổi phá hỏng chỗ trên DNA mà sản phẩm ấy gắn vào?
:::

::: exercise exr:g2-10-two-ways-to-get-lost {level=3 kind=derivation}
Một phân tử trong một tế bào đang lớn mất đi theo hai cách. Nó bị phá huỷ với hằng số $k$, và nó loãng đi do sinh trưởng, với $g = \ln 2/T$, trong đó $T$ là thời gian của một lần nhân đôi. Nó được làm ra với tốc độ không đổi $s$ trong mỗi thể tích tế bào.

1. Viết tốc độ thay đổi của số $m$ trong một thể tích tế bào, và tìm mức ổn định.
2. Chứng minh rằng thời gian bán huỷ trong tế bào đang lớn, $t_\mathrm{c}$, thoả $1/t_\mathrm{c} = 1/t_{1/2} + 1/T$.
3. Lấy $T$ bằng \qty{40}{min}. Tìm $t_\mathrm{c}$ cho một RNA thông tin có thời gian bán huỷ \qty{2}{min} và cho một protein không bao giờ bị phá huỷ.
4. Khi nào bạn được bỏ qua sinh trưởng, và khi nào được bỏ qua sự phân rã? Điều này nói gì về việc tế bào hạ mức của một enzyme nhanh đến đâu?
:::

::: exercise exr:g2-10-paper-cell {level=3 kind=computation}
Lấy một tờ giấy có nhiều hàng, hoặc một bảng tính. Một gene làm ra 4 bản mỗi phút, và mỗi phút 35 phần trăm số bản đang có bị mất. Gene mở ở phút 0 và đóng sau phút 12.

1. Đi từng bước một phút tới phút 24, và vẽ số bản.
2. Nó ổn định ở mức nào, và điều này khớp với $s/k$ ra sao?
3. Bây giờ hãy chơi trò ngẫu nhiên. Mỗi phút, tung một con xúc xắc cho mỗi bản, và bỏ bản ấy đi nếu ra 1 hoặc 2. Thêm 4 bản mỗi phút. Làm hai lần, mỗi lần mười phút tính từ đầu. Hai tế bào khác nhau bao nhiêu?
:::

::: exercise exr:g2-10-plan-the-glucose-test {level=3 kind=context}
Một đồng nghiệp nói: "Trong chủng mới của tôi, glucose chặn các gene *lac* chỉ bằng cách hạ AMP vòng." Hãy lập kế hoạch trên một trang cho một thí nghiệm có thể chứng minh điều này sai. Nêu ít nhất bốn loại tế bào hoặc bình, phép đo và các đối chứng. Rồi viết một bảng: bạn chờ đợi gì nếu đồng nghiệp của bạn đúng, và gì nếu chất cảm ứng bị giữ ở ngoài.
:::
