---
title: Độ tản của một số đếm khi ổn định
source: content/F5-mathematical-models-in-biology/12-small-numbers/03-the-spread-of-a-count-at-rest.md
source_hash: "5ea38919"
translator: agent:f5-ch12
reviewed_by: ""
---

Saumil Gandhi và các cộng sự đếm từng RNA thông tin trong các tế bào men bánh mì, *Saccharomyces cerevisiae*. Những đoạn DNA ngắn mang chất phát sáng bám vào một loại RNA thông tin, và mỗi RNA thông tin trở thành một chấm sáng. Với gene *PRP8*, họ thấy trung bình 2,5 RNA thông tin trong một tế bào [@gandhi2011].

Nếu mô hình của phần trước đúng, các số đếm như vậy phải tản ra thế nào? Ta tìm $p(n)$, xác suất để thấy $n$ RNA thông tin trong một tế bào. Nó cũng là tỉ lệ tế bào có $n$ RNA thông tin trong một đám đông lớn.

## Lên và xuống phải cân bằng

Hãy hình dung đám đông trên một cầu thang. Trên bậc 0 là các tế bào không có RNA thông tin, trên bậc 1 là các tế bào có một, và cứ thế. Sau một thời gian, số tế bào trên các bậc không đổi nữa, dù mỗi tế bào vẫn còn nhảy.

Bây giờ hãy nhìn ranh giới giữa bậc 2 và bậc 3. Nếu số tế bào vượt qua nó để đi lên nhiều hơn số đi xuống, đám đông phía trên sẽ lớn dần. Khi ổn định, đám đông ấy không lớn thêm, nên số lần nhảy lên từ 2 bằng số lần nhảy xuống từ 3: $k\,p(2) = 3g\,p(3)$. Điều này đúng ở mọi ranh giới. Giữa bậc $n-1$ và bậc $n$ ta có

