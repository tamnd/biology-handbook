---
title: Bài tập
source: content/F6-programming-for-biologists/04-functions/exercises.md
source_hash: "c5c4d4d6"
translator: agent:f6-ch04
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Hãy viết ra dự đoán của bạn trước khi chạy bất cứ thứ gì.

::: exercise exr:f6-04-lay-and-hatch {level=1 kind=computation}
Hai hàm theo dõi một đàn chim nhỏ. `lay(birds int) int` (đẻ trứng) trả về `birds * 5`, số trứng. `hatch(eggs int) int` (ấp nở) trả về `eggs / 2`, số chim con.

Hãy dự đoán `hatch(lay(7))` và `lay(hatch(7))`. Trong mỗi biểu thức, hàm nào làm việc trước? Biểu thức thứ hai nói gì về đàn chim, nếu nó có nói gì?
:::

::: exercise exr:f6-04-five-doublings {level=1 kind=computation}
Một mẻ nuôi vi khuẩn *Escherichia coli* tăng từ 100 lên 3 200 tế bào trong mỗi mL trong 100 phút, một ví dụ với số bịa ra. `doublingMinutes(100, 3200, 100)` cho ra bao nhiêu? Hãy tính tay bằng cách nhân đôi, không dùng logarit.
:::

::: exercise exr:f6-04-no-way-back {level=1 kind=data}
Một người bạn gửi cho bạn hàm này. Máy trả lời `missing return` (thiếu return).

```go file=examples/F6/c04skin/testdata/noreturn.go region=noreturn
func ballVolume(widthMicro float64) float64 {
    volume := 0.52 * widthMicro * widthMicro * widthMicro
    fmt.Println(volume)
}
```

Dòng đầu tiên của hàm hứa điều gì? Hãy đưa ra hai cách sửa, và nói bạn thích cách nào hơn, vì sao.
:::

::: exercise exr:f6-04-judge-the-names {level=1 kind=context}
Ba hàm sau không có chú thích. Với mỗi hàm, hãy nói bạn phải đoán những gì, và viết một dòng đầu tốt hơn.

1. `func calc(a, b float64) float64`, trả về khối lượng của một chiếc lá từ diện tích của nó và khối lượng của mỗi cm².
2. `func temperature(t float64) float64`, đổi độ Celsius thành kelvin.
3. `func check(s string) bool`, cho biết có phải mọi chữ cái đều là A, C, G hoặc T hay không.
:::

::: exercise exr:f6-04-duckweed {level=1 kind=data}
Bèo tấm phủ kín mặt ao. Trong ví dụ với số bịa ra này, mỗi tuần số lá của nó tăng gấp ba, và `nextWeek(leaves)` (tuần sau) trả về `leaves * 3`. Chương trình có các dòng này trong `main`, và nó in ra `after 4 weeks: 20`:

```go file=examples/F6/c04lost/main.go region=loop
leaves := 20
for range 4 {
    nextWeek(leaves)
}
fmt.Println("after 4 weeks:", leaves)
```

Những chiếc lá đi đâu mất rồi? Hãy sửa một dòng, và tính tay kết quả đúng.
:::

::: exercise exr:f6-04-share-of-nothing {level=2 kind=data}
Bạn gieo 50 hạt và 43 hạt nảy mầm. Hàm này đáng lẽ phải cho ra tỉ lệ:

```go file=examples/F6/c04whole/main.go region=program
// germinated gives the share of the seeds that germinated.
func germinated(sprouts, sown int) float64 {
    return float64(sprouts / sown)
}
```

Với `germinated(43, 50)`, chương trình in `0`, và với `germinated(50, 50)`, nó in `1`. Hãy tìm lỗi. Trong 50 hạt, với những số mầm nào thì câu trả lời đúng? Vì sao một người thử hàm này với 50 trên 50 và với 0 trên 50 lại không thấy gì?
:::

::: exercise exr:f6-04-a-rod {level=2 kind=computation compute=true}
Nhiều vi khuẩn có dạng que với hai đầu tròn. Một cái que như thế, dài $L$ và rộng $d$, gồm một hình trụ dài $L - d$ và hai nửa khối cầu.

1. Hãy viết hàm `rodVolume(long, wide float64) float64` cho các kích thước tính bằng µm.
2. Thử nó với một cái que có chiều dài bằng chiều rộng. Phải ra giá trị nào?
3. Các tế bào *Escherichia coli* lớn nhanh có chiều dài trung bình $\qty{3.9}{\micro m}$ và chiều rộng trung bình $\qty{1.3}{\micro m}$, và thể tích $\qty{4.4}{\micro m^3}$ [@volkmer2011]. Hàm của bạn cho ra bao nhiêu, và có gần không?
:::

::: exercise exr:f6-04-seeds-with-errors {level=2 kind=computation compute=true}
Hãy viết `germinated(sprouts, sown int) (float64, error)`. Nó cho tỉ lệ nảy mầm, và cho một lỗi với mọi cặp số không thể đúng. Đó là những cặp nào? Hãy viết một chú thích nêu rõ chúng. Hãy gọi hàm với 43 và 50, 0 và 50, 50 và 43, 0 và 0.
:::

