---
title: Đếm một gia đình
source: content/G1-genetics/03-chance-and-evidence/03-counting-a-family.md
source_hash: 3e112ada
translator: agent:g1-c1-03
reviewed_by: ""
---

Số lượng kì vọng là một trung bình dài hạn trên một số đếm khổng lồ. Các phép lai thực thường cho những gia đình nhỏ: một quả bảy hạt đậu, một lứa sáu con, bốn đứa con của một cặp vợ chồng. Trong một gia đình nhỏ các số đếm nhảy nhót rất nhiều. Hai cây bố mẹ đều là lai mong đợi một phần tư con cái của chúng biểu hiện dạng lặn. Thế nhưng một gia đình bốn đứa con như vậy có thể có không, một, hai, ba hay cả bốn đứa thuộc dạng đó. Trước khi bạn có thể phán xét một số đếm có lạ không, bạn phải biết một số đếm nhỏ được coi là nhảy nhót bao nhiêu. Quy luật nói điều đó là phân phối nhị thức.

Hãy dựng gia đình một cách cẩn thận. Có $n$ đời con. Mỗi đứa, tự nó, biểu hiện một dạng cho trước với cùng cơ hội $p$, và các đời con độc lập với nhau, như những hạt riêng rẽ vẫn thế. Hãy đếm bao nhiêu trong $n$ biểu hiện dạng đó; gọi nó là $k$. Câu hỏi là cơ hội của mỗi giá trị của $k$, từ 0 lên tới $n$. Quy tắc nhân cho cơ hội của một gia đình cụ thể, và quy tắc cộng gom các gia đình cùng chung một $k$.

Hãy lấy cơ hội để cả $n$ đời con biểu hiện dạng đó. Mỗi đứa biểu hiện nó với cơ hội $p$, các đời con độc lập, nên theo quy tắc nhân cơ hội của tất cả chúng là $p^n$. Cơ hội để không đứa nào biểu hiện nó là $(1-p)^n$ theo cùng cách. Với một giá trị $k$ ở giữa, mỗi gia đình như vậy có cơ hội $p^k (1-p)^{n-k}$. Nhưng có vài gia đình khác nhau với đúng $k$ đứa thuộc dạng đó, mỗi gia đình cho một lựa chọn về việc $k$ nào trong $n$ đời con biểu hiện nó. Số lượng các lựa chọn đó là hệ số nhị thức $\binom{n}{k}$. Cộng chúng bằng quy tắc cộng cho ra quy luật.

::: definition def:binomial-distribution (Phân phối nhị thức)
**Phân phối nhị thức** cho cơ hội đếm được đúng $k$ lần thành công trong $n$ lần thử độc lập, khi mỗi lần thử thành công với cùng cơ hội $p$:
$$ P(k) = \binom{n}{k}\, p^{k} (1-p)^{n-k}, \qquad \binom{n}{k} = \frac{n!}{k!\,(n-k)!}. $$
Ở đây $\binom{n}{k}$ là số cách chọn $k$ lần thử nào trong $n$ lần thành công. Các cơ hội $P(0), P(1), \dots, P(n)$ cộng lại thành 1. Số đếm trung bình là $np$.
:::

Số đếm trung bình $np$ là số lượng kì vọng của @sec:expected-numbers, gặp lại cho một gia đình có kích thước cố định: trong một gia đình $n$, bạn mong đợi trung bình $np$ đứa thuộc dạng đó. Phân phối thêm vào điều mà trung bình che giấu, đó là một gia đình thực lệch khỏi $np$ rộng đến đâu. @fig:g1-03-binomial vẽ phân phối cho tám đời con của một phép lai ba trên một, nơi $p = 1/4$. Số đếm khả dĩ nhất duy nhất là hai, trung bình là $8 \times 1/4 = 2$, thế nhưng các số đếm một và ba gần như cũng phổ biến như thế, và cả không hay bốn cũng xảy ra thường xuyên. Chính độ trải, chứ không phải đỉnh đơn, mới là điều cốt yếu.

