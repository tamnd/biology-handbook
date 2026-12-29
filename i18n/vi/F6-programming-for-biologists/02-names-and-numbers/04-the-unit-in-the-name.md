---
title: Đơn vị nằm trong tên
source: content/F6-programming-for-biologists/02-names-and-numbers/04-the-unit-in-the-name.md
source_hash: "f1723f8c"
translator: agent:f6-ch02
reviewed_by: ""
---

Nấm men bánh mì (*Saccharomyces cerevisiae*) ăn đường và thổi bọt khí. Để có một buổi chiều đầy bọt khí, bạn cần một cốc nước đường, \qty{250}{mL}, và công thức ghi \qty{20}{g} đường cho mỗi L. Phải cân bao nhiêu đường?

Trong đầu, bạn tính thế này: \qty{1}{L} cần \qty{20}{g}, một cốc là một phần tư của \qty{1}{L}, vậy là \qty{5}{g}. Đó là khoảng một thìa cà phê. Bây giờ là một chương trình viết vội:

```go file=examples/F6/c02medium/main.go region=program
func main() {
    sugar := 20.0
    volume := 250.0
    fmt.Printf("weigh %.1f g of sugar\n", sugar*volume)
}
```

```text file=examples/F6/c02medium/session.txt region=run
$ go run .
weigh 5000.0 g of sugar
```

Năm kg đường cho một cốc nước! @fig:f6-02-sugar vẽ cả hai câu trả lời theo cùng một tỉ lệ.

::: figure fig:f6-02-sugar {fig=f6-02-sugar width=0.95 alt="Một chiếc cốc 250 mL, một viên đường bé xíu 5 g, và một khối đường 5000 g cao hơn gấp đôi chiếc cốc."}
Chiếc cốc và hai câu trả lời, vẽ theo cùng một tỉ lệ. Một khối lập phương \qty{5}{g} đường rộng bằng đầu ngón tay. Một khối \qty{5000}{g} thì không bỏ vào cốc được, mà chiếc cốc lại bỏ lọt vào nó.
:::

Phép tính đúng: 20 nhân 250 là 5000. Các kiểu cũng đúng. Nhưng 20 là số của mỗi L, còn 250 thì đếm mL, và không có gì trong chương trình nói ra điều đó.

## Một cái tên kiểm tra được

Nhìn chữ `volume`, bạn không thấy đơn vị nào. Nhìn `volumeMillilitres` thì thấy. Vì vậy cuốn sách này có một quy tắc cho mọi chương trình của nó: *đại lượng nào cũng mang đơn vị trong tên.* Hãy xem công thức thay đổi thế nào:

```go file=examples/F6/c02litre/main.go region=program
func main() {
    const millilitresPerLitre = 1000.0
    sugarGramsPerLitre := 20.0
    volumeMillilitres := 250.0
    volumeLitres := volumeMillilitres / millilitresPerLitre
    sugarGrams := sugarGramsPerLitre * volumeLitres
    fmt.Printf("weigh %.1f g of sugar\n", sugarGrams)
}
```

```text file=examples/F6/c02litre/session.txt region=run
$ go run .
weigh 5.0 g of sugar
```

Hãy đọc to dòng thứ năm: số g trong mỗi L, nhân với số L, cho số g. Các L triệt tiêu nhau, và chính các từ cho thấy điều đó. Bây giờ thử viết dòng vội vàng kia bằng những cái tên thật thà: `sugarGramsPerLitre * volumeMillilitres`. Số g trong mỗi L nhân với số mL thì chẳng ra thứ gì có tên.

Dòng đầu có một từ mới. `const` đặt tên cho một giá trị không bao giờ đổi trong lúc chương trình chạy. Một L luôn luôn có \qty{1000}{mL}, và trình biên dịch từ chối mọi dòng về sau định đổi nó.

Trên giấy, với các đơn vị đi cùng:

::: example ex:f6-02-sugar (Đường cho một cốc)
Cốc chứa \qty{250}{mL}, tức \qty{0.25}{L}, và công thức đòi \qty{20}{g/L}. Khối lượng đường là

$$ \qty{20}{g/L} \times \qty{0.25}{L} = \qty{5}{g}. $$

Đơn vị L triệt tiêu, và còn lại g. Nếu đơn vị còn lại không phải là đơn vị của khối lượng thì công thức sai, dù con số nói gì đi nữa.
:::

Hai câu hỏi bắt được phần lớn những lỗi như thế này. Câu trả lời có đơn vị gì? Và câu trả lời có thể đúng không?

::: pitfall pit:f6-02-name-is-a-promise (Tên là lời hứa, không phải bằng chứng)
Máy không đọc các cái tên. Nếu bạn viết `volumeLitres := 250.0` cho chiếc cốc, chương trình vẫn chạy, và cái tên nói dối. Vì vậy hãy kiểm tra tên ở đúng một chỗ: chỗ con số đi vào.
:::

