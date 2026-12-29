---
title: Hệ gene trong một tệp, những ý tưởng sai
source: content/F6-programming-for-biologists/08-sequences/08-genome-in-a-file-wrong-ideas.md
source_hash: "07988a9e"
translator: agent:f6-ch08
reviewed_by: ""
---

Hãy đọc từng ý tưởng, dừng lại, và nói xem nó sai ở đâu trước khi đọc tiếp.

::: misconception mis:f6-08-long-frame-is-a-gene (Một khung mở dài là một gene)
Trong 67 khung dài của phage, 21 khung không kết thúc tại codon dừng của một gene nào, và một trong số đó có 564 codon. Hai mạch phụ thuộc vào nhau, nên một gene thật có thể giữ cho mạch kia vắng codon dừng (@sec:open-frames-in-a-virus). Một gene cần thêm bằng chứng (@sec:frames-by-chance).
:::

::: misconception mis:f6-08-short-frame-is-nothing (Một khung mở ngắn thì không là gì cả)
Mười tám gene của bản ghi có ít hơn 100 codon, và gene ngắn nhất có 28. Một giới hạn là một cuộc mặc cả: giới hạn cao vứt bỏ các gene ngắn, còn giới hạn thấp để ngẫu nhiên lọt vào (@sec:open-frames-in-a-virus).
:::

::: misconception mis:f6-08-only-swap (Muốn có mạch kia, cứ đổi các chữ cái)
Đổi chữ thì được đúng các chữ cái nhưng sai chiều. Mạch kia chạy theo chiều ngược lại, nên bạn còn phải quay ngược cả hàng. Chương trình sai thậm chí còn vượt qua một bài kiểm thử, đó là quy tắc hai lần thì về lại lúc đầu (@sec:the-other-strand-by-program).
:::

::: misconception mis:f6-08-one-strand-has-the-genes (Mạch nằm trong tệp là mạch có các gene)
Trong 66 gene của bản ghi, 43 gene được đọc trên mạch của tệp và 23 gene trên mạch kia. Mạch nào nằm trong tệp là thói quen của những người làm ra nó. Vì thế hãy tìm trên cả hai mạch, và viết một dấu, + hoặc -, cạnh mỗi vị trí mà bạn báo cáo (@sec:open-frames-in-a-virus).
:::

