---
title: Công thức cho một cỗ máy
source: content/F6-programming-for-biologists/01-hello-cell/01-a-recipe-for-a-machine.md
source_hash: "b7407ab0"
translator: agent:f6-ch01
reviewed_by: ""
---

Nhỏ một giọt nước có nấm men bánh mì lên kính hiển vi, bạn sẽ thấy những tế bào trông như quả trứng nhỏ. Nhiều tế bào mang một chồi. Bạn muốn một người bạn ở thành phố khác vẽ một tế bào như thế, và bạn chỉ được gửi lời. Bạn viết:

1. Vẽ một hình tròn lớn.
2. Vẽ một hình tròn nhỏ.
3. Vẽ một chấm ở giữa.

Bạn biết mình muốn nói gì: tế bào mẹ, chồi nằm trên nó, nhân ở bên trong. Bây giờ hãy đọc lại ba dòng ấy như một người chưa từng thấy nấm men. Hình tròn nhỏ đặt ở đâu? Giữa của cái gì? @fig:f6-01-recipe cho thấy ba bức vẽ đều làm theo công thức, đúng từng chữ.

::: figure fig:f6-01-recipe {fig=f6-01-recipe width=1 alt="Ba bức vẽ cạnh nhau, làm theo cùng một công thức gồm một hình tròn lớn, một hình tròn nhỏ và một chấm. Ở hình a, điều bạn muốn nói, hình tròn nhỏ nằm trên hình tròn lớn như một chồi, và chấm nằm giữa hình tròn lớn. Ở hình b, hình tròn nhỏ nằm trong hình tròn lớn, và chấm nằm trong hình tròn nhỏ. Ở hình c, hai hình tròn cách xa nhau, và chấm nằm ở khoảng trống giữa chúng."}
Một công thức, ba bức vẽ. Bức nào cũng theo đúng ba dòng. Người viết nghĩ tới hình (a), nhưng lời của công thức cũng cho phép hình (b) và hình (c).
:::

Một người bạn đã quen với nấm men sẽ lấp các chỗ trống mà không cần nghĩ. Máy thì không có gì để lấp. Nó làm điều văn bản nói, theo thứ tự của văn bản, và không làm điều gì mà văn bản bỏ sót. Đó là toàn bộ khác biệt giữa một công thức cho người và một chương trình. *Chương trình* là một văn bản gồm các chỉ dẫn mà máy có thể thực hiện lần lượt từng cái một.

Vì vậy, công việc của người lập trình bắt đầu từ trước khi bật máy. Bạn lấy một việc vẫn làm không cần nghĩ, rồi nói từng bước bằng những lời không để lại lựa chọn nào. Với tế bào nấm men:

1. Vẽ một hình tròn rộng bằng bàn tay bạn.
2. Vẽ một hình tròn rộng bằng ngón cái của bạn. Nó chạm vào đỉnh của hình tròn thứ nhất từ phía ngoài.
3. Vẽ một chấm ở tâm của hình tròn thứ nhất.

Bây giờ bức nào cũng giống hình (a). Công thức dài hơn, và đó là cái giá phải trả. Đổi lại, ai cũng làm theo được, vào bất kì ngày nào, và bức vẽ ra như nhau. Bạn đã gặp mong muốn này ở phần phương pháp của một bài báo: hãy viết sao cho một người lạ có thể làm lại.

::: check chk:f6-01-gaps
Bản hướng dẫn cho một lớp học viết: "Cho nấm men vào nước đường rồi đợi. Sau đó đếm bọt khí." Hãy nêu ba điều mà một cỗ máy cần được dặn thêm.
:::

::: check chk:f6-01-order
Một người bạn đổi chỗ dòng 1 và dòng 2 của công thức tốt hơn. Một người có còn làm theo được không? Còn một cỗ máy mỗi lần chỉ đọc một dòng thì sao?
:::

Hoạt động tiếp theo vui nhất khi làm cùng một người bạn, và thường có nhiều tiếng cười. Nó cũng là bài học lập trình thật thà nhất mà không cần đến máy tính.

::: lab lab:f6-01-be-the-machine (Một người làm máy) {kind=activity kit=kitchen hazard=0 minutes=20 people=none}
*Câu hỏi.* Bạn có viết được công thức cho một bức vẽ, sao cho người làm theo đúng từng chữ vẽ ra điều bạn thấy không?

*Dự đoán của bạn.* Chọn một hình đơn giản của một sinh vật: một chiếc lá, một con cá, một cây nấm, một tế bào nấm men có chồi. Đoán xem công thức cần bao nhiêu dòng, và phải thử bao nhiêu lần thì bức vẽ mới đúng. Ghi cả hai con số lại.

::: safety
Hoạt động này không có nguy hiểm gì ngoài giấy và bút chì. Để bút chì xa tầm tay trẻ nhỏ.
:::

*Bạn cần.* Thêm một người, hai tờ giấy và hai cây bút chì.

*Các bước.*

1. Đừng cho người kia xem hình. Viết một công thức, mỗi dòng một chỉ dẫn.
2. Người kia là cỗ máy. Máy đọc một dòng, làm theo, rồi sang dòng tiếp theo. Nó không hỏi gì và không đoán gì. Khi một dòng có hai nghĩa, máy chọn nghĩa mà bạn không định nói.
3. Khi không làm được một dòng, máy dừng lại, đọc số của dòng và từ mà nó không theo được. Nó không nói gì thêm.
4. Đặt bức vẽ cạnh hình của bạn. Sửa một dòng của công thức, rồi cho chạy lại từ đầu trên một tờ giấy sạch.
5. Cứ thế cho đến khi bức vẽ đúng, rồi đổi vai.

*Điều cần quan sát.* Đếm số lần chạy, và ghi lại mỗi lần bạn đã sửa dòng nào. Chỗ trống nào bạn thấy ngay, và chỗ nào chỉ lộ ra khi bạn nhìn một bức vẽ lạ lùng?

*Cái gì có thể sai.* Máy tốt bụng quá và lấp chỗ trống giúp bạn. Hãy hẹn trước một dấu hiệu, chẳng hạn gõ xuống bàn, để báo rằng "công thức không nói điều đó".

*Tiếp theo.* Đưa công thức cuối cùng cho một người thứ ba chưa biết gì. Nếu bức vẽ đúng ngay lần chạy đầu, công thức của bạn đã sẵn sàng cho người lạ.
:::

Luật thứ 3 của cỗ máy cũng là luật của máy thật. Khi dừng lại, nó nêu một dòng và một từ. Bạn sẽ gặp một thông báo như thế trong @sec:an-error-message-is-a-letter, và nó sẽ bớt lạ vì bạn đã từng đóng vai nó.
