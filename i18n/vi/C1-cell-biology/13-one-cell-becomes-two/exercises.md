---
title: Bài tập
source: content/C1-cell-biology/13-one-cell-becomes-two/exercises.md
source_hash: 26d7077e
translator: agent:vi-c1-13
reviewed_by: ""
---

Một ngôi sao nghĩa là một bài ngắn, và ba ngôi sao nghĩa là một dự án nhỏ. Hãy viết các con số cùng đơn vị của chúng, và hỏi về mỗi kết quả: điều này có thể đúng với một tế bào sống không?

::: exercise exr:name-the-stages {level=1 kind=context}
Với mỗi tế bào, hãy gọi tên kì của nguyên phân, và nói manh mối nào quyết định điều đó.

1. Màng nhân đã mất, và các nhiễm sắc thể là các thanh chặt rải rác khắp tế bào, vài cái chưa bị một sợi bắt.
2. Các nhiễm sắc thể nằm thành một hàng duy nhất ngang qua giữa, mỗi cái bị các sợi từ cả hai đầu giữ.
3. Hai nhóm nhiễm sắc thể đang tách nhau về hai đầu.
4. Các nhiễm sắc thể vẫn ở bên trong một nhân nguyên vẹn nhưng đã cuốn thành các thanh ngắn.
:::

::: exercise exr:count-chromatids {level=1 kind=computation}
Một tế bào cơ thể ruồi giấm có 8 nhiễm sắc thể. Một tế bào cơ thể chó có 78.

1. Với mỗi loại, có bao nhiêu chromatid ngay sau pha S, trước nguyên phân?
2. Với mỗi loại, mỗi tế bào mới nhận bao nhiêu nhiễm sắc thể sau nguyên phân?
3. Một học sinh nói tế bào ruồi "có 16 nhiễm sắc thể sau khi nó sao DNA". Điều này sai ở đâu?
:::

::: exercise exr:phase-shares {level=1 kind=computation}
Một tế bào HeLa đi một vòng trong \qty{24}{h}: \qty{11}{h} ở G1, \qty{8}{h} ở S, \qty{4}{h} ở G2 và \qty{1}{h} ở M.

1. Bạn chờ đợi tìm thấy tỷ lệ nào của một đĩa lớn các tế bào này ở pha S tại một khoảnh khắc?
2. Tỷ lệ nào ở nguyên phân?
3. Bạn chụp ảnh 240 tế bào chọn ngẫu nhiên. Bạn chờ đợi bắt gặp khoảng bao nhiêu cái trong nguyên phân?
:::

::: exercise exr:two-roots {level=1 kind=data}
@fig:exr-two-roots cho thấy chỉ số nguyên phân đo được trong hai chóp rễ, A và B. Các con số được dựng ra cho bài này.

1. Đọc chỉ số nguyên phân trung bình của mỗi rễ.
2. Lấy nguyên phân là \qty{2}{h} ở cả hai, hãy ước lượng chiều dài của chu kì tế bào ở mỗi rễ.
3. Rễ nào đang phân chia nhanh hơn? Hãy nói làm sao bạn có thể biết từ chỉ số thôi, trước khi bạn tính ra chu kì.
:::

::: figure fig:exr-two-roots {fig=c1-13-exr-two-roots width=0.65 alt="Một biểu đồ với hai nhóm năm điểm mỗi nhóm. Nhóm A rải quanh một chỉ số nguyên phân 0.10, nhóm B quanh 0.04. Một cột đánh dấu trung bình của mỗi nhóm với sai số của nó. Các trung bình không chồng lên nhau."}
Chỉ số nguyên phân của năm chóp từ mỗi rễ trong hai rễ, trong @exr:two-roots.
:::

::: exercise exr:why-wait {level=1 kind=context}
Một tế bào đã xếp hàng mọi nhiễm sắc thể trừ một cái, cái này chỉ bị một cực bắt. Hãy giải thích trong ba câu vì sao tế bào nên chờ, và điều gì sẽ sai nếu nó tách bây giờ. Gọi tên lần kiểm tra làm nó chờ.
:::

::: exercise exr:label-figure {level=2 kind=data}
@fig:exr-labelled-mitosis cho thấy một tế bào động vật ở kì giữa với năm phần được đánh dấu bằng các chữ cái. Hãy ghép mỗi chữ cái với một tên: cực, thể động, nhiễm sắc thể gồm hai chromatid chị em, sợi thoi từ cực tới thể động, mặt phẳng kì giữa. Rồi nói, với sợi đó, điều gì sẽ xảy ra với chiều dài của nó ở kì sau.
:::

::: figure fig:exr-labelled-mitosis {fig=c1-13-exr-labelled-mitosis width=0.7 alt="Một tế bào động vật ở kì giữa với hai cực và các nhiễm sắc thể thành một hàng ngang qua giữa. Năm chữ cái A tới E chỉ vào: một cực, một sợi chạy từ một cực tới một nhiễm sắc thể, điểm trên một nhiễm sắc thể nơi sợi bám vào, một nhiễm sắc thể chữ X thành cặp, và đường dọc theo đó mọi nhiễm sắc thể được đặt."}
Một tế bào kì giữa với năm phần được đánh dấu, cho @exr:label-figure.
:::

::: exercise exr:spindle-drug {level=2 kind=context}
Một thuốc chặn các sợi thoi khỏi mọc hoặc co, nên các sợi không còn bắt được các nhiễm sắc thể. Một tế bào đang phân chia gặp thuốc này ở đầu nguyên phân.

