---
title: Bài tập
source: content/F6-programming-for-biologists/10-pictures-of-data/exercises.md
source_hash: "17ec27ff"
translator: agent:f6-ch10
reviewed_by: ""
---

Hãy nói trước bức hình sẽ trông thế nào, rồi mới mở nó. Ba sao là một dự án nhỏ.

::: exercise exr:f6-10-place-by-hand {level=1 kind=computation}
Một trục đi từ 0 đến \qty{50}{mm} mưa và nằm trên giấy từ bước 40 đến bước 240.

1. Các giá trị 0, 10, 25 và 50 mm nằm ở đâu?
2. Một chấm nằm ở bước 200. Đó là bao nhiêu mưa?
3. Trục được dựng đứng lên, với 0 ở bước 240 và 50 ở bước 40. Bây giờ 10 mm nằm ở đâu?
:::

::: exercise exr:f6-10-draw-the-lines {level=1 kind=context}
Hãy làm máy. Vẽ bức hình này lên giấy kẻ ô.

`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 30">`

`<circle cx="10" cy="20" r="5"/>`

`<circle cx="30" cy="5" r="5"/>`

`<circle cx="38" cy="20" r="5"/>`

`</svg>`

1. Hình tròn nào nằm cao nhất trên trang?
2. Hình tròn nào bị mép giấy cắt, và nó mất bao nhiêu bề rộng?
:::

::: exercise exr:f6-10-read-the-cloud {level=1 kind=data}
Hãy nhìn @fig:f6-10-all-penguins.

1. Một con chim cánh cụt chưa rõ loài có cánh chèo dài 220 mm và khối lượng 5 300 g. Nhiều khả năng nó thuộc loài nào?
2. Một con khác có 192 mm và 3 700 g. Bạn nói được gì, và không nói được gì?
3. Con chim nặng nhất nặng bao nhiêu, và nó thuộc loài nào?
:::

::: exercise exr:f6-10-fifteen-times {level=1 kind=context}
Một người bạn nhìn ô (a) của @fig:f6-10-badly-and-well và nói: "Chim Gentoo nặng gấp khoảng 15 lần chim Adélie."

1. Những con số nào trong hình cho thấy điều đó sai?
2. Bạn của bạn đã so sánh cái gì?
3. Hãy viết một câu đúng có dùng cụm từ "gấp ... lần".
:::

::: exercise exr:f6-10-memory-of-a-photo {level=1 kind=estimation}
Một điện thoại chụp một tấm ảnh rộng 4 000 điểm ảnh và cao 3 000 điểm ảnh. Mỗi điểm ảnh có ba giá trị, và mỗi giá trị chiếm một byte.

1. Tất cả là bao nhiêu byte?
2. Tệp SVG của đàn chim cánh cụt có 34 340 byte. Tấm ảnh lớn gấp bao nhiêu lần?
3. Tệp JPEG của tấm ảnh có 4 triệu byte. Còn lại bao nhiêu phần của số byte? Cái gì đã bị bỏ đi?
:::

::: exercise exr:f6-10-one-value-axis {level=2 kind=context}
Một chương trình lấy cánh chèo ngắn nhất và dài nhất làm hai đầu của trục. Một hôm chỉ có một con chim được đo. Ở đây chương trình in chỗ của cánh chèo 181 mm của nó, rồi chỗ của 190 mm trên cùng trục ấy:

```text file=examples/F6/c10nan/session.txt region=run
$ go run .
x = NaN
x = +Inf
```

1. Phép chia nào cho kết quả thứ nhất, và phép chia nào cho kết quả thứ hai?
2. Chương trình chạy tiếp và ghi tệp SVG. Bạn sẽ thấy gì trong trình duyệt?
3. Trong trường hợp này `place` nên làm gì? (Chương 4, Hàm.)
:::

::: exercise exr:f6-10-missing-tick {level=2 kind=computation}
Một trục cho chiều dài của những hạt giống nhỏ cần các vạch chia ở 0,0, 0,1, 0,2 và 0,3 mm. Vòng lặp này đáng lẽ phải cho ra chúng, trong đó `tick at` là "vạch chia ở":

```go file=examples/F6/c10ticks/main.go region=fault
step := 0.1
for v := 0.0; v <= 0.3; v += step {
    fmt.Printf("tick at %.1f\n", v)
}
```

```text file=examples/F6/c10ticks/session.txt region=run
$ go run .
tick at 0.0
tick at 0.1
tick at 0.2
```

1. Vạch chia cuối bị thiếu. Điều gì ở Chương 2, Tên và số, giải thích chuyện đó?
2. `v < 0.35` có phải là một cách sửa tốt cho mọi trục không?
3. Hãy viết một vòng lặp đếm bằng số nguyên, và tính vạch chia từ số nguyên ấy.
:::

::: exercise exr:f6-10-text-picture {level=2 kind=data}
Một người khác đã viết những dòng này. `strings.Repeat("*", 3)` cho `***`.

```go file=examples/F6/c10heavy/main.go region=picture
count := map[int]int{}
for _, b := range birds {
    if b.species == "Gentoo" {
        count[int(b.mass)/500]++
    }
}
for k := 7; k <= 12; k++ {
    fmt.Printf("%4d %s\n", k*500, strings.Repeat("*", count[k]))
}
```

