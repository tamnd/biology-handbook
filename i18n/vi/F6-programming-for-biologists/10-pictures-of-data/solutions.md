---
title: Lời giải
source: content/F6-programming-for-biologists/10-pictures-of-data/solutions.md
source_hash: "bb98d66f"
translator: agent:f6-ch10
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f6-10-ready
1. Loài, chiều dài cánh chèo tính bằng mm và khối lượng cơ thể tính bằng g. `birds[0].mass` là khối lượng của con chim đầu tiên trong *slice*.
2. Phần cuối của một tệp có thể chỉ được ghi khi tệp được đóng. Nếu đĩa đã đầy, lỗi xuất hiện vào lúc đó.
3. Một *slice* các con chim, một danh sách có một dòng cho mỗi hàng bị bỏ ra, và một lỗi. Hai hàng không có chiều dài cánh chèo lẫn khối lượng cơ thể.
4. Khi giá trị thứ nhất tăng một đơn vị thì giá trị thứ hai trung bình tăng bao nhiêu.
:::

## Tự kiểm tra

::: answer chk:f6-10-gentoo-place
$222 - 170 = 52$ và $52 / 65 = 0.8$. Quãng đường trên giấy là $325 \times 0.8 = 260$, nên dấu chấm nằm ở $60 + 260 = 320$. Điểm giữa của trục là bước $(60 + 385) / 2 = 222.5$, nên dấu chấm nằm hẳn về bên phải.
:::

::: answer chk:f6-10-fourth-colony
Tâm nằm cao hơn `y` 95 là 10 đơn vị, và lên trên nghĩa là nhỏ hơn: `cy` là 85. Dòng ấy là `<circle cx="50" cy="85" r="4" fill="#B45309"/>`.
:::

::: answer chk:f6-10-what-is-missing
Cây đã lớn thêm bao nhiêu. "Độ lớn lên" không có đơn vị: nó có thể là 15 mm, 15 cm, 15 chiếc lá hay 15 phần trăm.
:::

::: answer chk:f6-10-count-the-triangles
124 dòng cho chim Gentoo, gồm 123 con chim và dấu của phần chú giải, và 69 dòng cho chim Chinstrap. Cùng với 152 dòng của chim Adélie, tổng là $345 = 342 + 3$.
:::

::: answer chk:f6-10-map-of-frogs
Một người đọc lẫn lộn đỏ với lục, và bất cứ ai cầm một bản sao màu xám. Cách sửa: dùng một màu, từ sáng cho ít đến tối cho nhiều.
:::

::: answer chk:f6-10-half-the-red
Ai bớt đi cùng một lượng lần nữa thì được $162.1 - (215.5 - 162.1) = 108.7$. Ai lấy cùng một tỉ lệ lần nữa thì được $162.1 \times 162.1 / 215.5 = 121.9$. Phẩm màu lấy đi một tỉ lệ, nên 121,9 là lời đoán tốt hơn. Cốc 3 chứa lượng phẩm màu gấp đôi cốc 2, và chương trình đọc được 123,3 trong cốc ấy.
:::

::: answer chk:f6-10-scale-bar
$100 / 3.9 = 25.6$, nên thanh ấy dài khoảng 26 mm.
:::

::: answer chk:f6-10-recall
1. Tính xem nó đã đi được mấy phần quãng đường giữa hai đầu, rồi đi đúng phần ấy trên giấy.
2. Ở góc trên bên trái. `y` tăng xuống dưới.
3. Một đường thẳng, các vạch chia, con số ở các vạch chia, và chữ có kèm đơn vị.
4. Vì dấu của những con chim có cùng hai con số nằm chồng lên nhau.
5. Màu không phải là dấu hiệu duy nhất, đọc được ở dạng xám, và đủ tương phản với giấy.
6. Mắt so sánh chiều dài của các cột, và một chiều dài chỉ có nghĩa là một lượng khi nó bắt đầu từ số 0.
7. Tấm ảnh có một số điểm ảnh cố định, mỗi điểm có ba con số cho đỏ, lục và lam. Đồ hoạ vector là một danh sách các hình.
8. Một đầu vào đã biết với một đáp số đã biết. Ở đây: hai đầu của trục và một giá trị tính bằng tay.
9. Hai nhóm, hoặc một giá trị lạ thường, hoặc có bao nhiêu con chim.
:::

