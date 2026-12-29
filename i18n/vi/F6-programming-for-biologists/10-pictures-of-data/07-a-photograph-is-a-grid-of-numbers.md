---
title: Một tấm ảnh là một lưới con số
source: content/F6-programming-for-biologists/10-pictures-of-data/07-a-photograph-is-a-grid-of-numbers.md
source_hash: "3edfd51b"
translator: agent:f6-ch10
reviewed_by: ""
---

Một con sâu bướm sống trên một chiếc lá ở bậu cửa sổ nhà bạn. Bạn chụp một tấm ảnh vào thứ Hai và một tấm nữa vào thứ Năm. Chiếc lá có thêm một vết cắn ở mép và hai cái lỗ. Con sâu đã ăn bao nhiêu? Bạn có thể đặt giấy kẻ ô lên chiếc lá rồi đếm ô. Một tấm ảnh vốn đã là giấy kẻ ô rồi.

Phóng to một tấm ảnh đủ nhiều, bạn sẽ thấy những ô vuông nhỏ, mỗi ô một màu. Một ô như vậy gọi là điểm ảnh, tiếng Anh là *pixel*, ghép từ "picture element" (phần tử của bức hình). Mỗi điểm ảnh giữ ba con số, là lượng đỏ, lục và lam, như trong @fig:f6-10-photo-grid.

::: figure fig:f6-10-photo-grid {fig=f6-10-photo-grid width=1 alt="Ba hình. Thứ nhất, một chiếc lá xanh trên nền giấy nhạt, làm từ 24 nhân 14 ô vuông nhỏ, có một vết cắn ở mép trên và hai cái lỗ; một khung đánh dấu một phần nhỏ. Thứ hai, phần ấy được phóng to, bốn nhân ba ô vuông màu lục, lục nhạt và màu giấy. Thứ ba, một ô vuông màu lục với các con số của nó, đỏ 64, lục 124, lam 54. Dưới hình thứ nhất, x chạy sang phải và y chạy xuống dưới."}
Chiếc lá hôm thứ Năm là bịa ra: rộng 24 điểm ảnh và cao 14, để bạn đếm được. Một tấm ảnh chụp bằng điện thoại có hàng triệu điểm ảnh.
:::

Go có gói `image` cho việc này. Hàm `openPicture` trong `examples/F6/c10leaf` dùng gói ấy để mở một tệp, và cho một giá trị thuộc kiểu `image.Image`. Ta có thể hỏi giá trị này về màu ở một chỗ. Đây là ba điểm ảnh của chiếc lá hôm thứ Hai: một góc của tờ giấy, phần xanh của lá, và một đường gân.

```go file=examples/F6/c10leaf/pixel/main.go region=look
for _, at := range []image.Point{{0, 0}, {9, 4}, {9, 6}} {
    r, g, b, _ := picture.At(at.X, at.Y).RGBA()
    fmt.Println(at, "raw", r, g, b, "or", r/257, g/257, b/257)
}
```

```text file=examples/F6/c10leaf/session.txt region=pixel
$ go run ./pixel
size: (24,14)
(0,0) raw 59110 58853 57054 or 230 229 222
(9,4) raw 16448 31868 13878 or 64 124 54
(9,6) raw 36237 46517 25957 or 141 181 101
```

`RGBA()` cho bốn con số: đỏ, lục, lam, và một số cho độ đục của màu mà ta không cần đến. Các số thô (raw) đi từ 0 đến 65535 chứ không phải từ 0 đến 255 [@goimage2026]. Chia cho 257, bạn có thang mà bạn đã biết từ SVG, vì $65535 / 257 = 255$. Tờ giấy có ba con số lớn và gần bằng nhau, tức là gần như trắng. Như trong SVG, `y` tăng xuống dưới.

Điểm ảnh nào thuộc về chiếc lá? Quy tắc của chúng ta nói: điểm ảnh có giá trị lục cao hơn hẳn hai giá trị kia.

```go file=examples/F6/c10leaf/main.go region=count-green
// countGreen counts the pixels whose green value stands well
// above their red and their blue value.
func countGreen(picture image.Image) int {
    n := 0
    size := picture.Bounds()
    for y := size.Min.Y; y < size.Max.Y; y++ {
        for x := size.Min.X; x < size.Max.X; x++ {
            r, g, b, _ := picture.At(x, y).RGBA()
            if g > r+6000 && g > b+6000 {
                n++
            }
        }
    }
    return n
}
```

Vòng lặp ngoài đi qua các hàng từ trên xuống dưới, và vòng lặp trong đi qua các điểm ảnh của một hàng từ trái sang phải, như khi bạn đọc một trang sách. Một cây thước đặt cạnh chiếc lá đã cho ta biết một điểm ảnh ứng với một ô vuông 3 mm nhân 3 mm, tức là \qty{9}{mm^2}.

```text file=examples/F6/c10leaf/session.txt region=run
$ go run . monday.png thursday.png
monday.png   150 green pixels, 1350 mm²
thursday.png 117 green pixels, 1053 mm²
```

