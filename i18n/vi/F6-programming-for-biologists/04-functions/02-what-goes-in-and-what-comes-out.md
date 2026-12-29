---
title: Cái gì vào và cái gì ra
source: content/F6-programming-for-biologists/04-functions/02-what-goes-in-and-what-comes-out.md
source_hash: "ae215b5e"
translator: agent:f6-ch04
reviewed_by: ""
---

Tế bào nấm men sống nhờ đường, và toàn bộ đường đi vào qua bề mặt của nó. Thể tích cho biết có bao nhiêu sự sống cần được nuôi, còn bề mặt cho biết cánh cửa rộng đến đâu. Vậy một bề rộng dẫn tới hai câu hỏi, và một hàm có thể trả lời cả hai.

Hãy tính cho tế bào nấm men bằng tay. Diện tích mặt cầu là $\pi d^2 = 3.14 \times 25 = \qty{78.5}{\micro m^2}$. Thể tích bằng diện tích ấy nhân $d/6$, tức là $78.5 \times 5/6 = \qty{65.4}{\micro m^3}$. Bây giờ là chương trình. Trong đó `surface` là diện tích bề mặt và `volume` là thể tích:

```go file=examples/F6/c04skin/main.go region=program
// ballSizes gives the surface (µm²) and the volume (µm³)
// of a ball. widthMicro is its width in µm.
func ballSizes(widthMicro float64) (float64, float64) {
    surface := math.Pi * widthMicro * widthMicro
    volume := surface * widthMicro / 6
    return surface, volume
}

func main() {
    surface, volume := ballSizes(5)
    fmt.Printf("surface %.1f\n", surface)
    fmt.Printf("volume  %.1f\n", volume)
    fmt.Printf("surface for each µm³ %.2f\n", surface/volume)
}
```

```text file=examples/F6/c04skin/session.txt region=run
$ go run .
surface 78.5
volume  65.4
surface for each µm³ 1.20
```

Trong cặp ngoặc thứ hai có hai kiểu dữ liệu, nên có hai giá trị quay về. Chúng quay về theo thứ tự ở dòng `return`, và `surface, volume :=` đặt chúng vào hai ô theo đúng thứ tự đó. Dòng cuối của kết quả là một con số về đời sống của tế bào: mỗi $\qty{1}{\micro m^3}$ nấm men có $\qty{1.2}{\micro m^2}$ bề mặt để nuôi nó. Ta sẽ gặp lại con số này ở @sec:functions-across-scales.

## Một lời gọi, từng ô một

Máy làm gì khi gặp `ballSizes(5)`? Nó tạo các ô mới cho những cái tên của hàm, chép số 5 vào ô đầu tiên, và bắt đầu từ dòng trên cùng của hàm. Tới `return`, các giá trị được gửi về, và các ô của hàm biến mất [@gospec2026].

| Dòng | Máy làm gì | Các ô của hàm lúc này |
| --- | --- | --- |
| `ballSizes(5)` | tạo ô `widthMicro` và chép 5 vào đó | `widthMicro` 5 |
| `surface := ...` | tính $\pi \times 5 \times 5$ | `widthMicro` 5, `surface` 78,54 |
| `volume := ...` | tính $78.54 \times 5/6$ | như trên, thêm `volume` 65,45 |
| `return surface, volume` | gửi bản sao của hai giá trị về `main` | không còn ô nào |

@fig:f6-04-call-strip vẽ lời gọi ấy thành bốn bức tranh. Ô `surface` trong hàm và ô `surface` trong `main` trùng tên, như hai người có thể trùng tên, nhưng chúng là hai ô.

::: figure fig:f6-04-call-strip {fig=f6-04-call-strip width=1 alt="Bốn khung cho thấy bộ nhớ trong một lần gọi ballSizes, các ô của main ở trên và các ô của hàm ở dưới. Khung a: hàm có widthMicro 5. Khung b: hàm có thêm surface 78,5 và volume 65,4. Khung c: hai mũi tên mang các giá trị này lên các ô của main. Khung d: main giữ chúng, còn chỗ của hàm thì trống."}
Một lần gọi trong bốn bức tranh. Hàm có các ô riêng khi lời gọi bắt đầu, và chúng biến mất khi lời gọi kết thúc. Chỉ những giá trị mà `return` nêu tên mới quay về.
:::