## Bài tập

::: answer exr:f6-10-place-by-hand
1\. Ở 40, 80, 140 và 240. 2. 40 mm. 3. Ở 200.
:::

::: solution exr:f6-10-place-by-hand
Quãng đường trên giấy là $240 - 40 = 200$ bước cho 50 mm, tức là 4 bước cho mỗi mm. Giá trị 10 nằm ở $40 + 40 = 80$. Bước 200 cách điểm đầu $160$ bước, và $160 / 4 = 40$ mm. Trên trục đứng, 10 mm vẫn là một phần năm quãng đường, nhưng quãng đường bắt đầu ở 240 và dẫn lên trên: $240 - 40 = 200$.
:::

::: answer exr:f6-10-draw-the-lines
Hình tròn có `cy` 5 nằm cao nhất. Hình có `cx` 38 mất 3 trong 10 đơn vị bề rộng.
:::

::: solution exr:f6-10-draw-the-lines
`y` nhỏ thì nằm cao trên trang, nên hình tròn thứ hai cao nhất. Hình tròn thứ ba trải từ $38 - 5 = 33$ đến $38 + 5 = 43$. Tờ giấy hết ở 40, nên 3 trong 10 đơn vị của nó nằm ngoài.
:::

::: answer exr:f6-10-read-the-cloud
1\. Một con Gentoo. 2. Không phải Gentoo; Adélie hay Chinstrap thì còn để ngỏ. 3. Một con Gentoo nặng khoảng 6 300 g.
:::

::: solution exr:f6-10-read-the-cloud
Ở 220 mm chỉ có hình tam giác. Ở 192 mm và 3 700 g, hình tròn và hình vuông nằm lẫn vào nhau. Hình tam giác cao nhất nằm gần 6 300 g. Một bức hình in ra cho khối lượng chính xác đến khoảng 50 g, nên viết "6 287 g" thì không trung thực.
:::

::: answer exr:f6-10-fifteen-times
Các con số trên trục. Bạn ấy đã so sánh chiều dài của hai cột.
:::

::: solution exr:f6-10-fifteen-times
Đỉnh của hai cột ở 3 700 g và 5 100 g, và $5100 / 3700 \approx 1.4$. Một câu đúng: "Trung bình, chim Gentoo nặng gấp 1,4 lần chim Adélie."
:::

::: answer exr:f6-10-memory-of-a-photo
36 triệu byte, khoảng 1 000 lần tệp SVG, và tệp JPEG còn lại một phần chín.
:::

::: solution exr:f6-10-memory-of-a-photo
Có $4000 \times 3000 = 12$ triệu điểm ảnh, và ba byte cho mỗi điểm thành 36 triệu. Chia cho 34 340, ta được khoảng 1 050. Tệp JPEG có $4 / 36 = 1/9$ số byte. Cái đã bị bỏ đi là những khác biệt nhỏ mà mắt khó nhận ra.
:::

::: answer exr:f6-10-one-value-axis
0 chia cho 0 cho `NaN`, và 9 chia cho 0 cho `+Inf`. Hàm nên trả về một lỗi khi hai đầu bằng nhau.
:::