$$ k\,p(n-1) = g\,n\,p(n) . $$ {#eq:f5-12-balance}

Viết $m = k/g$ cho mức ổn định của phương trình trơn, và chia cho $g\,n$. Ta được một quy tắc để đi từ mỗi bậc sang bậc tiếp theo:

$$ p(n) = \frac{m}{n}\,p(n-1) . $$ {#eq:f5-12-staircase}

## Một ngọn đồi làm bằng tay

Lấy $m = 2$. Cho bậc 0 chiều cao 1, và cuối cùng ta sẽ sửa lại. Mỗi chiều cao mới bằng chiều cao trước nó nhân với $2/n$.

| Bậc | Nhân với | Chiều cao | Tỉ lệ tế bào |
| --- | --- | --- | --- |
| 0 | | 1 | 0,135 |
| 1 | 2/1 | 2 | 0,271 |
| 2 | 2/2 | 2 | 0,271 |
| 3 | 2/3 | 1,333 | 0,180 |
| 4 | 2/4 | 0,667 | 0,090 |
| 5 | 2/5 | 0,267 | 0,036 |
| 6 | 2/6 | 0,089 | 0,012 |

Khi bạn làm tiếp, tổng các chiều cao là 7,39. Tổng mọi tỉ lệ phải bằng 1, nên hãy chia mỗi chiều cao cho 7,39. Các chiều cao tăng khi $n$ nhỏ hơn $m$ và giảm khi $n$ lớn hơn. Điều đó tạo thành một ngọn đồi.

Con số 7,39 là $e^2$, với $e = 2.718$. Giải tích biết tổng này: $1 + m + m^2/2 + m^3/6 + \dots = e^m$.

::: law law:f5-12-poisson (Phân phối Poisson của một số đếm khi ổn định) {evidence=xp:f5-12-yeast-counts lean="none: the balance at each edge is derived in the text; the theorem is in Volume P1 of Math 3.0"}
Trong mô hình tạo ra và mất đi một cách ngẫu nhiên (@mod:f5-12-birth-and-death), số đếm khi ổn định bằng $n$ với xác suất
$$ p(n) = \frac{m^n}{n!}\,e^{-m}, \qquad m = \frac{k}{g}. $$ {#eq:f5-12-poisson}
Ở đây $n!$ là $1 \times 2 \times 3 \times \dots \times n$, và $0! = 1$. Trung bình và phương sai của số đếm đều bằng $m$.
:::

Tập P1 của Math 3.0 trình bày đầy đủ phân phối Poisson. Cho $n = 0$, và bạn có sự thật thứ hai của Tập F1: một tỉ lệ $e^{-m}$ của các tế bào không chứa cái nào.

## Vì sao phương sai bằng trung bình

Trung bình là $m$, vì đám đông tuân theo @eq:f5-12-mean, và phương trình này ổn định tại $k/g$. Phương sai suy ra từ quy tắc cầu thang.

::: derivation der:f5-12-variance (Phương sai của số đếm khi ổn định bằng trung bình của nó) {lean="none: a sum over the steps, written out here"}
Nhân hai vế của @eq:f5-12-staircase với $n$. Ta được $n\,p(n) = m\,p(n-1)$. Nhân thêm một lần với $n-1$, rồi cộng trên mọi bậc:

$$ \sum n(n-1)\,p(n) = m \sum (n-1)\,p(n-1) . $$

Vế trái là trung bình của $n(n-1) = n^2 - n$. Tổng ở vế phải lại là trung bình của số đếm, chỉ có các bậc được gọi là $n-1$, nên nó bằng $m$. Vì thế $\langle n^2 \rangle - m = m^2$. Phương sai là trung bình của bình phương trừ bình phương của trung bình, nên nó bằng $(m^2 + m) - m^2 = m$.
:::

Độ lệch chuẩn là căn bậc hai của phương sai, $\sqrt{m}$. Đó là sự thật thứ nhất của Tập F1. Độ tản tương đối, tức độ nhiễu của @sec:two-colours-in-one-cell, là $\sqrt{m}/m = 1/\sqrt{m}$. Đó là lí do con số nhỏ thì nhiễu. Với $m = 100$, độ tản tương đối là 0,1. Với $m = 1$, nó là 1.

::: example ex:f5-12-four-messages (Một gene có bốn RNA thông tin)
Một gene tạo ra 0,4 RNA thông tin trong một phút, và mỗi cái có xác suất 0,1 bị phá huỷ trong một phút. Trung bình khi ổn định là $0.4/0.1 = 4$. Độ lệch chuẩn là $\sqrt{4} = 2$ và độ tản tương đối là $2/4 = 0.5$. Tỉ lệ tế bào không có RNA thông tin là $e^{-4} = 0.018$. Đó là khoảng 2 tế bào trong 100, câu trả lời cho dự đoán thứ nhất của bạn.
:::

Trong @fig:f5-12-hill-at-rest, ngọn đồi của $m = 40$ rộng hơn ngọn đồi của $m = 4$ khi tính theo số RNA thông tin, và hẹp hơn khi so với kích thước của nó.

::: figure fig:f5-12-hill-at-rest {fig=f5-12-hill-at-rest width=1 alt="Hai đồ thị cột của tỉ lệ tế bào theo số RNA thông tin trong một tế bào. Ô a, trung bình 4: các cột ở 3 và 4 cao nhất, bằng 0,195, và cột ở 0 bằng 0,018. Ô b, trung bình 40: một ngọn đồi quanh 40 với chiều cao 0,063. Một đoạn thẳng phía trên mỗi ngọn đồi đánh dấu một độ lệch chuẩn về mỗi bên: từ 2 đến 6 ở ô a, khoảng từ 34 đến 46 ở ô b."}
Số đếm khi ổn định, theo @eq:f5-12-poisson. Đoạn thẳng phía trên mỗi ngọn đồi đánh dấu một độ lệch chuẩn (SD) về mỗi bên. (a) Trung bình 4: nó bằng 2, một nửa của trung bình. (b) Trung bình 40: nó bằng khoảng 6, chưa đến một phần sáu. Hai thang đo khác nhau.
:::

## Hỏi nấm men

Quy tắc này đưa ra một dự đoán có thể thất bại. Hãy chia phương sai của các số đếm cho trung bình của chúng. Tỉ số là 1, dù $k$ và $g$ bằng bao nhiêu. @fig:f5-12-yeast-messages cho thấy tỉ số ấy ở sáu gene của nấm men.

::: figure fig:f5-12-yeast-messages {fig=f5-12-yeast-messages width=0.9 alt="Đồ thị của phương sai chia cho trung bình theo số RNA thông tin trung bình trong một tế bào. Một đường đứt đoạn ở 1 có dòng chữ mỗi lần một phân tử. Sáu chấm đặc của các gene đều đặn nằm gần đường ấy, với trung bình từ 2,5 đến 4,4. Bốn ô vuông rỗng của các gene galactose nằm cao hơn nhiều, với trung bình từ 7,6 đến 10,6."}
RNA thông tin đếm trong từng tế bào nấm men. Tỉ số được tính từ các trung bình và độ lệch chuẩn đã in của mười lần đếm, mỗi lần từ 179 đến 369 tế bào [@gandhi2011].
:::

::: experiment xp:f5-12-yeast-counts (RNA thông tin của một gene có đến từng cái một không?)
*Câu hỏi.* Phương sai của các số đếm trong từng tế bào nấm men có bằng trung bình của chúng không?

*Phương pháp.* RNA thông tin được đếm trong từng tế bào cho ba gene mà tế bào luôn dùng, *MDN1*, *PRP8* và *KAP104*. Ba gene để dùng đường galactose, *GAL1*, *GAL7* và *GAL10*, được đếm 15 phút sau khi tế bào nhận loại đường này [@gandhi2011].

*Đối chứng.* Hai nhóm được đếm bằng cùng một phương pháp, nên độ tản lớn ở một nhóm không phải là lỗi của việc đếm.

*Kết quả.* Với các gene đều đặn, tỉ số nằm giữa 0,7 và 1,3. Với các gene galactose, nó từ 8,6 đến 13,7.

*Loại trừ.* Nó loại trừ việc các gene galactose tạo RNA thông tin độc lập với nhau, với một tốc độ như nhau ở mọi tế bào.

*Còn bỏ ngỏ.* Tỉ số gần 1 phù hợp với các bước độc lập nhưng không chứng minh chúng, vì hai chỗ lệch khỏi mô hình có thể bù trừ nhau.
:::

Trong một tế bào, *GAL1* và *GAL10* cùng tăng và cùng giảm, vì một số tế bào đã đáp lại đường còn những tế bào khác thì chưa. Đây lại là phần chung của độ nhiễu.

Một gene cũng có thể tạo RNA thông tin theo *từng đợt*. Nó ngủ, tạo ra vài cái rồi ngủ lại. Trong tế bào động vật có vú, Arjun Raj và các cộng sự đếm được trung bình khoảng 40 RNA thông tin của một gene, với phương sai khoảng 1 600, và họ giải thích điều này bằng các đợt [@raj2006].

::: check chk:f5-12-hundred-times
Số đếm trung bình của một phân tử tăng từ 4 lên 400. Độ lệch chuẩn tăng bao nhiêu lần, và độ tản tương đối giảm bao nhiêu lần?
:::