::: exercise exr:f6-04-a-strangers-function {level=2 kind=context}
Bạn tìm thấy hàm này trong thư mục của một người đã rời phòng thí nghiệm:

```go file=examples/F6/c04stranger/main.go region=program
func f(s string) int {
    best, now := 0, 0
    for i := range len(s) {
        if i > 0 && s[i] == s[i-1] {
            now++
        } else {
            now = 1
        }
        if now > best {
            best = now
        }
    }
    return best
}
```

Hãy đi theo nó với `ACCGTTTTGA`: ghi `i`, chữ cái, `now` và `best` vào một bảng. Nó tính ra cái gì? Hãy đặt cho nó một cái tên và viết một chú thích.
:::

::: exercise exr:f6-04-a-flask-in-numbers {level=2 kind=estimation}
Bạn đếm được 37 tế bào nấm men trong ô vuông giữa của buồng đếm, sau khi pha loãng 20 lần. Bình chứa 250 mL.

1. Trong mỗi mL có bao nhiêu tế bào, và trong cả bình có bao nhiêu?
2. Hãy ước lượng thể tích của tất cả các tế bào này gộp lại, tính bằng mL. Lấy $\qty{65}{\micro m^3}$ cho một tế bào; $\qty{1}{mL}$ là $10^{12}\,\unit{\micro m^3}$.
3. Hãy so nó với một thứ gì đó trong bếp.
:::

::: exercise exr:f6-04-minus-one {level=2 kind=context}
Một đồng nghiệp viết `gcFraction` với một kết quả và trả về `-1` cho một văn bản rỗng hoặc một chữ lạ. "Tỉ lệ không bao giờ nhỏ hơn 0," người ấy nói, "nên ai cũng sẽ nhận ra."

Hãy nghĩ tới một chương trình gọi hàm này cho 1 000 đoạn DNA rồi in tỉ lệ trung bình. Chuyện gì xảy ra với 20 đoạn rỗng trong đó? Có trường hợp nào người đồng nghiệp đúng không?
:::

::: exercise exr:f6-04-cut-a-task {level=3 kind=context}
Một nhóm đo xem một cây non có bao nhiêu lá. Họ đếm số cành con của cây. Trên năm cành con, họ đếm số lá. Với mười chiếc lá, họ đo chiều dài và chiều rộng tính bằng cm. Diện tích một chiếc lá bằng khoảng 0,7 diện tích hình chữ nhật bao quanh nó, đó là một quy tắc ước chừng dùng cho bài này. Họ muốn biết tổng diện tích lá của cây tính bằng m².

Hãy cắt công việc thành các hàm. Hãy viết dòng đầu và chú thích cho mỗi hàm, nhưng không viết lệnh nào bên trong. Mỗi hàm có một việc, và tên của mỗi đầu vào cho thấy đơn vị của nó. Những hàm nào cần một lỗi? Sau đó hãy vẽ cây các lời gọi như ở @fig:f6-04-call-tree.
:::

::: exercise exr:f6-04-letters-n {level=3 kind=computation compute=true}
Hãy viết một hàm chấp nhận chữ N. Nó cho tỉ lệ G và C trong số các chữ đã biết, số chữ N, và một lỗi khi gặp một kí hiệu khác hoặc khi không có chữ nào đã biết. Vậy là có ba kết quả.

Hãy quyết định hai kết quả đầu là gì khi có lỗi, và nói điều đó trong chú thích. Hãy thử nó với `GGNAAT`, `NNN` và `GGXA`, và viết ra các câu trả lời đúng trước khi chạy.
:::

::: exercise exr:f6-04-six-over-width {level=3 kind=derivation}
Ở @sec:functions-across-scales, diện tích bề mặt của một khối cầu cho mỗi mẩu thể tích là $6/d$.

1. Hãy rút ra điều này từ $\pi d^2$ và $\pi d^3/6$.
2. Hãy chứng tỏ rằng một khối lập phương cạnh $d$ có cùng tỉ số ấy.
3. Hãy tìm tỉ số cho một sợi dài có bề rộng $d$, chẳng hạn một lông hút của rễ, khi bỏ qua hai đầu của nó. Trong ba hình, với cùng một bề rộng, hình nào có tỉ số nhỏ nhất?
4. Một tế bào tròn cần $\qty{0.5}{\micro m^2}$ bề mặt cho mỗi $\qty{1}{\micro m^3}$, đây là một con số giả định. Nó có thể rộng nhất là bao nhiêu?
:::

::: exercise exr:f6-04-find-the-sign {level=3 kind=context}
Hàm `difference(plus, minus float64) float64` của một chương trình phải trả về `plus - minus`. Thực ra nó trả về `minus - plus`. Nó được gọi cho hàng nghìn cặp số đo, và các bước sau biến những hiệu số ấy thành hình dạng của một protein.

1. Vì sao trình biên dịch không giúp được?
2. Hãy nêu ba cách kiểm tra mà một người có thể làm trong một giờ, và với mỗi cách hãy nói nó có tìm ra lỗi hay không.
3. Hình dạng thu được là một ảnh gương. Vì sao nhìn bức tranh thì khó thấy có gì sai? Hãy nghĩ tới một bức ảnh chụp bàn tay của một người lạ.
:::
