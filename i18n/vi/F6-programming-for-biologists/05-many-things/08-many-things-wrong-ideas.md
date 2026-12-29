---
title: "Nhiều thứ cùng lúc: những ý nghĩ sai"
source: content/F6-programming-for-biologists/05-many-things/08-many-things-wrong-ideas.md
source_hash: "1aebc0fe"
translator: agent:f6-ch05
reviewed_by: ""
---

Hãy đọc từng ý, dừng lại, và nói xem nó sai ở đâu.

::: misconception mis:f6-05-assignment-copies (Sau `clean := raw`, tôi có một bản sao)
Với một số, một đoạn chữ và một struct có các trường như ở đây thì đúng. Với một slice, bạn có một cái tên thứ hai cho cùng một hàng, và chỗ sửa qua tên này hiện ra ở tên kia (@sec:two-slices-one-row-of-boxes). Map cũng như vậy. Nếu các giá trị gốc phải giữ nguyên, hãy dùng `make` và `copy`.
:::

::: misconception mis:f6-05-zero-means-none (Số đếm là 0, vậy là không có con nào)
Map cho số 0 với mọi cái tên không có hàng. Số 0 có thể nghĩa là "chúng tôi đã tìm và không thấy", hoặc "không ai ghi gì cả", hoặc "cái tên được gõ theo cách khác" (@sec:a-map-from-name-to-count). Hãy hỏi kèm `ok`, và nhìn vào danh sách các tên.
:::

::: misconception mis:f6-05-good-fit-good-forecast (Đường thẳng khớp tốt, vậy tôi đọc nó ở đâu cũng được)
Đường thẳng qua các ô vuông nằm gần 19 điểm mà vẫn sai hơn mười lần với cả vùng đất (@sec:species-and-area-by-program). Khớp tốt chỉ nói về khoảng đã đo. Hãy in khoảng ấy bên cạnh độ dốc.
:::
