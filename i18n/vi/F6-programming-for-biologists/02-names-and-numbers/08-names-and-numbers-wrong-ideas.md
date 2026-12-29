---
title: "Tên và số: những ý nghĩ sai"
source: content/F6-programming-for-biologists/02-names-and-numbers/08-names-and-numbers-wrong-ideas.md
source_hash: "88eaa970"
translator: agent:f6-ch02
reviewed_by: ""
---

Mỗi ý nghĩ dưới đây đến từ một người đã suy nghĩ về nó. Hãy nói nó sai ở đâu trước, rồi đọc tiếp.

::: misconception mis:f6-02-equals (Dấu = nói rằng hai vế bằng nhau)
Trong toán học thì đúng. Trong một chương trình, nó là một mệnh lệnh: tính vế phải, rồi đặt kết quả vào chiếc hộp ở vế trái. Vì vậy `eggs = eggs - 1` có nghĩa, và nghĩa của nó là một quả trứng đã mất. Muốn hỏi hai thứ có bằng nhau không, bạn viết `==`, và câu trả lời là `true` hoặc `false` (@sec:a-mass-in-a-named-box).
:::

::: misconception mis:f6-02-linked (Hai chiếc hộp luôn nối với nhau)
Sau `chicks := eggs`, nhiều người chờ `chicks` đổi theo khi `eggs` đổi. Nó không đổi. Máy đã chép giá trị một lần, vào lúc đó, rồi quên mất giá trị ấy từ đâu tới. Chiếc hộp chứa một con số không biết gì về các hộp khác. Bạn sẽ thử điều này trong bài tập đầu tiên (@sec:a-mass-in-a-named-box).
:::

::: misconception mis:f6-02-runs-right (Máy đã tính thì con số phải đúng)
Tỉ lệ bằng 0 cho một chiếc đĩa đầy cây con, năm kg đường cho một cốc nước, một số đếm vi khuẩn dưới số không: cái nào cũng đến từ một chương trình đã chạy không có thông báo gì. Trình biên dịch kiểm tra các kiểu. Nó không kiểm tra được một đơn vị, cũng không kiểm tra được bạn đã bao giờ thấy một con voi trong bình nuôi chưa. Việc đó là của bạn: đơn vị là gì, và câu trả lời có thể đúng không? (@sec:the-unit-in-the-name.)
:::

::: misconception mis:f6-02-more-digits (Càng nhiều chữ số thì con số càng tốt)
Máy đã in `0.30000000000000004` với 17 chữ số, và chiếc pipet chỉ bảo đảm cho chữ số đầu tiên. Các chữ số trong kết quả đến từ chiếc hộp, còn chất lượng của con số đến từ phép đo. Hãy in những gì bạn đã đo và không hơn (@sec:text-in-a-program).
:::

::: misconception mis:f6-02-floats-bad (Vì 0,1 không chính xác nên máy không dùng được cho khoa học)
Sai số của một `float64` là khoảng một phần $10^{16}$, và không phòng thí nghiệm nào có chiếc cân như thế. Bạn chỉ cần biết một điều về nó: hãy hỏi hai số đo có gần nhau không, chứ đừng hỏi chúng có bằng nhau không (@sec:why-a-tenth-surprises-you).
:::
