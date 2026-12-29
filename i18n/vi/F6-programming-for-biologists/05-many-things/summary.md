---
title: Tóm tắt
source: content/F6-programming-for-biologists/05-many-things/summary.md
source_hash: "60581968"
translator: agent:f6-ch05
reviewed_by: ""
---

- Slice là một hàng các giá trị cùng kiểu, được đánh số từ 0. `append` cho một hàng dài hơn, `range` đi dọc theo nó, và một số vượt quá ô cuối làm chương trình dừng lại (@sec:a-list-of-species-in-a-slice).
- `clean := raw` cho một cái tên thứ hai của cùng một hàng. Muốn có bản sao thật, hãy dùng `make` và `copy`. Một đoạn như `week[5:7]` cũng dùng chung hàng ấy (@sec:two-slices-one-row-of-boxes).
- Map đi từ một cái tên tới một giá trị, và là công cụ để đếm từng loại. Nó không có thứ tự cố định. Một cái tên không có mặt cho số 0, và `ok` nói hàng ấy có hay không (@sec:a-map-from-name-to-count).
- Struct giữ các thông tin về một con vật trong một chiếc hộp, nên việc sắp xếp không tách chúng ra được. Hàm nhận một bản sao của nó, hoặc một con trỏ nếu phải đổi bản gốc (@sec:a-struct-for-one-animal).
- Slice gồm các struct là một bảng. Đọc bằng `for _, b := range`, sửa bằng `birds[i]`, và sắp xếp bằng một hàm nhỏ so sánh hai hàng (@sec:a-table-of-structs).
- `fitLine` biến công thức của đường bình phương tối thiểu thành một vòng lặp. Với cây cỏ trên 1 đến \qty{240}{m^2}, độ dốc là 0,333. Đọc ở \qty{25}{km^2}, đường thẳng sai hơn mười lần (@sec:species-and-area-by-program).
- Độ dốc phụ thuộc vào nơi chốn, nhóm sinh vật, khoảng đo và phương pháp (@sec:many-things-across-scales).

@fig:f6-05-summary đặt ba cách chứa cạnh nhau.

::: figure fig:f6-05-summary {fig=f6-05-summary width=1 alt="(a) Chiếc hộp nhỏ birds chỉ vào một hàng ba ô. (b) Một tấm thẻ với tree sparrow 4, spotted dove 2, great egret 1. (c) Một con chim cánh cụt Gentoo bên chiếc hộp có species, flipper và mass. Bên dưới là một hàng ba struct, và một mũi tên tới đường thẳng qua các chấm, liền nét trong khoảng đo và đứt nét bên ngoài."}
Cả chương trong một hình. Với mỗi cách chứa, hãy nói sai lầm nào xảy ra mà không báo gì.
:::

Bây giờ bạn có thể giữ các hàng của một bảng, đếm các loại trong đó, sắp xếp nó, và tìm một đường thẳng. Vậy là chương trình của tập này đã có phần giữa: từ nhiều hàng tới một câu trả lời kèm khoảng của nó.

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| slice giá trị | @sec:a-list-of-species-in-a-slice |
| map khoá và giá trị | @sec:a-map-from-name-to-count |
| struct | @sec:a-struct-for-one-animal |

## Kí hiệu

| Kí hiệu | Nghĩa | Ở đâu |
| --- | --- | --- |
| $x$ | một giá trị của phép đo trên trục ngang | @sec:species-and-area-by-program |
| $y$ | một giá trị của phép đo trên trục dọc | @sec:species-and-area-by-program |
| $b$ | độ dốc của đường thẳng bình phương tối thiểu | @sec:species-and-area-by-program |
| $a$ | tung độ gốc của đường thẳng bình phương tối thiểu | @sec:species-and-area-by-program |

## Nhớ lại

Gấp sách lại và trả lời trên giấy. Các câu hỏi trở về những chương trước, và hai câu cuối trở về Tập F4.

::: check chk:f6-05-recall
1. Máy làm gì với một chỉ dẫn còn bỏ ngỏ điều gì đó? (Chương 1.)
2. Vì sao 0,1 + 0,2 không in ra 0,3 khi được tính bằng các biến? (Chương 2.)
3. `for i := 0; i < 25; i++` làm bao nhiêu vòng? (Chương 3.)
4. Bạn viết ở đâu điều một hàm cho ra và khi nào nó thất bại? (Chương 4.)
5. Hãy nêu một lỗi về giá trị mà trình biên dịch tìm ra, và một lỗi mà nó không tìm ra. (Chương 2.)
6. Vì sao bạn giữ nguyên bản ghi gốc? (Tập F4.)
7. Ngoại suy là gì, và ở đó đường thẳng cho bạn biết điều gì? (Tập F4.)
:::