Không chỉ người mới học mới đánh rơi đơn vị. Tháng 9 năm 1999, một tàu vũ trụ trên đường tới Sao Hoả đã bay quá gần hành tinh này và mất tích. Cuộc điều tra tìm thấy nguyên nhân gốc trong một tệp của một chương trình ở mặt đất. Tệp ấy ghi tác dụng của các động cơ nhỏ bằng pound lực, còn chương trình tiếp theo hiểu các con số ấy là N. Một pound lực bằng \qty{4.45}{N} [@mcomib1999]. Con số đã lên đường mà không mang theo đơn vị.

## Mười số đo của chính bạn

Bây giờ bạn hãy tự đo một thứ.

::: lab lab:f6-02-ten-readings (Mười chiếc lá, với đơn vị trong tên) {kind=home kit=kitchen hazard=0 minutes=40 days=1 replicates=10 people=none control="mười chiều dài cộng bằng tay trên giấy, phải cho cùng một trung bình với chương trình"}
*Câu hỏi.* Lá của một cái cây gần chỗ bạn dài bao nhiêu, và chương trình của bạn có tìm ra cùng một trung bình với cây bút chì của bạn không?

*Dự đoán của bạn.* Chọn cây. Đoán chiều dài trung bình của mười chiếc lá của nó, tính bằng mm, rồi viết ra giấy.

::: safety
Không có nguy hiểm gì ngoài việc đi tới một cái cây. Đừng chạm vào cây mà bạn không biết, vì nhựa của một số cây làm bỏng da. Để lá nguyên trên cây. Rửa tay khi xong việc.
:::

*Bạn cần.* Một thước kẻ có vạch mm, giấy, bút chì và một máy tính có Go.

*Các bước.*

1. Định ra quy tắc trước: chiều dài tính từ chỗ phiến lá gặp cuống lá đến đầu lá.
2. Lấy mười chiếc lá dọc theo một cành, chiếc này kế chiếc kia, để bạn không chọn toàn những chiếc đẹp. Đo mỗi chiếc đến mm gần nhất và viết mười con số thành một hàng, ghi đơn vị một lần ở trên cùng.
3. Cộng chúng bằng tay rồi chia cho mười.
4. Gõ chương trình dưới đây với mười con số của bạn. Nó có một chiếc hộp cho tổng, và mỗi dòng bỏ thêm một chiếc lá vào.
5. Chạy nó và so với tờ giấy của bạn.
6. Bây giờ hãy cố ý làm hỏng: viết một trong mười số bằng cm, chẳng hạn `6.1` cho một chiếc lá \qty{61}{mm}. Chạy lại. Liệu bạn có nhận ra không?

*Điều cần ghi lại.* Quy tắc đo chiều dài, mười số đo kèm đơn vị, dự đoán của bạn, trung bình trên giấy và trung bình của chương trình.

*Cái gì có thể sai.* Nếu hai trung bình khác nhau thì có một số bị gõ sai hoặc cộng sai.

*Tiếp theo.* Giữ lại mười con số. Chương 5, Nhiều thứ cùng lúc, sẽ đặt chúng vào một danh sách.
:::

Đây là chương trình với mười chiếc lá do chúng tôi đặt ra.

```go file=examples/F6/c02leaves/main.go region=program
func main() {
    sumMillimetres := 0.0
    sumMillimetres = sumMillimetres + 61
    sumMillimetres = sumMillimetres + 58
    sumMillimetres = sumMillimetres + 67
    sumMillimetres = sumMillimetres + 72
    sumMillimetres = sumMillimetres + 55
    sumMillimetres = sumMillimetres + 63
    sumMillimetres = sumMillimetres + 60
    sumMillimetres = sumMillimetres + 69
    sumMillimetres = sumMillimetres + 64
    sumMillimetres = sumMillimetres + 57
    meanMillimetres := sumMillimetres / 10
    fmt.Printf("mean of 10 leaves: %.1f mm\n", meanMillimetres)
}
```

```text file=examples/F6/c02leaves/session.txt region=run
$ go run .
mean of 10 leaves: 62.6 mm
```

Nó bắt đầu bằng `0.0` chứ không phải `0`, để chiếc hộp là một `float64`. Trung bình nằm giữa chiếc lá ngắn nhất, \qty{55}{mm}, và chiếc dài nhất, \qty{72}{mm}, đúng như một trung bình phải thế. Khi một chiếc lá ghi bằng cm, nó tụt xuống \qty{57.1}{mm}, mà số này cũng nằm trong khoảng đó. Một chỗ nhầm như thế không hét lên.

Và bạn có thấy chán khi gõ mười dòng chỉ khác nhau một con số không? Tốt. Chương 3, Rẽ nhánh và vòng lặp, có cách để nói điều đó một lần thôi.

**Đổi một dòng.** Trong chương trình về đường, đổi thể tích thành `1500.0` cho một chiếc bình lớn. Hãy nhẩm khối lượng trong đầu, rồi chạy.

::: check chk:f6-02-name-the-units
Một chương trình về một con ốc sên có dòng `speed := distance / time`, với 50 trong `distance` và 10 trong `time`. Hãy đặt cho ba cái tên những đơn vị hợp lí với một con ốc sên, và nói bằng lời câu trả lời nghĩa là gì.
:::

::: check chk:f6-02-cancel
Có người viết `heartBeats := beatsPerMinute * timeSeconds`. Hãy dựa vào các tên để nói chỗ nào sai, và viết dòng còn thiếu.
:::
