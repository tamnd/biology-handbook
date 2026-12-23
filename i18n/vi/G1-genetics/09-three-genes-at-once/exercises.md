---
title: Bài tập
source: content/G1-genetics/09-three-genes-at-once/exercises.md
source_hash: 6307bb6d
translator: agent:g1-c1-09
reviewed_by: ""
---

Một sao nghĩa là một bài tập ngắn, và ba sao nghĩa là một dự án nhỏ. Với mỗi phép lai ba điểm, hãy hỏi lần lượt: những lớp nào là lớp bố mẹ, những lớp nào là trao đổi chéo kép, thứ tự là gì, và mỗi khoảng cách là bao nhiêu?

::: exercise exr:g1-09-two-not-enough {level=1 kind=context}
Một người bạn đã đo tần số tái tổ hợp giữa hai gene và nói: "Giờ tôi biết bản đồ rồi." Hãy nói vì sao hai gene cho một khoảng cách mà không cho một bản đồ, và một gene thứ ba thêm gì mà hai gene không thể cho một mình.
:::

::: exercise exr:g1-09-match {level=1 kind=context}
Ghép mỗi thuật ngữ với nghĩa của nó: lớp bố mẹ, trao đổi chéo kép, sự nhiễu, hệ số trùng hợp, hàm bản đồ.

1. Một giao tử được tạo với một trao đổi chéo ở cả hai khoảng cùng một lúc.
2. Một công thức biến một tần số tái tổ hợp thành một khoảng cách bản đồ.
3. Hai lớp phổ biến nhất của một phép lai ba điểm, giống các nhiễm sắc thể mà thể dị hợp ba đã bắt đầu.
4. Số trao đổi chéo kép quan sát trên số chờ đợi dưới độc lập.
5. Xu hướng của một trao đổi chéo làm giảm cơ hội của một cái khác ở gần đó.
:::

::: exercise exr:g1-09-find-order {level=1 kind=computation}
Trong một phép lai ba điểm của các gene $p$, $q$ và $t$, hai lớp phổ biến nhất là $p\,q\,t$ và $+\,+\,+$, và hai lớp hiếm nhất là $p\,q$ và $t$.

1. Hai lớp nào là các lớp bố mẹ, và hai lớp nào là các trao đổi chéo kép?
2. Gene nào nằm ở giữa? Làm sao bạn biết?
3. Hãy viết thứ tự của ba gene dọc theo nhiễm sắc thể.
:::

::: exercise exr:g1-09-full {level=2 kind=computation}
Một thể dị hợp ba về các gene $p$, $q$ và $t$ được lai với một thể kiểm lặn ba lần. Trong 2000 đời con tám lớp là:

| Lớp | Số đếm |
| --- | --- |
| $p\,q\,t$ | 843 |
| $+\,+\,+$ | 843 |
| $q\,t$ | 97 |
| $p$ | 97 |
| $p\,t$ | 57 |
| $q$ | 57 |
| $p\,q$ | 3 |
| $t$ | 3 |

1. Cho thứ tự của ba gene.
2. Tìm khoảng cách bản đồ của mỗi khoảng.
3. Tìm hệ số trùng hợp và sự nhiễu.
:::

::: exercise exr:g1-09-recombinant-classes {level=2 kind=context}
Lấy phép lai của @exr:g1-09-full, với thứ tự $p$, $t$, $q$.

1. Những lớp nào tái tổ hợp ngang qua khoảng $p$ đến $t$?
2. Những lớp nào tái tổ hợp ngang qua khoảng $t$ đến $q$?
3. Những lớp nào tái tổ hợp cho cặp ngoài, $p$ và $q$? Hãy giải thích vì sao các trao đổi chéo kép xuất hiện trong hai câu trả lời đầu của bạn nhưng không trong câu thứ ba.
:::

::: exercise exr:g1-09-outer-gap {level=2 kind=computation}
Vẫn với phép lai của @exr:g1-09-full.

1. Hãy tính tần số tái tổ hợp của cặp ngoài $p$ và $q$, đếm trực tiếp những đời con mà các allele $p$ và $q$ của chúng đã tách ra.
2. So sánh nó với tổng của hai khoảng cách khoảng. Vì sao phép đếm trực tiếp nhỏ hơn?
3. Hãy chỉ ra rằng phép đếm trực tiếp của bạn bằng $r_{1} + r_{2} - 2c\,r_{1}r_{2}$, dùng các khoảng cách và sự trùng hợp bạn đã tìm.
:::

