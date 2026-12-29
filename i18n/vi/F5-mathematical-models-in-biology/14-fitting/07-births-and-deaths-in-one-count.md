---
title: Sinh và tử trong cùng một số đếm
source: content/F5-mathematical-models-in-biology/14-fitting/07-births-and-deaths-in-one-count.md
source_hash: "017086b7"
translator: agent:f5-ch14
reviewed_by: ""
---

Mùa đông năm 1993, 143 con sếu Mỹ đứng trên bờ biển Texas. Mười mùa đông sau có 194 con [@cwsfws2005]. Chương 2, Những bước rời rạc, kể đàn sếu này đã trở lại ra sao. Bây giờ hãy hỏi: có bao nhiêu con sinh ra, và bao nhiêu con chết?

Bạn không nói được. Có thể 51 con đã tới và không con nào mất. Có thể 182 con đã tới và 131 con mất. Có thể 1 000 con đã tới. Câu chuyện nào cũng kết thúc với 194 con.

## Một đường cong, nhiều cặp số

Hãy vẽ cái ô của một quần thể: một mũi tên sinh đi vào, một mũi tên tử đi ra. Nếu mỗi cá thể sinh con với tốc độ $b$ và chết với tốc độ $d$ thì

$$ \frac{dN}{dt} = b\,N - d\,N = (b - d)\,N, \qquad N = N_0\,e^{(b-d)t}. $$ {#eq:f5-14-birth-death}

Ở đây $N$ là số cá thể, $N_0$ là số lúc đầu và $t$ là thời gian. Phương trình thứ hai là nghiệm từ Chương 3, Tốc độ thay đổi. Hai chữ $b$ và $d$ chỉ xuất hiện trong đó dưới dạng *hiệu* $b - d$.

::: example ex:f5-14-crane-difference (Hai lần đếm sếu cho biết gì)
Từ 143 lên 194 trong mười năm, @eq:f5-14-birth-death cho

<!-- bhb:allow U003 the numbers stand without their unit -->
$$ b - d = \frac{\ln(194/143)}{10} = \frac{0.305}{10} = 0.0305 $$

cho mỗi con và mỗi năm. Các cặp (0,03; 0), (0,11; 0,08) và (0,53; 0,50) đều có hiệu này, trong phạm vi làm tròn.
:::

Đây cũng là một thung lũng, nhưng thuộc loại tệ hơn. Ở mục trước, thung lũng có điểm cuối khi một ống đặc được đưa vào. Ở đây nó phẳng hoàn toàn, mãi mãi. Dù có đếm vô tận và không có sai số nào, nó vẫn phẳng.

::: definition def:f5-14-identifiability (Tính nhận dạng được) {lean="none: a definition for this book, in words; it holds a model and a kind of data and no statement to prove"}
Một tham số của mô hình có **tính nhận dạng được** từ những dữ liệu nhất định khi hai giá trị khác nhau của nó không bao giờ cho cùng dữ liệu, dù những dữ liệu này không có sai số và không có điểm dừng. Nếu hai giá trị khác nhau có thể cho cùng dữ liệu, tham số ấy là *không nhận dạng được* từ dữ liệu như vậy.
:::

Với tổng số đếm, $b - d$ nhận dạng được, còn $b$ và $d$ thì không. Raue và các đồng sự phân biệt hai trường hợp [@raue2009]. Ở trường hợp này, dạng của mô hình giấu mất một tham số. Ở trường hợp kia, tham số vốn có thể thấy được, nhưng dữ liệu quá ít hoặc quá thô. Trường hợp đầu cần một *loại* dữ liệu khác. Trường hợp sau, tức trường hợp của mục trước, cần nhiều dữ liệu hơn hoặc dữ liệu đặt đúng chỗ hơn.

::: remark rem:f5-14-test-by-hand (Một phép thử trước khi làm thí nghiệm)
Hãy viết ra điều mô hình nói về thứ mà bạn sẽ đo. Tìm những thay đổi của tham số mà công thức vẫn y nguyên. Chẳng hạn: cộng cùng một lượng vào $b$ và vào $d$. Mỗi thay đổi như thế là một thung lũng không có điểm cuối.
:::

## Phép đo thứ hai: đếm riêng chim non

Trong mùa đông đầu tiên, một con sếu non vẫn còn màu nâu quế giữa những con trắng. Vậy mỗi mùa đông, lần đếm có hai con số, trắng và nâu.

Từ mùa đông 1994 đến mùa đông 2003, người ta đếm được 182 chim non. Đàn tăng thêm 51 con. Vậy đã mất $182 - 51 = 131$ con. Mười mùa đông đứng trước mỗi bước cộng lại là 1 688 con. Tính cho mỗi con và mỗi năm, ta được

$$ b = \frac{182}{1688} = 0.108, \qquad d = \frac{131}{1688} = 0.078, \qquad b - d = 0.030 . $$

Hiệu này khớp với ví dụ, và giờ ta biết cả hai tốc độ. (Một chim non chết trước mùa đông đầu tiên không nằm trong con số nào.) Việc này cần một *loại* số đếm thứ hai.

## Phép đo thứ hai: nhìn độ tản mát

Tế bào trong đĩa nuôi không mang màu gì. Giả sử bạn khởi đầu nhiều khuẩn lạc với 10 tế bào mỗi cái và đếm chúng một lần, sau năm ngày. Ở một loài, tế bào không bao giờ chết và phân chia với tốc độ 0,2 mỗi ngày. Ở một loài khác, chúng phân chia với tốc độ 1,2 và chết với tốc độ 1,0. Các con số này là tự đặt ra. Cả hai loại khuẩn lạc đều lớn lên $e^{0.2 \times 5} = 2.72$ lần và đạt trung bình 27,2 tế bào.

Nhưng loại đầu thì điềm tĩnh, loại sau thì náo động. Mỗi lần sinh và mỗi lần tử là một chút may rủi (Chương 12, Những con số nhỏ). Loại náo động có số lần ấy gấp mười một, nên các khuẩn lạc của nó kết thúc cách xa nhau. *Độ tản mát* biết điều mà trung bình che giấu.

::: derivation der:f5-14-variance (Độ tản mát của nhiều khuẩn lạc) {lean="none: the check of a formula in one differential equation, done in full in the text"}
Gọi $m = N_0 e^{(b-d)t}$ là trung bình và $W$ là [[variance>|phương sai]] của số đếm trên nhiều khuẩn lạc. Trong một khoảng thời gian ngắn $dt$, có hai thứ làm $W$ thay đổi.

*Độ tản mát cũ lớn lên.* Một khuẩn lạc đang dẫn trước có nhiều tế bào hơn để phân chia. Mỗi khoảng cách tới trung bình lớn lên theo hệ số $1 + (b-d)\,dt$. Phương sai là một bình phương, nên nó lớn lên theo hệ số $1 + 2(b-d)\,dt$.

*Độ tản mát mới được thêm vào.* Một tế bào phân chia với xác suất $b\,dt$ hoặc chết với xác suất $d\,dt$. Mỗi sự kiện dời số đếm đi một, lên hoặc xuống. Các bước độc lập có độ lớn bằng một, mỗi bước thêm một đơn vị phương sai, và có $(b+d)\,m\,dt$ bước như vậy. Vậy

$$ \frac{dW}{dt} = 2(b-d)\,W + (b+d)\,m . $$ {#eq:f5-14-variance-rate}

Mọi khuẩn lạc khởi đầu như nhau, nên $W = 0$ ở $t = 0$. Nghiệm, khi $b$ khác $d$, là

$$ W = N_0\,\frac{b+d}{b-d}\,E\,(E - 1), \qquad E = e^{(b-d)t}. $$ {#eq:f5-14-variance}

*Kiểm tra.* Ở $t = 0$ ta có $E = 1$ và $W = 0$. Vì $dE/dt = (b-d)E$, đạo hàm của $E^2 - E$ là $(b-d)(2E^2 - E)$, tức là $2(b-d)(E^2 - E) + (b-d)E$. Nhân với $N_0(b+d)/(b-d)$. Phần đầu trở thành $2(b-d)W$ và phần sau trở thành $(b+d)N_0E = (b+d)m$, đúng như phải thế.

*Hai tốc độ bằng nhau.* Khi $b$ tới gần $d$ thì $(E-1)/(b-d)$ tới gần $t$, và $W = 2bN_0t$. Trung bình đứng yên mà các khuẩn lạc vẫn trôi xa nhau.
:::

Trung bình giữ hiệu $b - d$, còn phương sai mang tới *tổng* $b + d$ (@fig:f5-14-births-deaths). Từ một tổng và một hiệu, bạn có được cả hai số.

| Cặp ($b$; $d$) mỗi ngày | $b - d$ | Trung bình sau 5 ngày | $b + d$ | Phương sai | Độ lệch chuẩn |
| --- | --- | --- | --- | --- | --- |
| 0,2; 0 | 0,2 | 27,2 | 0,2 | 47 | 6,8 |
| 0,5; 0,3 | 0,2 | 27,2 | 0,8 | 187 | 13,7 |
| 1,2; 1,0 | 0,2 | 27,2 | 2,2 | 514 | 22,7 |

::: figure fig:f5-14-births-deaths {fig=f5-14-births-deaths width=1 alt="Phần a: một ô bo góc ghi chữ tế bào, một mũi tên vào ghi b N và một mũi tên ra ghi d N, bên dưới là một đường cong của trung bình đi lên từ 10 tới 27,2 trong năm ngày. Phần b: ba cột, mỗi cột bốn mươi chấm, là số tế bào trong các khuẩn lạc tự tạo sau năm ngày. Với cặp 0,2 và 0, các chấm nằm sát quanh 27. Với 0,5 và 0,3 chúng rộng hơn, và với 1,2 và 1,0 chúng trải từ 0 tới 90. Một đường đứt nét ở 27,2 chạy qua cả ba cột."}
(a) Sinh đi vào, tử đi ra, và một đường cong của trung bình dùng chung cho cả ba cặp. (b) Bốn mươi khuẩn lạc tự tạo cho mỗi cặp, sau năm ngày, do chương trình của chúng tôi tạo ra với sinh và tử theo may rủi. Trung bình thì như nhau, còn độ tản mát thì không.
:::

::: example ex:f5-14-rates-from-spread (Từ độ tản mát quay về các tốc độ)
<!-- bhb:allow U003 the numbers stand without their unit -->
Nhiều khuẩn lạc khởi đầu với 10 tế bào. Sau năm ngày, trung bình của chúng là 27,2 và phương sai là 187. Trước hết, $E = 27.2/10 = 2.72$, nên $b - d = \ln(2.72)/5 = 0.20$ mỗi ngày. Rồi @eq:f5-14-variance cho

<!-- bhb:allow U003 the numbers stand without their unit -->
$$ b + d = \frac{W\,(b-d)}{N_0\,E\,(E-1)} = \frac{187 \times 0.20}{10 \times 2.72 \times 1.72} = 0.80 . $$

<!-- bhb:allow U003 the numbers stand without their unit -->
Một nửa của tổng hai dòng là $b = (0.80 + 0.20)/2 = 0.50$, và $d = 0.80 - 0.50 = 0.30$ mỗi ngày.
:::

::: simulation sim:f5-14-trade (Hai tốc độ trong một đường cong) {sim=trade}
Chương trình `trade` tạo ra số đếm của các khuẩn lạc, trong đó mỗi tế bào phân chia với tốc độ $b$ và chết với tốc độ $d$. Hai tốc độ thật là tự đặt ra, 0,5 và 0,3 mỗi ngày. Mỗi khuẩn lạc bắt đầu với 10 tế bào, và trong năm ngày, mỗi ngày chương trình đếm 200 khuẩn lạc mới. Rồi nó thử tìm lại hai tốc độ và ghi kết quả vào `sims/F5/trade/out/`. Các trung bình cho $b - d = 0.198$, với sai số chuẩn 0,003. Nhưng chúng chỉ cho có thế. Ba cặp (0,2; 0), (0,5; 0,3) và (1,2; 1,0) khớp với các trung bình với cùng độ lệch 4,21. Tế bào càng hay phân chia và chết thì các khuẩn lạc càng khác nhau, nên phương sai cho biết tổng, $b + d = 0.79$ với sai số chuẩn 0,04. Gộp lại, ta có $b = 0.49$ và $d = 0.30$.

*Điều nó bỏ qua.* Số đếm không có sai số, còn sai số thật làm phương sai lớn thêm. Tế bào ở đây phân chia lại được ngay, còn tế bào thật cần thời gian.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F5/trade -colonies 20`. Khi ít khuẩn lạc hơn, sai số chuẩn của tổng là 0,09. Sau đó hãy chạy với `-b 0.2 -d 0`. Các trung bình tăng như trước. Trước hết hãy nói chương trình có thấy không tế bào nào chết hay không.
:::

Cái giá là công sức. Muốn có độ tản mát thì cần nhiều khuẩn lạc, và sai số khi đếm cộng thêm vào nó, trông giống như sự náo động.

::: check chk:f5-14-two-stories
Một cái ao có 80 con ếch trong mỗi năm của năm năm liền. Hãy cho hai cặp $b$ và $d$ khớp được. Nêu một phép đo nữa để phân biệt chúng.
:::

::: check chk:f5-14-level-at-rest
Một chất được tạo ra với tốc độ $k$ và mất đi với tốc độ $g$ cho mỗi phân tử, và nó đứng ở mức $k/g$ (Chương 3, Tốc độ thay đổi). Trong $k$, $g$ và $k/g$, cái nào nhận dạng được từ mức đứng yên? Bạn sẽ làm gì với tế bào để thấy những cái còn lại?
:::