1. Ở kì nào tế bào bị kẹt, và vì sao?
2. Điểm kiểm soát thoi đang làm việc. Nó làm gì ở đây?
3. Các thuốc như vậy được dùng chống vài ung thư. Vì sao một thuốc làm kẹt nguyên phân có thể hại các tế bào phân chia nhanh nhiều hơn các tế bào chậm?
:::

::: exercise exr:mitotic-index {level=2 kind=derivation}
Một pha kéo dài một thời gian $t$, và cả chu kì kéo dài $T$. Quần thể phân chia đều đặn, nên số của nó giữ nguyên.

1. Hãy chứng tỏ rằng phần tế bào bị bắt gặp ở pha đó là $f = t/T$.
2. Hãy sắp xếp lại để tìm $T$ từ một $f$ đo được và một chiều dài pha đã biết.
3. Một rễ có $f = 0.08$ cho nguyên phân, và nguyên phân kéo dài \qty{1.5}{h}. Hãy tìm $T$.
4. Hãy gọi tên một điều về một rễ thật phá vỡ giả định về một số giữ ổn định, và nói nó đẩy ước lượng của bạn theo hướng nào.
:::

::: exercise exr:broken-checkpoint {level=2 kind=context}
Ở một tế bào đột biến điểm kiểm soát thoi không làm việc: tế bào bắt đầu kì sau theo một bộ đếm giờ cố định, dù mọi nhiễm sắc thể đã được bắt hay chưa.

1. Qua nhiều lần phân chia, điều gì xảy ra với số nhiễm sắc thể trong các tế bào của dòng này?
2. Vì sao một tế bào với số nhiễm sắc thể sai thường gặp rắc rối?
3. Thí nghiệm của @ev:one-kinetochore dùng một tia laser, không phải một đột biến. Tia laser cho các nhà nghiên cứu làm được điều gì mà một đột biến không thể?
:::

::: exercise exr:onion-count {level=2 kind=data}
Một lớp học đếm các tế bào trong các chóp rễ hành và ghi lại, cho mỗi chóp, số tế bào ở mỗi kì.

| Chóp | Kì trung gian | Kì đầu | Kì giữa | Kì sau | Kì cuối |
| --- | --- | --- | --- | --- | --- |
| 1 | 178 | 18 | 6 | 3 | 5 |
| 2 | 205 | 15 | 7 | 2 | 6 |

1. Với mỗi chóp, hãy tìm chỉ số nguyên phân: tất cả các tế bào nguyên phân chia cho tất cả các tế bào.
2. Trong các tế bào nguyên phân, kì nào phổ biến nhất? Điều đó nói gì về việc kì đó kéo dài bao lâu so với các kì khác?
3. Lấy nguyên phân là \qty{2}{h}, hãy ước lượng chu kì từ trung bình của hai chóp.
:::

::: exercise exr:growing-correction {level=3 kind=derivation}
Trong một quần thể đang tăng trưởng có nhiều tế bào trẻ hơn tế bào già, vì mỗi tế bào phân chia được thay bằng hai. Một pha ở cuối chu kì vì vậy bị đếm thiếu theo quy tắc đơn giản $f = t/T$.

1. Với một quần thể tăng trưởng đều đặn, phần thật ở một pha ở cuối chu kì là $2^{t/T} - 1$, không phải $t/T$ đơn giản. Hãy tính phần thật cho vài tỉ số $t/T$, từ 0.5 xuống 0.05.
2. Hãy so sánh phần thật với $t/T$ đơn giản cho $t/T = 0.1$ và $0.05$. Mỗi cái cách $t/T$ đơn giản bao xa?
3. Với một rễ hành có nguyên phân là một phần mười của chu kì, quy tắc đơn giản nói sai chu kì bao nhiêu? Nó làm chu kì trông quá dài hay quá ngắn?
:::

::: exercise exr:film-a-division {level=3 kind=data}
Bạn quay một tế bào động vật từ kì đầu tới hai tế bào riêng rẽ. Các khung của @fig:opening-division được chụp mười phút một lần.

1. Từ chú thích, cả lần phân chia mất khoảng một giờ rưỡi. Nếu nguyên phân là \qty{1}{h} của chỗ này, phân chia tế bào chất mất bao lâu, đại khái?
2. Bạn muốn bắt gặp kì giữa, chỉ kéo dài vài phút. Nếu bạn chụp một tấm ảnh ở một thời điểm ngẫu nhiên trong \qty{90}{min}, cơ hội thô của bạn để bắt gặp nó là bao nhiêu, nếu kì giữa kéo dài \qty{5}{min}?
3. Vì sao quay phim là một cách tốt hơn để nghiên cứu các kì so với một tấm ảnh duy nhất, dù một chóp rễ đã ép cho thấy mọi kì cùng một lúc?
:::

::: exercise exr:design-s-before-m {level=3 kind=context}
Howard và Pelc cho thấy DNA được sao trong một cửa sổ tách khỏi nguyên phân, với một khoảng trống ở mỗi bên (@sec:the-cell-cycle). Giả sử bạn chưa biết điều này. Hãy thiết kế một thí nghiệm, dùng một nhãn mà một tế bào chỉ thu nhận trong lúc sao DNA của nó, để tìm ra liệu việc sao xảy ra trong nguyên phân hay ở một thời điểm riêng trước nó.

1. Bạn sẽ gắn nhãn cái gì, và bạn sẽ tìm cái gì?
2. Kết quả nào sẽ cho thấy việc sao và nguyên phân là riêng rẽ?
3. Kết quả nào sẽ cho thấy chúng xảy ra cùng nhau?
:::
