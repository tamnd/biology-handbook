---
title: Những ý sai về dịch bệnh
source: content/F5-mathematical-models-in-biology/10-epidemics/09-epidemics-wrong-ideas.md
source_hash: "dbd9d4c1"
translator: agent:f5-ch10
reviewed_by: ""
---

::: misconception mis:f5-10-weaker (Một đợt dịch kết thúc vì mầm bệnh yếu dần)
Mầm bệnh có thay đổi thật, và đó là một trong hai câu trả lời ngày xưa. Nhưng hồi kết không cần tới điều ấy. Trong mô hình, ngày nào mầm bệnh cũng như nhau, và đợt dịch vẫn kết thúc, vì càng ngày càng nhiều lần tiếp xúc gặp phải người an toàn. @sec:the-top-of-the-wave cho thấy chỗ quay đầu. Muốn biết một mầm bệnh *đã* thay đổi hay chưa, bạn phải xem xét chính mầm bệnh. Đường cong không nói cho bạn được.
:::

::: misconception mis:f5-10-everybody (Không ai giúp thì rốt cuộc mọi người đều mắc bệnh)
Trong mô hình với $R_0 = 2$, cứ năm người thì một người không bao giờ nhiễm, và chẳng ai che chở họ. @sec:the-final-size-of-an-outbreak nêu lí do. Với một căn bệnh có $R_0$ lớn, ý này gần với sự thật, nhưng khi ấy nó là một con số mà bạn tính được, không phải một định luật.
:::

::: misconception mis:f5-10-peak-over (Qua đỉnh dịch là hết nguy hiểm)
Ở đỉnh dịch, số người bệnh đang *lớn nhất*. Trong ngôi trường 1 000 người, 300 trong 800 ca nhiễm tới sau đỉnh. "Đang giảm" nghĩa là số người mắc ít hơn số người khỏi. Nó không có nghĩa là ít. Hãy xem lại @sec:the-top-of-the-wave.
:::

::: misconception mis:f5-10-r-speed (R0 lớn hơn là bệnh lây nhanh hơn)
$R_0$ đếm số ca sinh ra từ mỗi ca, và trong nó không có ngày nào. Sự nhanh chậm đến từ $\beta - \gamma$. Hai căn bệnh cùng có $R_0 = 2$ có thể nhân đôi trong ba ngày hoặc trong ba mươi ngày. Và $R_0$ không phải là một tính chất của mầm bệnh như chiều dài của nó: nó thuộc về mầm bệnh cùng với cách người ta sống với nhau (@sec:when-an-outbreak-can-grow).
:::

::: misconception mis:f5-10-fit-proof (Đường cong khớp, vậy mô hình đúng)
Đường cong cho số nam sinh nằm giường khớp với độ lệch 16 em, còn cũng mô hình ấy sai 235 em ở số đếm cuối cùng (@sec:a-good-fit-and-a-wrong-forecast). Đường cong cho Bombay thì khớp, và nó mang một nguyên nhân sai. Trước mỗi đường khớp hãy hỏi: nó nói gì về một con số mà nó chưa được thấy?
:::

::: misconception mis:f5-10-only-me (Miễn dịch chỉ che chở người có nó)
Khi 30 phần trăm có miễn dịch, trong 1 000 người có ít đi 439 người nhiễm, và 200 trong số đó không có miễn dịch (@sec:vaccination-in-the-model). Với những em bé còn quá nhỏ để tiêm vaccine, và với những người có bệnh nên không tiêm được, miễn dịch của người khác là bức tường.
:::