Vậy con sâu đã ăn $1350 - 1053 = 297$ milimét vuông, tức là 22 phần trăm chiếc lá hôm thứ Hai. Phần bị mất là 33 điểm ảnh, và bạn có thể dùng bút chì đếm chúng trong hình.

Con số 6000 trong quy tắc là do một người nhìn chiếc lá mà chọn. Một cái bóng, một chiếc lá vàng hay một mặt bàn màu lục cần một quy tắc khác. Vì vậy hãy xem những điểm ảnh nào đã được đếm, trước khi bạn tin vào số đếm.

::: pitfall pit:f6-10-jpeg-changes-numbers
Điện thoại lưu ảnh dưới dạng tệp JPEG. JPEG làm tệp nhỏ lại bằng cách bỏ đi những khác biệt mà mắt khó nhận ra, nhưng chương trình của bạn thì nhận ra. Chiếc lá hôm thứ Hai, lưu thành JPEG với chất lượng tốt, vừa và thấp, có 155, 165 và 112 điểm ảnh màu lục thay vì 150. Khi cần đo, hãy dùng chất lượng tốt nhất mà máy ảnh của bạn có, và giữ nguyên tệp đầu tiên, như bạn giữ một bảng thô.
:::

## Phẩm màu và máy ảnh

Rót phẩm màu thực phẩm xanh lam vào nước, nước trông có màu lam, vì phẩm màu nuốt ánh sáng đỏ. Càng nhiều phẩm, càng ít ánh sáng đỏ trở lại. Vì vậy giá trị đỏ của một tấm ảnh cho biết có bao nhiêu phẩm màu.

Phần phẩm màu đầu tiên cho một tỉ lệ nào đó của ánh sáng đỏ đi qua, giả sử ba phần tư. Phần thứ hai cho ba phần tư *của chỗ còn lại* đi qua, và phần thứ ba cũng thế. Sau hai phần, còn lại $0.75 \times 0.75 = 0.5625$ lượng ánh sáng, chứ không phải một nửa. Vì vậy giá trị đỏ không cho một đường thẳng theo lượng phẩm màu, nhưng lôgarit của nó thì có.

Các nhà hoá học gọi nó là độ hấp thụ: lấy giá trị đỏ của nước trong chia cho giá trị đỏ của chiếc cốc, rồi lấy lôgarit cơ số 10. Chiếc cốc nước trong là [[blank|mẫu trắng]]. Độ hấp thụ của nó là $\log_{10} 1 = 0$. Với cốc 5 dưới đây, nó là $\log_{10}(215.5 / 70.4) = 0.486$.

@fig:f6-10-dye-line cho thấy kế hoạch của bài thực hành. Năm cốc đã biết độ đậm cho một đường chuẩn, và đường ấy cho biết độ đậm của cốc thứ sáu.

::: figure fig:f6-10-dye-line {fig=f6-10-dye-line width=1 alt="Phía trên, một hàng sáu chiếc cốc trên giấy trắng với 0, 2, 4, 6 và 8 thìa dung dịch gốc, từ trong suốt đến lam đậm; cốc thứ sáu có dấu hỏi và màu lam vừa. Trong mỗi cốc có đánh dấu một ô vuông nhỏ. Phía dưới, một đồ thị với số thìa dung dịch gốc trong 10 thìa sang phải và độ hấp thụ từ 0 đến 0,5 lên trên. Năm điểm nằm sát một đường thẳng đi qua gốc. Một đường đứt nét đi từ 0,299 đến đường thẳng rồi xuống 4,92 thìa."}
Từ sáu chiếc cốc đến một con số. Dữ liệu mô phỏng. Bộ sách này chưa làm thử bài thực hành ấy.
:::

Chương trình lấy giá trị đỏ trung bình của một ô vuông 40 nhân 40 điểm ảnh trong mỗi cốc, bằng hai vòng lặp như của `countGreen`:

```go file=examples/F6/c10dye/main.go region=measure
stock := []float64{0, 2, 4, 6, 8} // spoons of stock in 10
left := []int{50, 162, 274, 386, 498, 610}
blank := meanRed(picture, left[0], 50, 40)
var absorbance []float64
for i := range left {
    red := meanRed(picture, left[i], 50, 40)
    a := math.Log10(blank / red)
    absorbance = append(absorbance, a)
    fmt.Printf("cup %d: red %5.1f, absorbance %.3f\n", i+1, red, a)
}
slope, start, err := fitLine(stock, absorbance[:5])
```

*Slice* `left` giữ mép trái của ô vuông trong mỗi cốc, tính bằng điểm ảnh. Bạn sẽ đặt sáu con số của mình vào đó. `absorbance[:5]` chỉ đưa năm cốc đã biết cho hàm `fitLine` của Chương 5. Khi in, `cup` là cốc, `red` là giá trị đỏ và `absorbance` là độ hấp thụ; dòng cuối nói cốc 6 chứa bao nhiêu thìa.

