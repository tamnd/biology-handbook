---
title: Quy mô cuối cùng của một đợt dịch
source: content/F5-mathematical-models-in-biology/10-epidemics/04-the-final-size-of-an-outbreak.md
source_hash: "c116ab2b"
translator: agent:f5-ch10
reviewed_by: ""
---

Chiếc giường cuối cùng đã trống. Bạn cầm một danh sách đi khắp ngôi trường 1 000 người và hỏi từng người: "Bạn có mắc bệnh không?" Hai trăm người nói không. Chẳng ai che chở họ. Bạn có thể biết con số ấy trước đợt dịch, mà không phải chạy mô hình suốt sáu mươi ngày không?

Kermack và McKendrick đặt câu hỏi như sau: một trận dịch chỉ kết thúc khi không còn người cảm nhiễm nào, hay tốc độ lây và tốc độ khỏi bệnh có thể chấm dứt nó sớm hơn? Câu trả lời của họ: "Nói chung, một trận dịch đi tới hồi kết trước khi số dân cảm nhiễm bị dùng cạn." [@mactutorepidemics] Đây là lí do, qua bốn bước.

::: derivation der:f5-10-final-size (Còn lại bao nhiêu người) {lean="none: solves the equations of a model; the statement for Lean is prop:f5-10-final-size"}
*Bước 1: bỏ thời gian đi.* Ta muốn biết đợt dịch kết thúc ở đâu, không phải khi nào. Vậy hãy chia phương trình thứ nhất của mô hình cho phương trình thứ ba:

$$ \frac{\mathrm{d}S}{\mathrm{d}R} = \frac{-\beta S I/N}{\gamma I} = -\frac{R_0}{N} S. $$

Con số $I$ đã biến mất. Cứ mỗi người khỏi bệnh, $S$ mất đi cùng một phần của chính nó.

*Bước 2: giải phương trình.* Đây là phương trình phân rã của Chương 3, Tốc độ thay đổi, với $R$ đứng vào chỗ của thời gian. Hãy chia cho $S$ rồi lấy tích phân. Tích phân của $1/S$ là $\ln S$, và $R$ bắt đầu từ 0:

$$ \ln \frac{S}{S(0)} = -\frac{R_0}{N} R, \qquad S = S(0)\, e^{-R_0 R/N}. $$

*Bước 3: đi tới hồi kết.* $I$ phải về 0, vì nếu không thì $\gamma I$ sẽ rót vào ô $R$ mãi mãi, mà $R$ không thể vượt quá $N$. Vậy lúc kết thúc, ai cũng ở trong $S$ hoặc trong $R$. Gọi $z$ là tỉ lệ người đã mắc bệnh trong tất cả mọi người: lúc kết thúc $R = zN$ và $S = (1 - z)N$.

*Bước 4: ghép lại.* Giả sử lúc đầu gần như mọi người đều cảm nhiễm, để $S(0)$ gần bằng $N$. Khi ấy bước 2 trở thành

$$ 1 - z = e^{-R_0 z}. $$
:::

Bước 2 giữ câu trả lời cho câu hỏi của chương. $S$ bằng con số ban đầu của nó nhân với một hàm mũ. $R$ không bao giờ lớn hơn $N$, nên hàm mũ ấy không bao giờ nhỏ hơn $e^{-R_0}$, mà số này lớn hơn không. **Ô của những người cảm nhiễm không cạn.** Căn bệnh hết người bệnh trước khi hết người khoẻ.

Nói bằng lời: khi chỉ còn ít người cảm nhiễm, phần lớn người bệnh khỏi mà chưa hề gặp ai trong số họ.

Tỉ lệ $z$ là **quy mô cuối cùng** của đợt dịch. Nó đứng ở cả hai vế của phương trình cuối, và đại số phổ thông không tách nó ra được. Nhưng bạn có thể bắt được nó bằng cách đoán. Hãy viết phương trình thành $z = 1 - e^{-R_0 z}$, đặt một số đoán vào vế phải, rồi lấy kết quả làm số đoán tiếp theo.