::: check chk:f6-04-trace-two
Hãy đi theo `ballSizes(2)` theo cách ấy. Trước dòng `return`, ba ô của hàm chứa những số nào? Lấy $\pi = 3.14$.
:::

## Trình biên dịch đếm những gì bạn đưa

Hãy quên bề rộng đi và viết `ballSizes()`. Câu trả lời là một lá thư của máy:

```text file=examples/F6/c04skin/session.txt region=noargs
$ go run ../a/main.go
# command-line-arguments
../a/main.go:17:21: not enough arguments in call to ballSizes
    have ()
    want (float64)
```

"Have" (có) là thứ mà lời gọi của bạn đưa vào, một cặp ngoặc rỗng. "Want" (cần) là thứ mà hàm được viết ra để nhận, một `float64`. Trình biên dịch so hai thứ ấy ở mọi lời gọi trong chương trình. Nếu bạn viết `ballSizes("5")`, có dấu ngoặc kép, nó cũng từ chối, vì văn bản không phải là số.

## Điều trình biên dịch không đếm được

Bài toán thứ hai của chúng ta đến từ một chiếc bình. Một mẻ nấm men có 520 000 tế bào trong mỗi mL lúc chín giờ sáng, và 2 100 000 lúc giữa trưa, tức là 180 phút sau. (Đây là một ví dụ với số bịa ra.) Một lần nhân đôi mất bao lâu? Mẻ nuôi đã tăng $2100000/520000 = 4.04$ lần. Hai lần nhân đôi làm tăng 4 lần, vậy trong 180 phút có hơn hai lần nhân đôi một chút, và mỗi lần mất chưa tới 90 phút một chút.

Hàm `math.Log2` cho biết trong một hệ số có bao nhiêu lần nhân đôi: với 8 nó cho 3, vì $2 \times 2 \times 2 = 8$. Hàm dưới đây nhận mật độ lúc đầu (`start`), mật độ lúc cuối (`end`) và số phút:

```go file=examples/F6/c04doubling/main.go region=function
// doublingMinutes gives the doubling time of a culture that
// grew from start to end (cells per mL) in the given minutes.
func doublingMinutes(start, end, minutes float64) float64 {
    return minutes / math.Log2(end/start)
}
```

Khi các đầu vào có cùng kiểu, chỉ cần viết `float64` một lần sau cái tên cuối. Bây giờ hãy gọi hàm hai lần. Ở lần thứ hai, hai số đầu bị đổi chỗ:

```go file=examples/F6/c04doubling/main.go region=calls
fmt.Printf("%.0f\n", doublingMinutes(520000, 2100000, 180))
fmt.Printf("%.0f\n", doublingMinutes(2100000, 520000, 180))
```

```text file=examples/F6/c04doubling/session.txt region=run
$ go run .
89
-89
```

Kết quả thứ nhất, 89 phút, khớp với ước lượng của ta. Kết quả thứ hai nói rằng một lần nhân đôi mất ít hơn không phút, ít hơn những 89 phút. Trình biên dịch hài lòng khi có đủ ba con số. Nó không đọc ý nghĩa của chúng. Ở đây, đổi thứ tự thì kết quả đổi dấu, giống như câu chuyện về những chiếc bơm, chỉ có điều dễ thấy hơn.

Có ba thói quen giúp ích:

- Đặt cho mỗi đầu vào một cái tên nói rõ nó là gì, kèm đơn vị, và đọc lời gọi song song với dòng đầu của hàm.
- Nhìn dấu và độ lớn của mỗi kết quả.
- Để hàm từ chối những gì không thể đúng. Bạn học điều này ở @sec:when-a-function-cannot-answer.

::: check chk:f6-04-wrong-order
Có người gọi `doublingMinutes(180, 520000, 2100000)`. Trình biên dịch có từ chối dòng này không? Họ đã nhầm cái gì với cái gì?
:::