::: solution exr:f6-10-one-value-axis
Cả hai đầu đều là 181, nên `hi-lo` là 0. Với 181 thì `v-lo` cũng là 0, và 0 chia cho 0 là `NaN`, "not a number" (không phải là số). Trong tệp SVG có `cx="NaN"`. Trình duyệt mà chúng tôi thử không báo gì và đặt hình tròn ở `x` 0, sát mép trái của tờ giấy, nơi nó trông như một số đo. Khi `hi == lo`, hãy cho hàm trả về `fmt.Errorf("both ends of the axis are %g", lo)`, tức là báo rằng hai đầu của trục bằng nhau. Tốt hơn nữa, hãy tự chọn hai đầu, chừa một ít chỗ ở cả hai bên.
:::

::: answer exr:f6-10-missing-tick
Trong máy, ba lần 0,1 lớn hơn 0,3 một chút. Hãy đếm bằng số nguyên.
:::

::: solution exr:f6-10-missing-tick
Kiểu `float64` không giữ được 0,1 một cách chính xác. Sau ba bước, ô `v` chứa 0,30000000000000004, và số đó lớn hơn 0,3. Phép so sánh với 0,35 đưa vạch chia trở lại, nhưng mỗi trục lại cần một giới hạn mới. Số nguyên thì chính xác:

```go file=examples/F6/c10sol1/main.go region=repair
for i := range 4 {
    fmt.Printf("tick at %.1f\n", float64(i)/10)
}
```

Chương trình này đã được chạy và in đủ bốn vạch chia, từ 0,0 đến 0,3.
:::

::: answer exr:f6-10-text-picture
1\. 9 và 10. 2. Đầu thấp của một lớp 500 g và một dấu sao cho mỗi con chim: một biểu đồ tần số nằm nghiêng. 3. Có, 123. 4. Nó đếm con chim ấy mà không bao giờ cho thấy.
:::

::: solution exr:f6-10-text-picture
Phép chia hai số nguyên bỏ đi phần dư: 4 750 cho 9, và 5 000 cho 10. Vậy 9 thay cho mọi khối lượng từ 4 500 đến dưới 5 000 g. Tổng là $1 + 15 + 40 + 34 + 29 + 4 = 123$. Một con chim 6 600 g sẽ được đếm vào số 13, nhưng vòng lặp dừng ở 12, và không có gì báo cho ta biết. Hãy cho vòng lặp chạy đến lớp lớn nhất có xuất hiện.
:::

::: answer exr:f6-10-rule-for-green
1\. Quá nhiều. 2. Quá ít. 3. Diện tích quá lớn.
:::

::: solution exr:f6-10-rule-for-green
Tấm khăn cũng có điểm ảnh màu lục: hãy đặt chiếc lá lên giấy trắng. Trong bóng, mọi giá trị giảm còn một phần tư, và các hiệu của chúng cũng vậy. Với màu lục của chiếc lá, hiệu thô giữa lục và đỏ là 15 420, và một phần tư của nó là 3 855. Số đó nhỏ hơn 6 000, nên quy tắc bỏ qua các điểm ảnh này. Hãy chụp lại trong ánh sáng đều. Ở trường hợp thứ ba, chiếc lá phủ nhiều điểm ảnh hơn. Hãy đặt một cây thước vào mỗi tấm ảnh.
:::

::: answer exr:f6-10-ruler-error
10 phần trăm cho chiều dài, 21 phần trăm cho diện tích, và diện tích thành khoảng \qty{1634}{mm^2}. Tỉ lệ phần lá bị ăn vẫn đúng.
:::

::: solution exr:f6-10-ruler-error
$3.3 / 3.0 = 1.1$, nên chiều dài lớn hơn 10 phần trăm. Diện tích của một điểm ảnh là chiều dài nhân với chính nó, và $1.1 \times 1.1 = 1.21$. Chiếc lá hôm thứ Hai thành $150 \times 3.3 \times 3.3 = 1633.5$ milimét vuông thay vì 1 350. Cả hai ngày có cùng sai số, và nó triệt tiêu trong tỉ lệ $33 / 150 = 0.22$.
:::