::: example ex:f5-10-iteration (Bốn phần năm của ngôi trường)
Với $R_0 = 2$, hãy bắt đầu từ số đoán 0,5. Vế phải cho $1 - e^{-2 \times 0.5} = 1 - 0.368 = 0.632$. Đặt 0,632 vào, và cứ thế tiếp tục:

| Lần đoán 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0,5 | 0,632 | 0,718 | 0,762 | 0,782 | 0,791 | 0,794 | 0,796 |

Các con số dừng lại ở $z = 0.797$. Vậy trong 1 000 người, khoảng 797 người rốt cuộc sẽ mắc bệnh và 203 người thì không. Lần chạy mô hình cho 800 và 200: lúc đầu nó có mười người bệnh, nên con số nhỉnh hơn một chút.
:::

Bạn có đoán là bốn phần năm không? Nhiều người nói "tất cả", vì mỗi ca sinh ra hai ca mới nghe như một cơn lũ không có hồi kết.

## Đợt dịch nhỏ hay đợt dịch lớn

Nếu $R_0$ nhỏ hơn thì sao? Hãy vẽ cả hai vế, như ở @fig:f5-10-final-size (a). Vế trái là một đường thẳng, còn vế phải là một đường cong uốn xuống dần. Chúng luôn gặp nhau ở $z = 0$, nơi không ai mắc bệnh. Chúng có gặp nhau lần thứ hai không?

::: figure fig:f5-10-final-size {fig=f5-10-final-size width=1 alt="Phần a: đường thẳng z và hai đường cong 1 trừ e mũ trừ R không z, với z từ 0 đến 1. Đường cong ứng với R không bằng 2 lúc đầu dốc hơn đường thẳng, uốn xuống và cắt nó ở một chấm đặc tại z bằng 0,80. Đường cong ứng với R không bằng 0,8 nằm dưới đường thẳng ngay từ đầu và chỉ gặp nó ở 0. Phần b: tỉ lệ nhiễm cuối cùng z theo R không từ 0 đến 5. Nó bằng 0 cho tới 1, rồi tăng dốc: 0,58 ở 1,5, 0,80 ở 2, 0,94 ở 3, 0,99 ở 5."}
(a) Quy mô cuối cùng là chỗ đường cong gặp đường thẳng. (b) Quy mô cuối cùng ứng với mỗi $R_0$. Dưới 1 không có đợt dịch nào. Trên 1 nó tăng nhanh, và không bao giờ đạt tới 1.
:::

::: proposition prop:f5-10-final-size (Khi nào có một đợt dịch, và nó lớn tới đâu)
Cho $R_0$ lớn hơn 0, và giả sử lúc đầu gần như mọi người đều cảm nhiễm. Phương trình

$$ z = 1 - e^{-R_0 z} $$

có nghiệm $z$ lớn hơn 0 khi và chỉ khi $R_0$ lớn hơn 1. Khi ấy chỉ có một nghiệm như thế, nghiệm ấy nhỏ hơn 1, và tỉ lệ còn lại, $1 - z$, nhỏ hơn tỉ lệ $1/R_0$ ở ngưỡng.
:::

::: proof
Đặt $f(z) = 1 - e^{-R_0 z} - z$, để một nghiệm là một chỗ $f$ bằng không. Ta biết $f(0) = 0$. Độ dốc là $f'(z) = R_0 e^{-R_0 z} - 1$. Nó nhỏ dần suốt khi $z$ tăng.

*$R_0$ bằng 1 hoặc nhỏ hơn.* Độ dốc tại 0 là $R_0 - 1$, tức bằng 0 hoặc nhỏ hơn, và sau đó nó nhỏ hơn 0. Vậy $f$ đi xuống từ 0 và không bằng không ở $z$ nào lớn hơn 0.

