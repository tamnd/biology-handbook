---
title: Viết một lần, trong một hàm
source: content/F6-programming-for-biologists/04-functions/01-say-it-once-in-a-function.md
source_hash: "cd054e79"
translator: agent:f6-ch04
reviewed_by: ""
---

Hãy lấy ba tế bào gần như tròn. Một vi khuẩn tròn cỡ nhỏ rộng khoảng $\qty{1}{\micro m}$, một tế bào nấm men làm bánh rộng khoảng $\qty{5}{\micro m}$, và một tế bào trứng người rộng khoảng $\qty{120}{\micro m}$ [@milo2015]. Bên trong mỗi tế bào có bao nhiêu chỗ?

Một khối cầu có bề rộng $d$ thì có thể tích $V = \pi d^3/6$. Hãy tính bằng tay trước. Với vi khuẩn, $d^3$ bằng 1, nên thể tích là $\pi/6$, tức là $\qty{0.52}{\micro m^3}$. Với tế bào nấm men, $d^3$ bằng 125, và thể tích là $\qty{65.4}{\micro m^3}$. Với trứng, $d^3$ bằng 1 728 000, và thể tích là khoảng $\qty{905000}{\micro m^3}$.

Bây giờ đến lượt máy. Mọi thứ máy cần thì bạn đã biết từ Chương 2, Tên và số. Chỉ có `math.Pi` là mới, đó là số $\pi$ trong bộ đồ nghề `math`. Dưới đây là các dòng bên trong `main`. Lệnh đầu tiên có quy tắc được gõ tay, hai lệnh sau được chép từ nó rồi sửa lại:

```go file=examples/F6/c04copies/main.go region=copies
bacterium := 1.0 // width in µm
yeast := 5.0
egg := 120.0
fmt.Println(math.Pi / 6 * bacterium * bacterium * bacterium)
fmt.Println(math.Pi / 6 * yeast * yeast * bacterium)
fmt.Println(math.Pi / 6 * egg * egg * egg)
```

```text file=examples/F6/c04copies/session.txt region=run
$ go run .
0.5235987755982989
13.089969389957474
904778.6842338605
```

Hãy so với kết quả tính tay của bạn trước khi đọc tiếp. Tế bào nào sai?

Tế bào nấm men phải chứa được 65,4 mà màn hình lại ghi 13,09, kèm nhiều chữ số nữa. Hãy nhìn lệnh thứ hai: thừa số cuối vẫn là `bacterium`. Khi chép dòng này, bạn có ba từ phải đổi, và bạn đã đổi hai. Máy không phàn nàn gì, vì dòng ấy đúng ngữ pháp Go. Và số 13 trông vô hại: nó đứng giữa vi khuẩn và trứng, đúng chỗ của một tế bào nấm men.

## Một quy tắc có tên

Quy tắc cho khối cầu là một ý, vậy hãy viết nó ở một chỗ. Hãy đặt cho nó một cái tên, và chừa một chỗ trống để điền bề rộng:

```go file=examples/F6/c04cellsize/main.go region=program
// ballVolume gives the volume of a ball in µm³.
// widthMicro is the width of the ball in µm.
func ballVolume(widthMicro float64) float64 {
    return math.Pi / 6 * widthMicro * widthMicro * widthMicro
}

func main() {
    fmt.Printf("bacterium %.2f\n", ballVolume(1))
    fmt.Printf("yeast     %.2f\n", ballVolume(5))
    fmt.Printf("human egg %.2f\n", ballVolume(120))
}
```

```text file=examples/F6/c04cellsize/session.txt region=run
$ go run .
bacterium 0.52
yeast     65.45
human egg 904778.68
```

Bây giờ cả ba tế bào đều đúng. Từ `func` là người quen cũ: bạn đã gõ `func main()` từ Chương 1, Xin chào, tế bào. Một **hàm của chương trình**, từ đây gọi tắt là hàm, là một phần của chương trình có tên riêng. Bạn đưa giá trị cho nó, nó thực hiện các lệnh của mình, rồi nó trả lại một giá trị. Đây là hàm của chúng ta, xem từng mảnh một:

| Mảnh | Nó nói gì |
| --- | --- |
| `func ballVolume` | Ở đây bắt đầu một hàm, và đây là tên của nó. |
| `(widthMicro float64)` | Nó cần một giá trị kiểu `float64`. Bên trong hàm, giá trị này mang tên `widthMicro`, một bề rộng tính bằng µm. |
| `float64` trước ngoặc nhọn | Nó trả về một giá trị, và giá trị này cũng là `float64`. |
| `return` | Tính ra thứ đứng ở đây, trả nó về, và rời khỏi hàm. |
| `ballVolume(5)` | Một **lời gọi hàm**: thực hiện hàm ngay bây giờ, với số 5 ở chỗ trống. |

Chương trình vẫn bắt đầu ở `main`. Hàm nằm phía trên là một công thức nấu ăn đang chờ được gọi. Giá trị quay về chiếm lấy chỗ của `ballVolume(5)`, như thể bạn đã gõ 65,45 ở đó.

@fig:f6-04-one-wrong-copy cho thấy ta được lợi gì. Bên trái, mỗi bản chép của quy tắc có thể sai một mình. Bên phải, một lỗi sẽ làm hỏng cả ba tế bào, nên bạn sẽ thấy nó ngay ở tế bào đầu tiên mà bạn biết đáp số. Sửa một lần là cả ba cùng đúng.

::: figure fig:f6-04-one-wrong-copy {fig=f6-04-one-wrong-copy width=1 alt="Khung a, ba bản chép: một vi khuẩn, một tế bào nấm men và một tế bào trứng, mỗi tế bào có một hộp với quy tắc d nhân d nhân d. Trong hộp của nấm men, một chữ d lại là chữ b, và hộp này được đánh dấu. Kết quả là 0,52, 13,1 và 904779. Khung b: ba tế bào dẫn vào một hộp, ballVolume, và kết quả là 0,52, 65,4 và 904779."}
Cùng ba tế bào, với ba bản chép của quy tắc (a) và với một hàm (b). Ở (a), tế bào nấm men dùng nhầm bề rộng $b$ của vi khuẩn ở một chỗ. Các tế bào không vẽ theo tỉ lệ.
:::

## Một quả trứng chứa vừa bao nhiêu tế bào nấm men?

Lời gọi hàm có thể đứng ở bất cứ chỗ nào một con số đứng được, kể cả giữa một phép tính. Hãy đặt dòng này ở cuối `main`, và dự đoán xem nó in gì. Trứng rộng gấp 24 lần tế bào nấm men.

```go file=examples/F6/c04cellsize/testdata/ratio.go region=ratio
fmt.Printf("%.0f\n", ballVolume(120)/ballVolume(5))
```

```text file=examples/F6/c04cellsize/session.txt region=ratio
$ go run ../ratio/main.go
13824
```

Quả trứng chứa được bằng 13 824 tế bào nấm men, tức là $24 \times 24 \times 24$. Nếu bạn đã nói 24 thì nhiều người cũng nói như bạn: ta nhìn thấy bề rộng, còn tế bào thì sống trong thể tích của nó.

::: check chk:f6-04-ten-wide
Một tế bào nấm men khác rộng $\qty{10}{\micro m}$, gấp đôi tế bào của chúng ta. Hãy dự đoán `ballVolume(10)` từ các kết quả của mục này, không cần tính lại từ đầu.
:::
