---
title: Dung lượng đệm và dải hữu ích
source: content/F2-chemistry-for-biology/15-buffers/04-buffer-capacity-and-the-useful-range.md
source_hash: 233a078b
translator: agent:f2-ch15
reviewed_by: ""
---

Một dung dịch đệm không phải là một kho vô đáy. Nó giữ pH chỉ cho tới khi một đối tác cạn, như @sec:how-the-pair-holds-the-line đã cho thấy. Hai câu hỏi theo sau. Một dung dịch đệm cho trước có thể nhận bao nhiêu acid hay base trước khi nó thất bại? Và trong dải pH nào thì một dung dịch đệm làm việc tốt nói chung? Các câu trả lời quyết định bạn chọn dung dịch đệm nào cho một việc.

Câu hỏi thứ nhất là về kích thước của kho. Ta đo nó bằng dung lượng đệm.

::: definition def:f2-15-buffer-capacity (Dung lượng đệm) {lean="none: một thuật ngữ hoá học, không phải một phát biểu toán học"}
**Dung lượng đệm** của một dung dịch là lượng acid mạnh hay base mạnh mà nó có thể nhận lấy cho một thay đổi [[ph>|pH]] cho trước. Một dung dịch đệm có dung lượng cao nhận một lượng thêm vào lớn với chỉ một thay đổi pH nhỏ. Dung lượng tăng theo tổng lượng của hai đối tác, và nó lớn nhất khi hai cái có mặt với lượng bằng nhau.
:::

Hai thứ đặt ra dung lượng. Thứ nhất đơn giản: dung dịch đệm giữ càng nhiều mỗi đối tác, nó càng nhận được nhiều acid hay base. Một dung dịch đệm làm ở $\qty{1}{mol/L}$ mỗi đối tác nhận gấp mười lần lượng thêm vào so với một dung dịch làm ở $\qty{0.1}{mol/L}$, cho cùng một thay đổi pH. Gấp đôi nồng độ và bạn gấp đôi kho ở cả hai phía.

Thứ hai là tỉ lệ của hai đối tác, và nó ít hiển nhiên hơn. Dung lượng lớn nhất khi base và acid bằng nhau, ở $\mathrm{pH} = \mathrm{p}K_\mathrm{a}$. Ở đó mỗi đối tác đều dồi dào, nên dung dịch đệm chống lại cú đẩy theo cả hai chiều tốt như nhau. Rời khỏi pKa và một đối tác trở nên khan hiếm. Một dung dịch đệm ở hai bậc trên pKa của nó, với base gấp trăm lần acid, hầu như không còn acid để nhận lấy một base được thêm vào. Nó gần như đã cạn ở một phía trước khi bạn bắt đầu. @fig:f2-15-buffer-capacity vẽ dung lượng theo pH.

::: figure fig:f2-15-buffer-capacity {fig=f2-15-buffer-capacity width=0.85 alt="Một đồ thị với pH dọc theo đáy và dung lượng đệm theo trục đứng. Một bướu đơn dâng lên tới một đỉnh và tụt xuống ở cả hai phía. Đỉnh nằm ngay trên điểm đánh dấu pKa trên trục ngang. Một dải tô bóng rộng một bậc pH ở mỗi phía của đỉnh, từ pKa trừ một tới pKa cộng một, được đánh dấu là dải hữu ích. Ngoài dải thì đường cong thấp, đánh dấu một đối tác quá khan hiếm. Đường cong là sơ đồ."}
Dung lượng đệm theo pH, cho một dung dịch đệm của một cặp liên hợp. Dung lượng đạt đỉnh ở nơi pH bằng pKa của acid, vì ở đó hai đối tác bằng nhau và cả hai dồi dào. Nó tụt xuống ở mỗi phía khi một đối tác trở nên khan hiếm. Dải tô bóng, từ một bậc dưới pKa tới một bậc trên, là dải hữu ích: trong nó dung dịch đệm vẫn giữ một nguồn dự trữ khá của cả hai đối tác. Đường cong là sơ đồ, vẽ để cho thấy hình dạng.
:::