*$R_0$ lớn hơn 1.* Độ dốc tại 0 lớn hơn 0, nên lúc đầu $f$ đi lên trên 0. Độ dốc bằng 0 một lần, tại chỗ $e^{-R_0 z} = 1/R_0$, và ở đó $f$ đạt đỉnh. Sau đỉnh, $f$ đi xuống, và $f(1) = -e^{-R_0}$ nhỏ hơn 0. Vậy $f$ đi qua 0 đúng một lần giữa đỉnh và 1. Tại chỗ đi qua ấy độ dốc nhỏ hơn 0, nên $R_0 e^{-R_0 z} < 1$. Vì $e^{-R_0 z} = 1 - z$, điều này nói rằng $1 - z < 1/R_0$.
:::

Dòng cuối chính là cú chạy quá đà của mục trước: một đợt dịch luôn kết thúc *dưới* ngưỡng của nó. Vì thế không thể có ngay một đợt dịch thứ hai. Một người bệnh mới tới trường chỉ thấy 200 người cảm nhiễm, mà một đợt dịch cần nhiều hơn 500.

::: remark rem:f5-10-large-r (Hai giới hạn)
*Gần 1.* Với $R_0 = 1.1$, quy mô cuối cùng là 0,18, và với 1,05 nó là 0,09. Bước qua ngưỡng một bước nhỏ thì cho một đợt dịch nhỏ. *Xa trên 1.* Với $R_0 = 5$ nó là 0,993. Với $R_0 = 15$, tỉ lệ còn lại là $e^{-15}$, tức chưa tới một người trong một triệu. Khi ấy "ô không cạn" là một lời nói về một số trung bình, không phải về một thị trấn: ở một thị trấn 50 000 người, mô hình không để lại ai.
:::

::: simulation sim:f5-10-outbreak (Những người mà đợt dịch không chạm tới) {sim=outbreak}
Chương trình `outbreak` theo một bệnh nhiễm thông thường đi qua một thị trấn 10 000 người, với mô hình người cảm nhiễm, người đang nhiễm và người đã khỏi. Các con số là tự đặt ra và không thuộc về bệnh nào: $\beta = 0.5$ và $\gamma = 0.25$ mỗi ngày, nên $R_0 = 2$. Lúc đầu có một người nhiễm. Chương trình ghi ba nhóm vào `sims/F5/outbreak/out/`. Đỉnh dịch đến vào ngày 36, với 1535 người đang nhiễm cùng lúc. Khi ấy còn 5008 người cảm nhiễm, gần bằng $N/R_0$, và nhóm đang nhiễm bắt đầu nhỏ đi. Trước khi dịch hết, thêm 2976 người nữa bị nhiễm. Cuối cùng 79,68 phần trăm đã nhiễm, đúng như phương trình $z = 1 - e^{-R_0 z}$, và 2032 người không bao giờ nhiễm.

*Điều nó bỏ qua.* Hai người bất kỳ gặp nhau với cùng một xác suất. Thị trấn thật có nhà ở, trường học, và người ta ở nhà khi ốm. Mô hình cũng không có ngẫu nhiên. Ở một thị trấn thật, đợt dịch bắt đầu từ một người thường tự hết nhờ may mắn.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F5/outbreak -immune 0.3`. Khi 30 phần trăm số người đã miễn dịch từ đầu, 35,8 phần trăm bị nhiễm, và đỉnh giảm còn 318 người. Sau đó hãy chạy với `-immune 0.6`. Trước hết hãy dùng $R_0$ để nói nhóm đang nhiễm có thể lớn lên hay không.
:::

Quy mô cuối cùng chỉ phụ thuộc vào $R_0$, không phụ thuộc vào riêng $\beta$ hay riêng $\gamma$: một căn bệnh chậm và một căn bệnh nhanh có cùng $R_0$ thì chạm tới cùng một tỉ lệ. Kết quả này cũng vươn xa hơn cách ta rút ra nó. Nó vẫn đúng khi căn bệnh có một giai đoạn đầu thầm lặng, hoặc khi có người bệnh lâu hơn người khác. Nó không còn đúng với một số kiểu tiếp xúc không đều [@ma2006].

::: check chk:f5-10-why-left
Một người bạn nói: "200 người không mắc bệnh hẳn phải có cơ thể tốt hơn." Mô hình nói gì?
:::