::: figure fig:g1-03-binomial {fig=g1-03-binomial width=0.85 alt="Một biểu đồ cột của phân phối nhị thức cho tám đời con, mỗi đứa nhăn với cơ hội một phần tư. Trục ngang là số đời con nhăn, từ 0 đến 8. Các cột dâng lên một đỉnh ở 2, đạt khoảng 0,31, với 1 và 3 gần cũng cao như thế ở khoảng 0,27 và 0,21, rồi tụt xuống: 0 ở khoảng 0,10, 4 ở khoảng 0,09, 5 ở khoảng 0,02, và 6, 7 và 8 quá nhỏ để thấy. Một đường nét đứt đánh dấu trung bình ở 2. Một ghi chú ghi trung bình là 2, nhưng một gia đình tám thực thường ở xa 2."}
Phân phối nhị thức cho $n = 8$ và $p = 1/4$, một gia đình tám từ một phép lai ba trên một. Trung bình là hai đời con nhăn, nhưng một số đếm một hoặc ba gần như cũng khả dĩ, và không hay bốn thì phổ biến. Một gia đình nhỏ tự nó cho bạn biết ít; độ trải này là lí do.
:::

::: example ex:g1-03-all-round (Một quả không có hạt nhăn nào)
Một cây lai tự thụ mang một quả năm hạt. Cơ hội để cả năm hạt đều trơn là bao nhiêu, khi cơ hội trơn là $p = 3/4$?

Cả năm trơn là trường hợp $k = 5$ của năm lần thử, nên theo quy tắc nhân, hoặc theo quy luật nhị thức với $\binom{5}{5} = 1$,
$$ \left(\tfrac{3}{4}\right)^{5} = \frac{243}{1024} = 0.24. $$
Vậy khoảng một quả năm hạt trong bốn không có hạt nhăn nào cả, dù hạt nhăn vẫn phổ biến trên khắp cả cây. Một người trồng mở một quả như vậy và không thấy hạt nhăn nào thì sẽ chẳng có lí do gì để nghi ngờ tỉ lệ ba trên một.
:::

::: example ex:g1-03-one-wrinkled (Đúng một hạt nhăn trong bốn)
Một quả giữ bốn hạt từ một cây lai tự thụ, nơi nhăn có cơ hội $p = 1/4$. Cơ hội của đúng một hạt nhăn là bao nhiêu?

Ở đây $n = 4$ và $k = 1$, và $\binom{4}{1} = 4$ cách chọn hạt nào là hạt nhăn:
$$ \binom{4}{1}\left(\tfrac{1}{4}\right)^{1}\left(\tfrac{3}{4}\right)^{3} = 4 \times \tfrac{1}{4} \times \tfrac{27}{64} = \frac{27}{64} = 0.42. $$
Vậy khoảng 42 quả trong một trăm giữ đúng một hạt nhăn, nhiều hơn bất kì số đếm đơn lẻ nào khác, thế nhưng vẫn ít hơn một nửa. Số lượng kì vọng ở đây là $np = 4 \times 1/4 = 1$, và một quả thực là số đếm khả dĩ nhất, nhưng nó còn lâu mới chắc chắn.
:::

Bài học mang sang phần còn lại của chương. Một tỉ lệ là một phát biểu về dài hạn. Bất kì một gia đình nhỏ nào cũng là một phép kiểm định tồi cho nó, vì độ trải nhị thức rộng khi $n$ nhỏ. Để kiểm định một tỉ lệ bạn muốn một số đếm lớn, nơi độ trải, đo như một phần chia của tổng số, co lại. Phép kiểm định chi bình phương của mục tiếp theo dành đúng cho điều đó: một số đếm lớn đơn lẻ, cân với tỉ lệ mà nó phải tuân theo.

::: check chk:g1-03-why-spread
Hai cây bố mẹ đều là lai, nên một phần tư con cái của chúng được mong đợi biểu hiện dạng lặn. Trong một gia đình bốn đứa, vì sao mong đợi thấy đúng một đứa con như vậy là sai? Hãy dùng phân phối nhị thức trong câu trả lời của bạn.
:::

::: check chk:g1-03-mean-np
Một gia đình có sáu đời con từ một phép lai ba trên một. Số trung bình của dạng lặn là bao nhiêu, và bạn lấy nó từ $n$ và $p$ như thế nào?
:::

::: check chk:g1-03-large-n
Vì sao một số đếm lớn là một phép kiểm định tỉ lệ tốt hơn một gia đình nhỏ, dù cả hai đều tuân theo cùng một quy luật nhị thức? Hãy nghĩ về độ trải như một phần chia của tổng số.
:::
