---
title: Cùng một hệ số mỗi năm
source: content/F5-mathematical-models-in-biology/02-discrete-steps/02-the-same-factor-each-year.md
source_hash: "3e5c0cd4"
translator: agent:f5-ch02
reviewed_by: ""
---

Mỗi con sếu trong đàn có một khả năng nhất định bị mất trước mùa đông sau, và một số con non trung bình nhất định. Giả sử hai con số này giữ nguyên từ năm này sang năm khác. Điều gì suy ra từ đó?

Hãy đưa $N_t$ ra ngoài từ mỗi số hạng của @eq:f5-02-books:
$$ N_{t+1} = N_t - d N_t + b N_t = (1 - d + b) N_t. $$

Phần trong ngoặc là một con số. Gọi nó là lambda:
$$ N_{t+1} = \lambda N_t, \qquad \lambda = 1 + b - d. $$ {#eq:f5-02-same-factor}

Nếu con non thay thế vừa đúng số chim mất đi thì $b = d$ và $\lambda = 1$, và đàn giữ nguyên. Trên 1 thì đàn tăng, dưới 1 thì đàn giảm.

::: example ex:f5-02-crane-factor (Hệ số của năm năm sếu)
Cộng số đếm của năm mùa đông từ 1996 đến 2000: $160 + 182 + 183 + 188 + 180 = 893$ con chim đã sống qua một bước. Đàn mất $73$ con và thêm $89$ con. Vậy tính trên mỗi con $d = 73/893 = 0.082$ và $b = 89/893 = 0.100$, và
$$ \lambda = 1 + 0.100 - 0.082 = 1.018. $$
:::

Bây giờ hãy chạy quy tắc bằng máy tính bỏ túi. Bắt đầu từ 160 và nhân với 1,018 hết lần này đến lần khác.

| Mùa đông | 1996 | 1997 | 1998 | 1999 | 2000 | 2001 | 2002 | 2003 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Quy tắc | 160 | 162,9 | 165,8 | 168,8 | 171,8 | 174,9 | 178,1 | 181,3 |
| Số đếm | 160 | 182 | 183 | 188 | 180 | 176 | 185 | 194 |

Đến năm 2001 quy tắc dừng gần số đếm, 174,9 so với 176. Đó không phải là thành công, vì $\lambda$ được làm ra từ chính những năm này. Hai năm tiếp theo là một phép thử nhỏ. Quy tắc nói 181 con cho năm 2003, và đã có 194 con.

Quy tắc còn cho 162,9 con chim, một số không tồn tại. Hãy đọc $N_t$ là trung bình của nhiều đàn có cùng các khả năng. Chương 12, Những con số nhỏ, nói về vận may của từng con chim.

## Nhiều bước một lúc

::: derivation der:f5-02-many-steps (Số đếm sau t bước) {lean="none: a short induction that the text does in full"}
Sau một bước số đếm là $\lambda N_0$, sau hai bước là $\lambda^2 N_0$. Giả sử sau $t$ bước nó là $N_t = \lambda^t N_0$. Điều này đúng với $t = 0$, vì $\lambda^0 = 1$. Thêm một bước nữa cho
$$ N_{t+1} = \lambda N_t = \lambda \times \lambda^t N_0 = \lambda^{t+1} N_0. $$
Vậy nếu nó đúng với một $t$ thì nó đúng với số kế tiếp. Nó đúng với 0, nên nó đúng với mọi bước về sau.
:::

Đó là sự [[geometric-increase>|tăng theo cấp số nhân]]: những bước thời gian bằng nhau, những hệ số bằng nhau.

Trên trục lôgarit, kiểu tăng này là một đường thẳng. @fig:f5-02-crane-line cho thấy cả 66 mùa đông theo cách này.

::: figure fig:f5-02-crane-line {fig=f5-02-crane-line width=1 alt="Trục ngang là các mùa đông từ 1938 đến 2025, trục đứng lôgarit là số chim từ 10 đến 1 000. Sáu mươi sáu chấm nằm rải quanh một đường thẳng đi từ 16 con năm 1941, ghi mỗi năm nhân với 1,041. Sau 2003 đường này là đứt nét và tới 470 năm 2025. Một ô vuông rỗng có thanh sai số đánh dấu cuộc khảo sát về sau, 540 con."}
Số đếm của 66 mùa đông trên trục lôgarit. Đường liền là quy tắc với hệ số 1,041 từ 16 con của năm 1941. Phần đứt nét là một dự báo không dùng gì sau năm 2003. Ô vuông là ước lượng cho mùa đông 2025, làm bằng một phương pháp khác, với khoảng tin cậy 95 phần trăm. Dữ liệu từ [@cwsfws2005; @fwscranes2026].
:::

::: example ex:f5-02-sixty-two-winters (Một hệ số cho 62 mùa đông)
Từ 1941 đến 2003 đàn đi từ $N_0 = 16$ đến $194$ con trong $t = 62$ bước. Nếu hệ số của mỗi năm đều như nhau thì $\lambda^{62} = 194/16 = 12.1$ (đã làm tròn). Lấy căn:
$$ \lambda = \left(\frac{194}{16}\right)^{1/62} = 1.041. $$
Thời gian nhân đôi là $\ln 2 / \ln 1.041 = 17$ năm, đã làm tròn.
:::

Các chấm nằm gần đường thẳng suốt 62 năm. Nhưng hệ số của từng năm một chạy từ 0,62 đến 1,33. Vậy quy tắc mô tả quãng đường dài, và nó không đoán trước được một năm riêng lẻ.

Dự báo cũng có một phép thử. Với 194 con năm 2003 và hệ số 1,041, quy tắc nói 470 con cho năm 2025, tức là $194 \times 1.041^{22}$. Mùa đông năm 2025 một cuộc khảo sát từ máy bay cho 540 con, với khoảng tin cậy 95 phần trăm từ 483 đến 609 [@fwscranes2026]. Dự báo nằm hơi thấp hơn khoảng đó. Nhưng cuộc khảo sát cộng thêm một ước lượng về những con chim không ai nhìn thấy, nên một phần chênh lệch có thể đến từ phương pháp.

Hệ số không thể cố định mãi. Với 1,041 mỗi năm, đàn sẽ vượt một triệu con trong khoảng 190 năm.

::: check chk:f5-02-which-lambda
Ba đàn có $\lambda = 0.9$, $\lambda = 1$ và $\lambda = 1.1$, và mỗi đàn bắt đầu với 100 con. Hãy cho số đếm của mỗi đàn sau hai năm.
:::
