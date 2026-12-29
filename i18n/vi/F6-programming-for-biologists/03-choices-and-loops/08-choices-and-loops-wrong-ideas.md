---
title: "Rẽ nhánh và vòng lặp: các ý sai"
source: content/F6-programming-for-biologists/03-choices-and-loops/08-choices-and-loops-wrong-ideas.md
source_hash: "9c650938"
translator: agent:f6-ch03
reviewed_by: ""
---

Mỗi ý dưới đây đều có một lí do chính đáng đằng sau, và phần lớn những người viết chương trình đã từng tin một ý trong số đó.

::: misconception mis:f6-03-treats-all-fairly (Vòng lặp xử lí mọi hạt như nhau, nên kết quả là công bằng)
Đúng là mỗi hạt nhận cùng một câu hỏi. Nhưng cùng một câu hỏi sai cho tất cả là một kết quả sai cho tất cả. Khi các trường hợp xếp sai thứ tự, không hạt nào là hạt lớn, dù bạn lấy hạt nào (@sec:one-seed-one-question).
:::

::: misconception mis:f6-03-equals (Dấu = hỏi xem hai thứ có bằng nhau không)
Ở trường học, nó có nghĩa như vậy. Trong Go, `=` đặt một giá trị vào một ô, còn `==` mới là câu hỏi. Dòng `sum = sum + 5` là một mệnh lệnh chứ không phải một phát biểu (@sec:count-and-add-in-a-loop).
:::

::: misconception mis:f6-03-ran-so-right (Nó chạy tới cuối, nên vòng lặp đúng)
Một vòng lặp đi quá xa thì dừng lại kèm thông báo. Một vòng lặp bắt đầu trễ một chữ cái, hoặc một ô bị làm rỗng trong mỗi vòng, thì không để lại dấu hiệu nào. Hãy so với một trường hợp nhỏ làm bằng tay (@sec:one-step-too-many).
:::

::: misconception mis:f6-03-watches (Máy theo dõi điều kiện suốt mọi lúc)
Nó chỉ hỏi điều kiện trước mỗi vòng. Nếu điều kiện trở thành sai ở giữa một vòng, máy vẫn thực hiện phần còn lại của vòng đó. Vì vậy hạt đậu dừng ở 390,6 mg chứ không ở 390 (@sec:a-loop-that-waits).
:::
