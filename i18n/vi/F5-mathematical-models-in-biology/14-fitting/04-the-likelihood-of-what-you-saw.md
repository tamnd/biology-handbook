---
title: Độ hợp lí của điều bạn đã thấy
source: content/F5-mathematical-models-in-biology/14-fitting/04-the-likelihood-of-what-you-saw.md
source_hash: "5068e28d"
translator: agent:f5-ch14
reviewed_by: ""
---

Trong một nhà máy bia, người ta phải đếm nấm men. Một giọt chất lỏng được đặt dưới kính hiển vi, trên một tấm kính có khắc lưới ô nhỏ. Bạn đếm tế bào trong một ô: năm. Vậy *trung bình* một ô của chất lỏng này chứa bao nhiêu tế bào?

Một người từng hỏi điều đó kí tên là "Student". Cái tên ấy che giấu William Sealy Gosset, một nhà hoá học ở nhà máy bia Guinness. Năm 1907, Student khuấy tế bào nấm men vào gelatin ấm, để nó đông lại trên tấm kính cho không gì di chuyển được, rồi đếm cả 400 ô [@student1907].

Ở đây phần dư và bình phương không hợp lắm. Số đếm là số nguyên, nó không thể xuống dưới không, và số đếm nhỏ thì tản mát ít hơn số đếm lớn. Ta cần một thước đo khoảng cách biết dữ liệu sinh ra như thế nào.

## Xác suất, theo chiều quen thuộc

Giả sử các tế bào rơi vào các ô một cách độc lập với nhau. Khi đó một ô có trung bình $\mu$ tế bào sẽ chứa đúng $x$ tế bào với xác suất