Điều này cho một quy tắc làm việc đơn giản, dải hữu ích của một dung dịch đệm.

::: principle prin:f2-15-useful-range (Một dung dịch đệm làm việc trong vòng một bậc quanh pKa của nó) {scope="a buffer of a single weak acid and its conjugate base"}
Một dung dịch đệm chỉ giữ pH tốt trong vòng khoảng một bậc pH quanh pKa của acid yếu của nó, từ $\mathrm{p}K_\mathrm{a} - 1$ tới $\mathrm{p}K_\mathrm{a} + 1$. Qua dải này tỉ lệ base trên acid chạy từ 1 trên 10 tới 10 trên 1, nên cả hai đối tác đều dồi dào. Ngoài nó một đối tác dưới một phần mười đối tác kia, dung lượng ở phía đó nhỏ, và dung dịch đệm sớm thất bại. Để giữ một pH được chọn, hãy chọn một acid yếu có pKa gần pH đó.
:::

Vậy pKa là thứ đầu tiên bạn nhìn vào khi chọn một dung dịch đệm. Để giữ một dung dịch gần pH 7, bạn không chọn acid acetic, có pKa là 4,76. Ở pH 7, hơn hai bậc trên pKa của nó, hầu như không còn acid acetic. Bạn chọn một acid có pKa gần 7, như ion dihydrogenphosphate, có pKa là 7,2 [@flowers2019]. Hãy làm lựa chọn tới nơi.

::: example ex:f2-15-choose-buffer (Chọn một dung dịch đệm cho pH 7,4)
Bạn cần một dung dịch đệm để giữ một mẻ nuôi tế bào ở pH 7,4. Trong các acid dưới đây, cái nào làm nên dung dịch đệm tốt nhất ở pH đó, và theo tỉ lệ base trên acid nào?

- acid acetic, $\mathrm{p}K_\mathrm{a} = 4.76$;
- ion dihydrogenphosphate, $\mathrm{p}K_\mathrm{a} = 7.2$;
- ion ammonium, $\mathrm{p}K_\mathrm{a} = 9.25$.

pH đích 7,4 phải rơi trong vòng một bậc quanh pKa. Acid acetic, ở 4,76, acid hơn hẳn mức cần; ammonium, ở 9,25, base hơn mức cần. Ion dihydrogenphosphate, ở 7,2, chỉ cách 0,2 bậc, nên nó là lựa chọn đúng. Tìm tỉ lệ từ @eq:f2-15-hh:
$$ 7.4 = 7.2 + \log_{10}\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}, \qquad \log_{10}\frac{[\mathrm{A^-}]}{[\mathrm{HA}]} = 0.2, \qquad \frac{[\mathrm{A^-}]}{[\mathrm{HA}]} = 10^{0.2} \approx 1.6. $$
Vậy bạn trộn base, hydrogenphosphate, với acid, dihydrogenphosphate, theo tỉ lệ khoảng 1,6 trên 1. Tỉ lệ gần 1, nên dung dịch đệm nằm gần đỉnh dung lượng của nó, đó là điều bạn muốn.
:::

::: check chk:f2-15-capacity-peak
Ở pH nào thì dung lượng của một dung dịch đệm lớn nhất, theo pKa của acid của nó? Vì sao dung lượng lớn nhất ở đó?
:::

::: check chk:f2-15-double-conc
Bạn làm một mẻ thứ hai của cùng dung dịch đệm, nhưng với gấp đôi nồng độ mỗi đối tác. Dung lượng của nó so với mẻ thứ nhất ra sao, và pH của nó có đổi không?
:::

::: check chk:f2-15-pick-acid
Bạn phải giữ một dung dịch ở pH 9,0. Trong ba acid của @ex:f2-15-choose-buffer, bạn chọn cái nào, và vì sao?
:::