```text file=examples/F6/c10dye/session.txt region=run
$ go run . cups1.png
cup 1: red 215.5, absorbance 0.000
cup 2: red 162.1, absorbance 0.124
cup 3: red 123.3, absorbance 0.243
cup 4: red  93.6, absorbance 0.362
cup 5: red  70.4, absorbance 0.486
cup 6: red 108.3, absorbance 0.299
line: 0.0605 for each spoon, start 0.0008
cup 6 holds 4.92 spoons
```

Bức hình đằng sau những con số này là mô phỏng, với độ đậm thật là 5 thìa trong cốc 6, có những sai số nhỏ của chiếc thìa và nhiễu của máy ảnh. Năm bức hình của năm lần pha mới cho 4,92, 5,04, 4,89, 5,12 và 5,08 thìa.

::: lab lab:f6-10-dye-photograph (Bài thực hành với một tấm ảnh chụp phẩm màu) {kind=home kit=kitchen adult=true number=29 hazard=0 minutes=60 replicates=5 people=none control="cốc 1 với nước thường, tức là mẫu trắng"}
*Câu hỏi.* Có bao nhiêu phẩm màu xanh lam trong một chiếc cốc do người khác pha?

*Dự đoán của bạn.* Hãy nhìn sáu chiếc cốc, và trước khi đo, viết ra xem cốc 6 chứa mấy thìa dung dịch gốc.

::: safety
Chỉ dùng phẩm màu thực phẩm. Nó làm bẩn da, quần áo và gỗ, nên hãy mặc đồ cũ và làm trên một chiếc khay. Hãy dùng cốc nhựa, không dùng thuỷ tinh. Khi có trẻ em tham gia thì phải có người lớn ở đó. Đừng uống nước ấy, và hãy rửa cốc trước khi dùng lại để uống.
:::

*Bạn cần.* Phẩm màu thực phẩm xanh lam, nước, bảy chiếc cốc trong suốt cùng loại, một chiếc thìa, giấy trắng, một điện thoại hoặc máy ảnh, và chương trình `examples/F6/c10dye`. Trong ảnh không có người.

*Các bước.*

1. Pha dung dịch gốc: khoảng 10 giọt phẩm màu trong 200 mL nước. Khuấy đều.
2. Cho 0, 2, 4, 6 và 8 thìa dung dịch gốc vào các cốc từ 1 đến 5. Thêm nước cho đủ 10 thìa tất cả, rồi khuấy.
3. Quay mặt đi. Một người giúp cho từ 1 đến 8 thìa dung dịch gốc vào cốc 6, thêm nước cho đủ 10 thìa, viết con số ra giấy và giấu đi.
4. Đặt sáu chiếc cốc thành một hàng trên giấy trắng gần cửa sổ, tránh nắng chiếu thẳng, không để bóng hay ánh đèn phản chiếu lên chúng.
5. Chụp *một* tấm ảnh cả sáu cốc, thẳng từ trên xuống, không dùng đèn chớp. Máy ảnh chỉnh lại độ sáng cho mỗi tấm ảnh, nên đừng bao giờ so các cốc của hai tấm ảnh với nhau.
6. Mở tấm ảnh trong một chương trình xem ảnh có cho biết chỗ của con trỏ tính bằng điểm ảnh. Với mỗi cốc, tìm mép trái và mép trên của một ô vuông 40 nhân 40 điểm ảnh nằm trong phần nước.
7. Đặt các con số của bạn vào `left` và thay cho số 50 của mép trên, rồi chạy chương trình.
8. Làm lại các bước từ 2 đến 7 cho đủ năm lần, mỗi lần pha mới. Người giúp giữ nguyên số thìa.

| Tấm ảnh | Đỏ của cốc 1 | Đỏ của cốc 5 | Độ dốc cho mỗi thìa | Cốc 6, số thìa |
| --- | --- | --- | --- | --- |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

*Những con số nói gì.* Con số được giấu có nằm trong khoảng trải của năm giá trị của bạn không? Mắt bạn hay chương trình đoán gần hơn?

*Điều gì có thể sai.* Nếu cốc 5 trông gần như đen, hãy pha loãng dung dịch gốc. Nếu năm điểm bị cong, hãy tìm một cái bóng hoặc một chỗ phản chiếu. Máy ảnh lưu một con số tăng chậm hơn lượng ánh sáng, nên độ hấp thụ của bạn nhỏ hơn độ hấp thụ của một thiết bị phòng thí nghiệm. Điều đó không gây hại, vì mọi chiếc cốc đều ở trong cùng một tấm ảnh.

*Dọn dẹp.* Đổ nước màu xuống bồn rửa, rửa cốc và thìa, rồi lau bàn.

*Tiếp theo.* Hãy thử một phẩm màu đỏ. Bây giờ chương trình phải đọc giá trị nào?
:::

Eric Kehoe và Lee Penn đã cho sinh viên của mình đo phẩm màu thực phẩm xanh lam bằng điện thoại theo cách này [@kehoe2013].

::: check chk:f6-10-half-the-red
Cốc 2 có giá trị đỏ là 162,1 và cốc 1 là 215,5. Một chiếc cốc nữa chứa lượng phẩm màu gấp đôi cốc 2. Bạn chờ đợi 108,7 hay 121,9? Hãy nói cách nghĩ nào cho con số nào.
:::
