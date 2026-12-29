---
title: "Hàm: các ý sai"
source: content/F6-programming-for-biologists/04-functions/08-functions-wrong-ideas.md
source_hash: "af6551b9"
translator: agent:f6-ch04
reviewed_by: ""
---

Hãy đọc từng ý, dừng lại, và nói xem nó sai ở đâu trước khi đọc tiếp.

::: misconception mis:f6-04-it-changes-my-number (Hàm đã thay đổi con số của tôi)
Trông thì như vậy, vì hàm đã ghi một con số mới vào một ô trùng tên. Nhưng ô ấy là của hàm. Con số đi vào dưới dạng bản sao, và ô của bạn chỉ thay đổi khi chính bạn ghi vào nó, như trong `cells = divide(cells)` (@sec:what-a-function-may-change).
:::

::: misconception mis:f6-04-zero-means-nothing (Khi không có đáp án, hãy trả về 0)
Số không là một đáp án. Tỉ lệ bằng 0 nói rằng một trình tự không có G và không có C, và điều đó có thể đúng. Nếu cũng số 0 ấy còn nghĩa là "văn bản rỗng", thì về sau không ai phân biệt được hai chuyện này. Hãy trả về một lỗi kèm lí do (@sec:when-a-function-cannot-answer).
:::

::: misconception mis:f6-04-only-for-repeats (Chỉ khi cần dùng hai lần thì mới đáng viết hàm)
Không phải chép lại là một lí do. Còn một lí do nữa: cái tên. `cellsPerMl(52, 1)` cho người đọc biết chuyện gì đang diễn ra, còn `52 / 0.0001` thì không. Một phần có tên cũng có thể được kiểm tra riêng với một giá trị đã biết (@sec:functions-made-of-functions).
:::