1. `int(b.mass)/500` cho gì với con chim 4 750 g và con chim 5 000 g?
2. Trong mỗi vòng của vòng lặp cuối, chương trình in ra gì? Đây là loại đồ thị nào của tập F4?
3. Các con số đằng sau những dấu sao là 1, 15, 40, 34, 29 và 4. Chúng có khớp với số chim Gentoo không?
4. Chương trình làm gì với một con chim 6 600 g? Bạn sẽ đổi dòng nào?
:::

::: exercise exr:f6-10-rule-for-green {level=2 kind=context}
`countGreen` cho một con số sai với ba tấm ảnh này. Hãy nói nó sai theo chiều nào, và bạn sẽ làm gì.

1. Chiếc lá nằm trên một tấm khăn trải bàn màu lục.
2. Một nửa chiếc lá nằm trong bóng bàn tay bạn. Ở đó, giá trị của cả ba màu giảm còn một phần tư.
3. Ở tấm ảnh thứ hai, máy ảnh ở gần chiếc lá hơn.
:::

::: exercise exr:f6-10-ruler-error {level=2 kind=estimation}
Bạn đo xem một điểm ảnh ứng với mấy milimét, và đọc được 3,3 mm thay vì giá trị đúng là 3,0 mm.

1. Chiều dài của một điểm ảnh bị lớn hơn bao nhiêu phần trăm?
2. Chiếc lá hôm thứ Hai có diện tích bao nhiêu theo số đo này, và lớn hơn bao nhiêu phần trăm?
3. Tỉ lệ phần lá bị ăn có sai theo không?
:::

::: exercise exr:f6-10-beyond-the-line {level=2 kind=data}
Một chiếc cốc chưa biết độ đậm cho độ hấp thụ 0,90. Đường thẳng của @fig:f6-10-dye-line có độ dốc 0,0605 cho mỗi thìa và bắt đầu ở 0,0008.

1. Đường thẳng cho bao nhiêu thìa?
2. Vì sao bạn không nên ghi con số ấy làm kết quả?
3. Bạn thay đổi chiếc cốc thế nào để đo được nó bằng cùng đường thẳng ấy?
:::

::: exercise exr:f6-10-shadow-on-one-side {level=2 kind=context}
Bóng của một chiếc tủ phủ lên các cốc 4, 5 và 6. Trong bóng, mỗi giá trị đỏ bằng 0,8 lần giá trị ở ngoài sáng.

1. Độ hấp thụ của ba cốc này bị lớn hơn bao nhiêu? Bạn có thể dùng $\log_{10} 0.8 = -0.097$.
2. Đường thẳng của năm cốc đã biết trở nên dốc hơn hay thoải hơn?
3. Trong năm lần lặp lại, bạn có thể xếp các cốc thế nào để bóng không phải lúc nào cũng rơi vào những cốc đậm?
:::

::: exercise exr:f6-10-strip-plot {level=3 kind=computation}
Hãy viết chương trình vẽ ô (c) của @fig:f6-10-badly-and-well, với cả ba loài và một vạch ngắn ở mỗi số trung bình.

1. Lập kế hoạch trên giấy. Bạn cần trục nào, và ba cột điểm nằm ở đâu?
2. Những con chim có khối lượng bằng nhau sẽ che nhau. Hãy dời mỗi dấu sang bên một chút, ví dụ theo số thứ tự của nó trong *slice*.
3. Hãy kiểm tra số dấu, và kiểm tra bằng tay chỗ của một con chim.
:::

::: exercise exr:f6-10-log-axis {level=3 kind=derivation}
Một mẻ nuôi vi khuẩn tăng từ 100 lên 100 000 tế bào. Trên một trục như của chúng ta, nó trông phẳng gần suốt thời gian. Trên một trục lôgarit, những bước bằng nhau trên giấy thay cho những hệ số nhân bằng nhau.

1. Gọi phần quãng đường là $s = \ln(v / a) / \ln(b / a)$, trong đó $a$ là giá trị ở đầu thấp và $b$ là giá trị ở đầu cao. Hãy chứng tỏ rằng $s = 0$ khi $v = a$ và $s = 1$ khi $v = b$.
2. Hãy chứng tỏ rằng khi $v$ lớn gấp mười, $s$ luôn tăng thêm cùng một lượng. Ở đây lượng ấy là bao nhiêu?
3. Hãy đổi `place` thành một hàm `placeLog`, và thử nó với 100, 1 000, 10 000 và 100 000 tế bào trên một trục từ 200 đến 50 trên giấy.
4. Trục này không cho thấy được những giá trị nào?
:::

::: exercise exr:f6-10-picture-of-your-own {level=3 kind=data}
Hãy vẽ một hình của dữ liệu do chính bạn đo, với một chương trình bạn viết từ dòng đầu đến dòng cuối. Hãy chọn thứ gì dễ đo và không cho thấy người nào khác, chẳng hạn chiều dài và chiều rộng của hai mươi chiếc lá.

1. Hãy nói trong một câu xem bức hình trả lời câu hỏi nào.
2. Viết bảng thành một tệp CSV, có đơn vị ở dòng đầu.
3. Viết chương trình với hai trục, mọi điểm và các đơn vị.
4. Đi qua bảy câu hỏi của @sec:the-same-data-badly-and-well, và ghi lại những gì bạn đã đổi.
:::