::: answer exr:f6-10-beyond-the-line
14,9 thìa. Đường thẳng chỉ được đo đến 8 thìa. Hãy pha loãng cốc rồi đo lại.
:::

::: solution exr:f6-10-beyond-the-line
$(0.90 - 0.0008) / 0.0605 = 14.9$. Các cốc đã biết dừng ở 8, nên con số này nằm ngoài mọi thứ ta đã đo. Không ai biết đường thẳng có còn đúng ở đó không: đây là [[extrapolation|ngoại suy]]. Hãy trộn một phần của cốc với hai phần nước. Độ hấp thụ sẽ giảm xuống khoảng 0,30, ở giữa đường thẳng. Nhân kết quả với 3.
:::

::: answer exr:f6-10-shadow-on-one-side
Lớn hơn 0,097. Đường thẳng trở nên dốc hơn. Trong mỗi lần lặp lại, hãy chọn chỗ của các cốc một cách ngẫu nhiên.
:::

::: solution exr:f6-10-shadow-on-one-side
Giá trị đỏ nằm dưới mẫu của phân số, nên 0,8 lần giá trị ấy cộng thêm $-\log_{10} 0.8 = 0.097$ vào độ hấp thụ. Nó bằng chừng 1,6 thìa, vì $0.097 / 0.0605 = 1.6$. Hai cốc đậm nhất trong các cốc đã biết đi lên còn ba cốc nhạt thì không, nên đường thẳng dốc hơn. Hãy bốc thăm thứ tự của sáu cốc trước mỗi tấm ảnh, và ghi thứ tự ấy lại. Khi đó một cái bóng làm tăng độ trải thay vì gây sai lệch hệ thống. Tốt hơn nữa: hãy bỏ cái bóng đi.
:::

::: answer exr:f6-10-strip-plot
342 dấu và ba vạch, ở 3 700,7, 3 733,1 và 5 076,0 g.
:::

::: hint exr:f6-10-strip-plot
Một *map* từ loài đến `x` của cột điểm thế chỗ cho trục thứ hai. Hãy chép lại `drawBirds` và đổi dòng tính `px`. Để dời dấu một chút, `i%9` cho từ 0 đến 8 với số thứ tự `i` của con chim, nên `float64(i%9-4)*3` nằm giữa -12 và 12. Hàm `meanBy` của Chương 7 cho ba số trung bình.
:::

::: answer exr:f6-10-log-axis
Một giá trị lớn gấp mười đi thêm một phần ba quãng đường. Bốn con số nằm ở 200, 150, 100 và 50.
:::

::: hint exr:f6-10-log-axis
Hãy đặt $v = a$ và $v = b$ vào công thức và dùng $\ln 1 = 0$. Với phần thứ hai, hãy viết $\ln(10 v / a) = \ln 10 + \ln(v / a)$, nên $s$ tăng thêm $\ln 10 / \ln(b / a)$. Ở đây $b / a = 1000$, và $\ln 10 / \ln 1000 = 1/3$. Trong Go chỉ có phần quãng đường thay đổi:

```go file=examples/F6/c10sol2/main.go region=place-log
func placeLog(v, lo, hi, from, to float64) float64 {
    share := math.Log(v/lo) / math.Log(hi/lo)
    return from + share*(to-from)
}
```

Hàm này đã được chạy và cho đúng bốn chỗ ấy. Số không và các số âm không có lôgarit, nên chúng không có chỗ trên trục này.
:::

::: answer exr:f6-10-picture-of-your-own
Không có một bức hình đúng duy nhất.
:::

::: hint exr:f6-10-picture-of-your-own
Hãy bắt đầu với ba hàng dữ liệu do bạn bịa ra, và tính bằng tay một chỗ. Sau đó mới đọc tệp thật. Hãy cho một người chưa thấy dữ liệu xem bức hình. Những gì người ấy hiểu sai chính là danh sách những điều bạn cần sửa.
:::
