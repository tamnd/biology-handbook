---
title: Tách thành các thừa số
source: content/F1-biology-by-the-numbers/03-the-envelope/02-split-into-factors.md
source_hash: b5f5e679
translator: agent:f1-ch03
reviewed_by: ""
---

Nước đi đầu tiên của một ước lượng là tách đại lượng bạn muốn thành một tích các thừa số mà bạn có thể đoán từng cái. Một phép tách tốt biến một câu hỏi không thể trả lời thành vài câu hỏi dễ. Bạn không thể đoán số lá trên một cây trong một lần, nhưng bạn có thể đoán có bao nhiêu lá trên một nhánh con, bao nhiêu nhánh con trên một nhánh, bao nhiêu nhánh trên một cành, và bao nhiêu cành trên cây. Nhân bốn thừa số và bạn có số lá. Nghệ thuật là chọn những thừa số mà bạn có chút cảm giác về chúng, và giữ số của chúng ít.

Hãy lấy ví dụ chạy suốt của chương này: số lá trên một cây lớn vào mùa hè. Không ai đã đếm chúng, và không ai có thể đếm mà không tuốt trụi cái cây. Nhưng cái cây được dựng theo lớp, và mỗi lớp nhân lên lớp dưới nó.

$$ \text{lá} = \frac{\text{lá}}{\text{nhánh con}} \times \frac{\text{nhánh con}}{\text{nhánh}} \times \frac{\text{nhánh}}{\text{cành}} \times \frac{\text{cành}}{\text{cây}}. $$

Mỗi thừa số bên phải là một tỉ số bạn có thể hình dung: những chiếc lá tụm trên một nhánh con, những nhánh con toả từ một nhánh nhỏ, những nhánh vươn từ một cành lớn, và vài cành rời khỏi thân. @fig:f1-03-factor-tree vẽ phép tách thành một cái cây của riêng nó, đại lượng ở gốc và các thừa số đoán được là các nhánh.

::: figure fig:f1-03-factor-tree {fig=f1-03-factor-tree width=0.85 alt="Một sơ đồ hình một cái cây nằm nghiêng. Ở gốc bên trái là ẩn số, số lá trên một cây. Nó phân nhánh sang phải thành bốn thừa số viết dưới dạng tỉ số: lá trên một nhánh con, nhánh con trên một nhánh, nhánh trên một cành, và cành trên một cây. Một đường dưới bốn cái cho thấy chúng được nhân lại với nhau để cho ra gốc. Bên cạnh, nhỏ hơn, ví dụ đàn piano phân nhánh theo cùng cách: người, thành hộ, thành đàn piano, thành người lên dây."}
Tách ẩn số thành các thừa số. Đại lượng bạn muốn nằm ở gốc; các thừa số bạn có thể đoán là các nhánh. Mỗi cái là một tỉ số của một lớp so với lớp kế tiếp, và tích của chúng dựng lại cái toàn thể. Một phép tách tốt có ít thừa số, và mỗi cái là một thứ bạn có thể hình dung và đoán.
:::

Hai quy tắc làm cho một phép tách là một phép tách tốt. Thứ nhất, các thừa số nên là những thứ bạn có thể đoán, chứ không phải những bí ẩn nhỏ hơn. "Lá trên một nhánh con" là tốt, vì bạn có thể hình dung một nhánh con và đếm trong đầu; "lá trên một mét khối tán" là tệ hơn, vì bạn không có cảm giác về nó. Thứ hai, các đơn vị phải xâu lại sao cho mọi thứ triệt tiêu trừ đại lượng bạn muốn. Lá trên một nhánh con, nhân với nhánh con trên một nhánh, nhân với nhánh trên một cành, nhân với cành trên một cây, để lại đơn vị "lá trên một cây", chính là cái bạn hỏi. Nếu các đơn vị không triệt tiêu về đúng thứ, phép tách sai, và bạn đã bắt được lỗi trước khi đoán một con số nào. Đây chính là phép kiểm đơn vị bạn đã gặp ở Chương 2, giờ canh gác một ước lượng.

Một phép tách không duy nhất, và đó là một điểm mạnh. Bạn có thể thay vào đó đếm số lá qua tổng diện tích của chúng, hay đếm số đàn piano qua số tiền chi cho việc lên dây mỗi năm. Một phép tách thứ hai, khác, là cách tốt nhất để kiểm một ước lượng, như @sec:check-from-a-second-direction cho thấy. Lúc này, nhiệm vụ là làm một phép tách sạch và chuyển sang câu hỏi khó hơn: làm sao đoán mỗi thừa số một cách trung thực.

::: check chk:f1-03-name-factors
Bạn muốn ước lượng số lá cỏ trên một sân bóng đá. Hãy viết một phép tách thành hai hay ba thừa số mà bạn có thể đoán từng cái, và kiểm rằng đơn vị của chúng xâu lại thành "lá cỏ trên một sân".
:::

::: check chk:f1-03-bad-split
Vì sao "tế bào trên một kilôgam cơ thể, nhân với số kilôgam cơ thể" là một phép tách tốt hơn cho số tế bào trong một cơ thể so với "tế bào trên một cơ quan, nhân với số cơ quan", dù cả hai đều có đúng đơn vị?
:::
