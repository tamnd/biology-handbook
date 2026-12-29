---
title: Bài tập
source: content/G2-molecular-biology/12-small-rnas/exercises.md
source_hash: "aae19f98"
translator: agent:g2-ch12
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Bài nào dùng số đặt ra thì có nói rõ.

::: exercise exr:g2-12-which-strand {level=1 kind=context}
Với mỗi RNA, hãy nói bạn có chờ đợi những con giun co giật sau khi tiêm vào giun mẹ hay không. Gene ở đây là *unc-22*.

1. RNA có nghĩa tinh sạch.
2. RNA đối nghĩa tinh sạch.
3. Cả hai mạch, bắt cặp.
4. Cả hai mạch, bắt cặp, nhưng của một intron của *unc-22*.
5. Cả hai mạch, bắt cặp, của một gene của sứa.
:::

::: exercise exr:g2-12-write-the-target {level=1 kind=computation}
Một mạch dẫn đường có các chữ 5'-UUCACAUUGCCCAAGUCUCUU-3'. Hãy viết bản tin bắt cặp với nó từ đầu đến cuối, từ 5' đến 3'. Đánh dấu liên kết mà Argonaute2 cắt. Mỗi nửa bản tin còn giữ bao nhiêu chữ của chỗ này?
:::

::: exercise exr:g2-12-how-many-pieces {level=1 kind=computation}
RNA mạch kép cho *unc-22* có 742 cặp chữ.

1. Dicer cắt được nhiều nhất bao nhiêu mảnh 22 cặp từ nó?
2. Một tế bào giun nhận một phân tử dài, và mỗi mảnh có một mạch được giữ lại. Có bao nhiêu mạch dẫn đường khác nhau?
3. Vì sao các mạch dẫn đường khác nhau là điều tốt cho phép thử, và vì sao nó có thể là điều xấu?
:::

::: exercise exr:g2-12-half-a-seed {level=1 kind=computation}
MicroRNA miR-206 bắt đầu bằng 5'-UGGAAUGU-3'. Những đoạn bản tin nào sau đây, viết từ 5' đến 3', có một chỗ cho nó, và chỗ ấy thuộc loại nào trong bảng ở @sec:how-a-microrna-finds-its-message?

1. GGACAUUCCAGG
2. GGACAUUCCUGG
3. GGCCAUUCCAGG
4. GGACCUUACAGG
:::

::: exercise exr:g2-12-four-relatives {level=1 kind=data}
Bốn RNA nhỏ của *C. elegans* [@kozomara2019], từ 5' đến 3':

- *let-7*: UGAGGUAGUAGGUUGUAUAGUU
- miR-48: UGAGGUAGGCUCAGUAGAUGCGA
- miR-84: UGAGGUAGUAUGUAAUAUUGUAGA
- miR-241: UGAGGUAGGUGCGAGAAAUGA

1. Tính từ đầu 5', bao nhiêu chữ giống nhau ở cả bốn?
2. Chúng tìm chỗ khớp hạt giống nào?
3. Giả sử một con giun thiếu gene của miR-48 trông gần như bình thường. Hãy nêu một lí do.
:::

::: exercise exr:g2-12-chance-of-a-site {level=2 kind=computation}
Phần cuối của bản tin *lin-14* có 1 604 chữ: 420 A, 375 C, 201 G và 608 U.

1. Bạn chờ đợi bao nhiêu UCAGG do ngẫu nhiên, nếu bốn chữ thường gặp như nhau?
2. Giờ hãy dùng tỉ lệ thật của các chữ. Bạn chờ đợi bao nhiêu?
3. Có tám chỗ. Bạn có nghĩ ngẫu nhiên đã tạo ra chúng không?
:::

::: exercise exr:g2-12-one-more-control-group {level=2 kind=estimation}
Bạn xử lí những cây với một gene đáng lẽ không làm gì, và không cây nào trong 60 cây hoá trắng.

1. Giả sử cách xử lí làm một tỉ lệ $p$ số cây hoá trắng. Với $p$ nào thì xác suất không thấy cây trắng nào trong 60 cây vẫn còn là 5 phần trăm?
2. Hãy chứng tỏ rằng $p$ này vào khoảng $3/n$ với $n$ cây. (Dùng $\ln 0.05 \approx -3$.)
3. Bạn cần bao nhiêu cây để nói được rằng tỉ lệ ấy dưới 1 trên 1 000?
:::

::: exercise exr:g2-12-a-few-molecules {level=2 kind=estimation}
Một tế bào có 5 000 bản của một bản tin và nhận 10 Argonaute đã nạp mạch dẫn đường. Mỗi Argonaute cần \qty{2}{min} để tìm một bản tin, cắt nó và buông ra. (Các con số đặt ra.)