::: exercise exr:g1-09-map-functions-calc {level=2 kind=computation}
Một phép lai hai gene cho một tần số tái tổ hợp 0.30.

1. Đọc như một khoảng cách thô, đó là bao nhiêu đơn vị bản đồ?
2. Đưa nó qua hàm Haldane $d = -\tfrac{1}{2}\ln(1 - 2r)$. Cho khoảng cách tính bằng đơn vị bản đồ.
3. Đưa nó qua hàm Kosambi $d = \tfrac{1}{4}\ln\!\left(\frac{1 + 2r}{1 - 2r}\right)$. Cho khoảng cách tính bằng đơn vị bản đồ, và nói trong ba con số bạn sẽ tin con số nào nhất và vì sao.
:::

::: exercise exr:g1-09-which-trust {level=2 kind=context}
Hai gene cho một tần số tái tổ hợp 0.05, và hai gene khác cho 0.35. Bạn biết sự nhiễu ở sinh vật này mạnh trên các khoảng cách trung bình.

1. Với cặp nào thì việc áp dụng một hàm bản đồ hầu như không quan trọng, và vì sao?
2. Với cặp kia, Haldane hay Kosambi sẽ cho khoảng cách mà bạn tin hơn? Hãy nói vì sao.
3. Hãy phát biểu quy tắc chung cho khi nào một hàm bản đồ đáng công.
:::

::: exercise exr:g1-09-derive-outer {level=3 kind=derivation}
Ba gene nằm theo thứ tự $a$, $c$, $b$. Khoảng I có tần số tái tổ hợp $r_{1}$, khoảng II có $r_{2}$, và phần trao đổi chéo kép là $f_{\mathrm{d}}$.

1. Hãy viết phần đời con tái tổ hợp ngang qua khoảng I theo các lớp trao đổi chéo đơn và trao đổi chéo kép, và làm tương tự cho khoảng II.
2. Cặp ngoài $a$ và $b$ tái tổ hợp cho các trao đổi chéo đơn của một trong hai khoảng nhưng không cho các trao đổi chéo kép. Hãy viết tần số tái tổ hợp ngoài $r_{ab}$ theo $r_{1}$, $r_{2}$ và $f_{\mathrm{d}}$.
3. Dùng $f_{\mathrm{d}} = c\,r_{1}r_{2}$, hãy chỉ ra rằng $r_{ab} = r_{1} + r_{2} - 2c\,r_{1}r_{2}$, và nói số hạng $2c\,r_{1}r_{2}$ đại diện cho gì.
:::

::: exercise exr:g1-09-half-ceiling {level=3 kind=derivation}
Một giao tử là tái tổ hợp đối với hai gene chỉ khi một số lẻ trao đổi chéo rơi vào giữa chúng.

1. Hãy giải thích vì sao một trao đổi chéo tạo một thể tái tổ hợp, hai tạo một thể bố mẹ, ba tạo một thể tái tổ hợp, và cứ thế.
2. Khi hai gene đi xa nhau, số trao đổi chéo giữa chúng lớn lên, và cơ hội của một số lẻ cùng cơ hội của một số chẵn đều tiến về một nửa. Hãy dùng điều này để nói vì sao tần số tái tổ hợp tiến về 0.5.
3. Hàm Haldane là $r = \tfrac{1}{2}(1 - e^{-2d})$. Hãy chỉ ra rằng nó cho $r \to 0.5$ khi $d$ lớn lên và $r \approx d$ với $d$ nhỏ, và nghịch đảo nó để được $d$ theo $r$.
:::

::: exercise exr:g1-09-design {level=3 kind=context}
Bạn có ba đột biến lặn mới ở một con ruồi, gọi là $1$, $2$ và $3$, mỗi cái sinh sản đúng giống, và bạn muốn biết thứ tự của chúng cùng các khoảng cách giữa chúng.

1. Hãy mô tả phép lai bạn sẽ dựng, gọi tên kiểu gene của mỗi bố mẹ và vì sao thể kiểm là lặn ba lần.
2. Hãy nói bạn sẽ đếm gì trong đời con, và bạn sẽ chọn ra các lớp bố mẹ và các lớp trao đổi chéo kép thế nào mà không cần biết trước thứ tự.
3. Hãy giải thích bạn sẽ lấy thứ tự, hai khoảng cách và sự nhiễu từ các phép đếm của bạn thế nào, và cỡ bao nhiêu đời con bạn sẽ muốn để một lớp trao đổi chéo kép hiếm không bị bỏ sót.
:::
