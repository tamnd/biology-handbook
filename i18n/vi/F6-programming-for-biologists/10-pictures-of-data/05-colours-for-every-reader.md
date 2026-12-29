---
title: Màu sắc cho mọi người đọc
source: content/F6-programming-for-biologists/10-pictures-of-data/05-colours-for-every-reader.md
source_hash: "88b2f6d5"
translator: agent:f6-ch10
reviewed_by: ""
---

Năm 1794, nhà hoá học John Dalton viết rằng ông nhầm màu đỏ tươi với màu lục, và màu hồng với màu lam. Ông cho rằng nguyên nhân là một chất lỏng màu lam trong mắt mình, và yêu cầu xem xét đôi mắt ấy sau khi ông mất. Chất lỏng đó trong suốt. Hai thế kỉ sau, DNA từ mô mắt được lưu giữ của ông đưa ra câu trả lời: ông thiếu một trong ba sắc tố mà phần lớn mọi người dùng để phân biệt màu [@hunt1995].

Trong các nhóm người gốc châu Âu, khoảng 8 trên 100 nam giới và 4 trên 1 000 phụ nữ lẫn lộn một số màu đỏ và màu lục [@birch2012]. Nếu chú giải của bạn ghi "đỏ là bệnh và lục là khoẻ", người đọc ấy không dùng được bức hình của bạn, và có thể sẽ không nói với bạn.

Ba màu của đàn chim cánh cụt có đạt không? Có ba phép thử.

**Phép thử thứ nhất: màu có phải là dấu hiệu duy nhất không?** Không. Hình tròn, hình vuông và hình tam giác vẫn khác nhau với mọi con mắt và trên mọi máy in. Đừng bao giờ để màu mang một thông điệp mà không có dấu hiệu thứ hai: một hình dạng, một chữ, một kiểu đường nét.

**Phép thử thứ hai: hình có dùng được ở dạng xám không?** Những dấu khác tông màu nhưng sáng như nhau sẽ thành cùng một màu xám.

**Phép thử thứ ba: dấu có nổi lên khỏi nền giấy không?** Màu vàng trên nền trắng thì ai cũng khó thấy. Độ chói (luminance) của một màu nói màu ấy sáng đến đâu, từ 0 cho màu đen đến 1 cho màu trắng. Độ tương phản (contrast) với giấy trắng là $1.05$ chia cho tổng của độ chói và $0.05$. Nó đi từ 1 cho trắng trên trắng đến 21 cho đen trên trắng. Các hướng dẫn cho trang web đòi ít nhất 3 cho mỗi phần của đồ thị mà người đọc cần đến, và 4,5 cho chữ nhỏ [@wcag2023]. Chương trình `examples/F6/c10contrast` tính cả hai cho màu lam, nâu, lục lam và vàng:

```text file=examples/F6/c10contrast/session.txt region=run
$ go run .
blue   luminance 0.107, contrast  6.7
brown  luminance 0.159, contrast  5.0
teal   luminance 0.230, contrast  3.7
yellow luminance 0.756, contrast  1.3
```

Lam, nâu và lục lam đạt. Màu vàng thì không.

## Màu sắc cho lượng

Cho tới giờ, một màu nói *cái nào*. Nó cũng có thể nói *bao nhiêu*. Có người đếm số lần ong ghé thăm một bụi cây đang nở hoa, mỗi ngày mười giờ trong năm ngày (một ví dụ với các con số bịa ra). Mỗi con số trong năm mươi số đếm trở thành một ô vuông: nhạt khi ít lần, đậm khi nhiều lần.

::: definition def:f6-10-colour-scale (Thang màu) {lean="none: a term of drawing, not a statement of mathematics"}
**Thang màu** gán cho mỗi giá trị của một khoảng một màu, sao cho những giá trị gần nhau có màu gần giống nhau. Với các lượng, một thang tốt đi từ sáng đến tối bằng những bước đều.
:::

Bạn đã có công cụ rồi. Một giá trị có thể có chỗ giữa hai màu, cũng như giữa hai đầu của một trục:

```go file=examples/F6/c10bees/main.go region=shade
// shade gives a colour between light blue for 0 visits and dark
// blue for most visits.
func shade(visits, most float64) string {
    red := place(visits, 0, most, 239, 30)
    green := place(visits, 0, most, 246, 58)
    blue := place(visits, 0, most, 255, 138)
    return fmt.Sprintf("rgb(%.0f %.0f %.0f)", red, green, blue)
}
```

Một màu có ba phần đỏ, lục và lam, mỗi phần từ 0 đến 255. Vì vậy `shade` hỏi `place` ba lần. Với 0 lần ghé thăm, nó cho `rgb(239 246 255)`, một màu lam nhạt, và với 20 lần là `rgb(30 58 138)`, một màu lam sẫm. Với 10 lần, nó đi được nửa đường ở mỗi phần: `rgb(134 152 196)`.

Thay cho thang này, nhiều chương trình đưa ra một dải cầu vồng, từ lam qua lục và vàng đến đỏ. Nó không có thứ tự nào mà mắt nhận ra: vàng có nhiều hơn lục không? Nó có một dải sáng đột ngột ở chỗ mà dữ liệu không có gì như vậy. Và một màu đỏ với một màu lục sáng như nhau trở thành một, với một người đọc như Dalton [@crameri2020]. @fig:f6-10-colours đem thử cả hai thang và ba dấu của chúng ta.

::: figure fig:f6-10-colours {fig=f6-10-colours width=1 alt="Những hình nhỏ xếp thành ba hàng và ba cột: như đã vẽ, như Dalton thấy, và thang xám. Hàng một: một hình tròn, một hình vuông và một hình tam giác; màu của chúng xích lại gần nhau nhưng hình dạng vẫn còn. Hàng hai: một lưới các ngày và các giờ theo thang cầu vồng; ở thang xám, giá trị cao nhất và những giá trị khác trông giống nhau. Hàng ba: cũng lưới ấy từ lam nhạt đến lam sẫm; ở mọi cột, các giờ giữa ngày đều đậm nhất."}
Cùng những bức hình ấy cho ba người đọc. Cột giữa được tính bằng một mô hình của con mắt thiếu một sắc tố, như mắt của Dalton [@machado2009]. Ở hàng dưới cùng, thông điệp còn nguyên trong mỗi cột: nhiều ong vào giữa trưa, và hầu như không có con nào vào ngày thứ ba.
:::

::: check chk:f6-10-map-of-frogs
Một bản đồ cho thấy số loài ếch ở mỗi huyện, từ đỏ cho ít đến lục cho nhiều. Hãy nêu hai người đọc, hoặc hai tình huống, mà bản đồ này không dùng được, và sửa nó bằng một câu.
:::