$$ P(x) = e^{-\mu}\,\frac{\mu^x}{x!}, $$ {#eq:f5-14-poisson}

trong đó $x! = 1 \times 2 \times \dots \times x$. Đây là quy luật Poisson, và Chương 12, Những con số nhỏ, cho thấy nó từ đâu ra. Ở đây $\mu$ *cố định*, còn $x$ chạy qua 0, 1, 2 và tiếp nữa. Xác suất của mọi số đếm có thể có cộng lại bằng 1.

## Cũng công thức ấy, đọc theo chiều kia

Nhưng bạn không biết $\mu$. Bạn biết $x$: bạn đã thấy năm tế bào. Vậy hãy giữ $x = 5$ và cho $\mu$ chạy. Nếu trung bình là 2, năm tế bào có xác suất bao nhiêu? Còn nếu là 10?

| Trung bình $\mu$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Xác suất thấy 5 | 0,003 | 0,036 | 0,101 | 0,156 | 0,175 | 0,161 | 0,128 | 0,092 | 0,038 |

Với $\mu = 2$, xác suất là $e^{-2} \times 2^5/120 = 0.1353 \times 32/120 = 0.036$. Trung bình bằng 5 làm cho năm tế bào ít gây ngạc nhiên nhất. Nhưng 4 và 6 cũng tốt gần bằng thế. Trung bình bằng 1 thì kém: nó cần một vận may mà một nghìn lần mới có ba.

Hàng số này là một thứ mới. Nó không phải là xác suất của $\mu$. Trung bình của chất lỏng là một con số cố định, và chẳng ai tung xúc xắc để có nó. Hàng số này nói mỗi $\mu$ *giải thích* dữ liệu mà bạn có tốt tới đâu. @fig:f5-14-likelihood cho thấy cả hai cách đọc công thức.

::: definition def:f5-14-likelihood-function (Hàm hợp lí) {lean="none: a name for a known formula read with the data held fixed, with no statement to prove"}
Lấy một mô hình cho biết xác suất của mỗi kết quả có thể có. Giữ cố định dữ liệu mà bạn đã thấy, và cho các tham số chạy. Xác suất của dữ liệu ấy, xem như một hàm của các tham số, là **hàm hợp lí** $L$. Những tham số có $L$ lớn nhất là ước lượng **hợp lí cực đại**.
:::

::: figure fig:f5-14-likelihood {fig=f5-14-likelihood width=1 alt="Phần a: một cột cho mỗi số đếm từ 0 đến 12, là số ô trong 400 ô mà mô hình trông đợi khi trung bình là 4,68, cao nhất ở 4 với 74. Mười ba chấm, số đếm của Student, nằm gần đỉnh các cột. Phần b: một cái gò trơn, xác suất thấy năm tế bào theo trung bình từ 0 đến 14, với điểm cao nhất 0,175 ở 5."}
Một công thức, đọc theo hai chiều. (a) Trung bình cố định ở 4,68, và số đếm chạy. Cột: số ô trong 400 ô mà mô hình trông đợi. Chấm: số ô mà Student tìm thấy. (b) Số đếm cố định ở 5, và trung bình chạy: độ hợp lí của một ô. Số đếm từ Student [@student1907], theo bản in lại trong [@perkins2012].
:::

## Nhiều ô

Với các ô độc lập, xác suất nhân với nhau. Năm ô đầu trong bảng của Student chứa 2, 2, 4, 4 và 4 tế bào. Vậy độ hợp lí là $L = P(2)\,P(2)\,P(4)\,P(4)\,P(4)$. Với 400 ô, nó là tích của 400 số nhỏ, nhỏ xa dưới mức mà máy tính bỏ túi hiện được.

Logarit giúp ta. Nó biến tích thành tổng, và nó lớn nhất ở cùng một chỗ, vì $\ln$ luôn đi lên.

::: derivation der:f5-14-poisson-mean (Trung bình tốt nhất là số trung bình cộng) {lean="none: one derivative, done in full in the text"}
Với một ô, @eq:f5-14-poisson cho $\ln P(x) = -\mu + x\ln\mu - \ln x!$. Giờ cộng trên $n$ ô chứa tất cả $T$ tế bào:

<!-- bhb:allow U002 words inside a formula -->
$$ \ln L = -n\mu + T\ln\mu - (\text{một số không có } \mu). $$ {#eq:f5-14-log-likelihood}

Đạo hàm theo $\mu$ là $-n + T/\mu$. Nó bằng không ở $\mu = T/n$. Dưới điểm này nó dương, trên điểm này nó âm, nên đây là điểm cao nhất.

*Nói bằng lời.* Giá trị trung bình làm cho các số đếm ít gây ngạc nhiên nhất chính là số trung bình cộng của chúng.
:::

Với năm ô, trung bình tốt nhất là $16/5 = 3.2$. Với cả 400 ô, có 1 872 tế bào, nó là $1872/400 = 4.68$. Đường dài mà lại tới nhà một người bạn cũ. Nhưng giờ bạn biết *vì sao* mình lấy trung bình cộng, và dưới giả định nào. Con đường ấy cũng đi được với những mô hình khác.

## Bình phương tối thiểu cũng là một độ hợp lí

Tốc độ của invertase không phải là số đếm. Thay vào đó, hãy giả sử mỗi tốc độ đo được bằng tốc độ thật cộng với một sai số lấy từ một đường cong chuẩn, đường cong hình chuông của Tập F4, với cùng một độ lệch chuẩn $\sigma$ cho mọi ống. Độ cao của cái chuông ở phần dư $g$ là một số cố định nhân với $e^{-g^2/(2\sigma^2)}$.

Nhân bảy độ cao lại. Trong số mũ, các phần dư bình phương *cộng vào nhau*. Vậy

$$ \ln L = -\frac{(\text{phần dư}_1)^2 + \dots + (\text{phần dư}_7)^2}{2\sigma^2} + \text{một số cố định} = -\frac{M}{2\sigma^2} + \text{một số cố định}. $$ {#eq:f5-14-normal-likelihood}

Độ hợp lí lớn nhất ở nơi độ lệch nhỏ nhất: hãy nhìn dấu trừ. Vậy bình phương tối thiểu *chính là* hợp lí cực đại, khi các sai số độc lập, theo phân phối chuẩn và lớn như nhau. Điều này cũng nói khi nào thì không phải. Trên đồ thị lật ngược của @sec:the-old-straight-line-plot, các sai số không lớn như nhau. Ở đó, bình phương tối thiểu dùng một độ hợp lí không thuộc về dữ liệu.

Vậy trước hết hãy hỏi: *dữ liệu này nhận sai số của nó bằng cách nào?* Hãy viết xác suất ra, và độ hợp lí cho bạn thước đo khoảng cách.

::: check chk:f5-14-likelihood-ratio
Dùng bảng cho một ô có 5 tế bào. Với trung bình 4, năm tế bào có xác suất gấp bao nhiêu lần so với trung bình 2? Như vậy có nghĩa là trung bình bằng 4 với xác suất 81 phần trăm không?
:::
