---
title: Đọc R, những ý hiểu sai
source: content/F6-programming-for-biologists/15-reading-r/08-reading-r-wrong-ideas.md
source_hash: "a185cb4d"
translator: agent:f6-ch15
reviewed_by: ""
---

Mỗi ý dưới đây đều có một lí do hợp lí đằng sau. Hãy nói nó sai ở đâu trước khi đọc tiếp.

::: misconception mis:f6-15-tilde-is-equals (Dấu ngã là một dấu bằng)
Trong một cuốn sách toán thì nó có thể là thế, hoặc là dấu "gần bằng". Trong R, nó chia hai vai: vế trái được mô hình hoá theo vế phải (@sec:what-the-tilde-means). Nếu đổi hai vế cho nhau, bạn được một đường khác, với 65,5 g cho 1 mm thay vì 49,7.
:::

::: misconception mis:f6-15-star-multiplies (Dấu sao nhân hai cột với nhau)
Ở ngoài công thức thì đúng. Bên trong công thức, `flipper * species` xin cả hai cột và một độ dốc riêng cho mỗi loài (@sec:one-slope-or-three). Các dấu `+`, `-`, `*` và `^` ở đó đều mang nghĩa khác. Muốn tính toán bên trong một công thức, hãy bọc phép tính trong `I(...)` [@rformula2026].
:::

::: misconception mis:f6-15-row-is-slope (Hàng của một loài chứa độ dốc của loài ấy)
Bảng in một cái tên cạnh một con số, nên mắt nối chúng lại. Nhưng hàng `flipper:speciesGentoo` chứa 21,8, chênh lệch so với Adélie, còn độ dốc là 54,6 (@sec:one-slope-or-three). Trước hết hãy tìm xem nhóm nào là nhóm gốc. Đó là nhóm không có hàng nào.
:::

::: misconception mis:f6-15-no-message-no-loss (R không in thông báo thì không mất hàng nào)
`filter` bỏ hàng trong im lặng, và `lm` cũng bỏ mỗi hàng có lỗ hổng mà không đợi ai bảo. Đưa cho nó cả 344 hàng, nó khớp đường thẳng với 342. Hãy so số hàng trước và sau mỗi bước (@sec:a-data-frame-and-a-pipe).
:::

::: misconception mis:f6-15-same-number-right-question (Ba chương trình khớp nhau, vậy kết quả đúng)
Các chương trình thì đúng. Bảng và câu hỏi vẫn có thể sai, và cả ba dùng chung chúng (@sec:one-analysis-three-languages).
:::