1. Mất bao lâu thì mọi bản tin đều đã bị cắt, nếu không có bản tin mới nào được làm ra?
2. Giờ thì tế bào làm ra 20 bản tin mới mỗi phút. Điều gì xảy ra? Tế bào cần ít nhất bao nhiêu Argonaute để không bị tụt lại?
:::

::: exercise exr:g2-12-mixed-tube {level=2 kind=context}
Bạn tiêm "RNA đối nghĩa tinh sạch", và gene im đi. Bạn ngờ rằng trong đó có một ít mạch kép. Có một enzyme chỉ cắt RNA mạch đơn, và một enzyme khác chỉ cắt RNA mạch kép. Hãy lập một phép thử với bốn ống, và nói bạn chờ đợi gì ở mỗi ống nếu bạn đúng.
:::

::: exercise exr:g2-12-two-places {level=2 kind=computation}
Một protein phát sáng có hai chỗ cho một microRNA ở phần cuối bản tin của nó. (Các con số đặt ra.)

| Bản tin | Ánh sáng |
| --- | --- |
| không còn chỗ nào | 100 |
| chỉ chỗ thứ nhất | 60 |
| chỉ chỗ thứ hai | 70 |
| cả hai chỗ | 25 |

1. Bạn chờ đợi bao nhiêu ánh sáng khi có cả hai chỗ, nếu mỗi chỗ tác dụng riêng?
2. Hai chỗ có giúp nhau không? Giúp gấp bao nhiêu lần?
3. Hai chỗ cách nhau 20 chữ. Phép thử nào cho bạn biết khoảng cách ngắn ấy có quan trọng không?
:::

::: exercise exr:g2-12-an-extra-loss {level=2 kind=derivation}
Một bản tin được làm ra với tốc độ $s$ và mất đi với hằng số $k$. Các RNA nhỏ thêm một cách mất thứ hai với hằng số $c$.

1. Hãy chứng tỏ rằng mức của nó giảm đi theo hệ số $k/(k + c)$.
2. $c$ nào cho một mức thấp hơn 50 lần?
3. Hai bản tin có cùng $c$. Một bản tin sống lâu, còn bản tin kia mất nhanh dù không có RNA nhỏ nào. Bản tin nào mất tỉ lệ lớn hơn?
:::

::: exercise exr:g2-12-which-end-is-kept {level=2 kind=context}
Một mảnh kép ngắn có hai mạch sau. Mỗi đầu 3' có hai chữ thò ra.

- Mạch 1: 5'-AAUAUCGGCAUUGCACGGCUU-3'
- Mạch 2: 5'-GCCGUGCAAUGCCGAUAUUUU-3'

1. Hãy nhìn bốn cặp ở đầu 5' của mỗi mạch. Đầu nào mở ra tốn ít sức hơn?
2. Argonaute thường giữ mạch nào hơn?
3. Bạn muốn mạch 2 làm mạch dẫn đường. Bạn được đổi một chữ của mạch 1. Bạn làm gì?
:::

::: exercise exr:g2-12-rice-in-the-blood {level=2 kind=context}
Một bài báo viết: "Chúng tôi tìm thấy một microRNA của lúa trong máu của những người ăn cơm." Bạn ngờ rằng nó không đến từ bữa ăn, và nó không làm gì trong cơ thể. Hãy nêu ba đối chứng mà bạn muốn thấy.
:::

::: exercise exr:g2-12-a-repair-in-two-steps {level=3 kind=context}
Bạn nghĩ rằng chữ 5 của một microRNA bắt cặp với một chữ của một bản tin. Nếu bạn đổi chữ ấy trong bản tin, sự điều khiển mất đi. Nhưng thay đổi đó cũng có thể đã phá hỏng chỗ đậu của một protein nào đó.

Hãy lập một bộ bốn loại giun hoặc tế bào để quyết định. Hãy nói bạn chờ đợi gì ở mỗi loại theo cả hai ý, và loại nào trong bốn loại quan trọng nhất. Bạn làm gì với những đích khác của microRNA?
:::

::: exercise exr:g2-12-scan-two-messages {level=3 kind=data}
Hãy dùng bộ dữ liệu `lin-4-and-lin-14`. Nó chứa phần cuối các bản tin *lin-14* của *C. elegans* (1 604 chữ) và *C. briggsae* (1 400 chữ).

1. Hãy tìm mọi chỗ khớp với vùng hạt giống của *let-7*, UACCUC, ở cả hai, bằng tay hoặc bằng một chương trình ngắn.
2. Bạn chờ đợi bao nhiêu chỗ do ngẫu nhiên ở mỗi loài?
3. Hãy so sánh các chỗ ở hai loài giun. Hãy nhìn cả mười chữ ở mỗi bên. Những chỗ nào có vẻ được giữ lại?
4. Hãy viết nửa trang: *lin-14* có phải cũng là một đích của *let-7* không?
:::
