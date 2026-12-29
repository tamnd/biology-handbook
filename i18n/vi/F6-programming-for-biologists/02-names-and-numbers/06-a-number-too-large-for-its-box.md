---
title: Con số quá lớn so với chiếc hộp
source: content/F6-programming-for-biologists/02-names-and-numbers/06-a-number-too-large-for-its-box.md
source_hash: "9bf8e4e4"
translator: agent:f6-ch02
reviewed_by: ""
---

Trước mặt bạn là hai bức ảnh của cùng một tế bào nấm men, chụp qua kính hiển vi khi có ít ánh sáng. Bạn muốn cộng chúng lại, từng điểm một, để có một bức ảnh sáng hơn. Trong một bức ảnh xám, mỗi điểm thường là một byte: 0 là đen, 255 là trắng, và có tất cả 256 mức xám [@cromey2010]. Lấy một điểm trên tế bào. Nó là 200 ở bức thứ nhất và 100 ở bức thứ hai. Trong bức tổng, nó là bao nhiêu?

```go file=examples/F6/c02pixels/main.go region=program
func main() {
    var first byte = 200
    var second byte = 100
    fmt.Println(first + second)
    fmt.Println(int(first) + int(second))
}
```

```text file=examples/F6/c02pixels/session.txt region=run
$ go run .
44
300
```

Hai điểm đều sáng, vậy mà tổng của chúng là 44, gần như đen. Trong bức ảnh, phần sáng nhất của tế bào có một lỗ tối. Có thể sẽ có người viết cả một bài báo về cái lỗ ấy.

Chương trình này có một cách mới để tạo hộp. Từ `var` đặt tên cho hộp và nói rõ kiểu của nó bằng chữ, `var first byte = 200`. Ở đây bạn cần nó, vì `first := 200` sẽ tạo một `int`. Kiểu `byte` chứa các số nguyên từ 0 đến 255 và không chứa gì khác.

## Chiếc đồng hồ đếm quay về đầu

Hãy hình dung một chiếc đồng hồ đếm khách ở cổng, có hai bánh số và chỉ được từ 00 đến 99. Khách thứ 99 đã đi qua, và thêm một người nữa tới. Đồng hồ chỉ 00. Một byte cũng hoạt động như thế, với 256 chỗ, như @fig:f6-02-byte-ring cho thấy. Khi một kết quả quá lớn so với chiếc hộp, ta nói nó bị tràn.

::: figure fig:f6-02-byte-ring {fig=f6-02-byte-ring width=0.95 alt="Một vòng tròn trên đó 255 đứng cạnh 0. Một cung đi 100 bước từ 200, qua số 0, tới 44. Bên cạnh, một ô sáng cộng một ô xám vừa bằng một ô gần như đen."}
Các số của một byte đứng thành vòng tròn. Từ 200, đi 100 bước thì qua khỏi 255 và dừng ở 44, nên hai điểm sáng cộng lại thành một điểm tối.
:::

Tính bằng tay: 200 cộng 100 là 300, và 300 trừ 256 là 44. Ngôn ngữ Go hứa đúng điều này cho một byte [@gospec2026]. Dòng thứ hai của chương trình là cách sửa. Hãy chuyển cả hai số sang hộp lớn hơn trước, bằng `int(...)`, rồi mới cộng ở đó.

## Vi khuẩn làm đầy chiếc hộp lớn nhất

`int` là một chiếc hộp lớn hơn nhiều. Trên những máy tính mà người ta dùng ngày nay, nó chứa các số nguyên tới 9 223 372 036 854 775 807. Không số trứng nào lên tới đó. Nhưng sự sống thì biết nhân đôi.

Một vi khuẩn thuộc loài *Escherichia coli* có thể cứ \qty{20}{min} lại phân chia một lần khi được ấm và no đủ. Đó là thời gian ngắn nhất được biết ở chủng đã nghiên cứu [@donachie2023]. Bắt đầu với một tế bào. Sau một lần nhân đôi có 2 tế bào, sau mười lần có 1024, và sau 62 lần có 4 611 686 018 427 387 904. Ta bỏ con số cuối này vào một chiếc hộp rồi đi tiếp.

```go file=examples/F6/c02doubling/main.go region=program
func main() {
    cells := 4611686018427387904 // 1 cell, doubled 62 times
    fmt.Println(cells)
    cells = cells * 2
    fmt.Println(cells)
    cells = cells * 2
    fmt.Println(cells)
}
```

```text file=examples/F6/c02doubling/session.txt region=run
$ go run .
4611686018427387904
-9223372036854775808
0
```

Âm chín triệu triệu triệu vi khuẩn. Thêm một lần nhân đôi nữa thì không còn con nào. Không có thông báo nào, vì ngôn ngữ cho phép như thế: số đếm đã đi hết vòng của nó, và một nửa vòng của `int` nằm dưới số không [@gospec2026]. @fig:f6-02-doubling cho thấy chuyện này xảy ra vào lúc nào.

::: figure fig:f6-02-doubling {fig=f6-02-doubling width=1 alt="Số tế bào theo thời gian tính bằng h, trên trục logarit. Một đường thẳng đi lên từ một tế bào và gặp int lớn nhất, một đường đứt nét, ở 21 h."}
Một tế bào cứ \qty{20}{min} lại nhân đôi, trên giấy và không bị giới hạn thức ăn. Trên trục đứng, các bước bằng nhau ứng với cùng một hệ số 100 000. Sau \qty{21}{h}, số đếm không còn vừa với một `int`.
:::

Nhưng số đếm trước lúc rơi xuống có thể đúng không?

::: example ex:f6-02-elephant (Các tế bào ấy nặng bao nhiêu?)
Một tế bào *E. coli* có khối lượng khoảng \qty{1}{pg}, tức $\qty{1e-12}{g}$ [@bionumbersecolimass]. Số tế bào sau 62 lần nhân đôi là khoảng $4.6 \times 10^{18}$. Tất cả nặng

$$ m = 4.6 \times 10^{18} \times \qty{1e-12}{g} = \qty{4600000}{g} = \qty{4600}{kg}. $$

Đó là khối lượng của một con voi đồng cỏ châu Phi (*Loxodonta africana*) [@tacutu2018], lớn lên trong một bình nuôi trong chưa đầy \qty{21}{h}.
:::

Vậy phần sinh học đã sai từ lâu trước khi chiếc hộp bị tràn. Trong một bình nuôi thật, thức ăn cạn và các tế bào dừng lại. Vì vậy, trước khi chọn một chiếc hộp, hãy hỏi giá trị thật lớn nhất có thể là bao nhiêu.

Với những con số khổng lồ thì có `float64`. Nó lên tới khoảng $1.8 \times 10^{308}$ [@gomath2026]. Đổi lại, nó chỉ giữ 15 hoặc 16 chữ số đầu, như mục sau cho thấy.

**Đổi một dòng.** Trong chương trình về hai bức ảnh, đổi `100` thành `55`, rồi thành `56`. Hãy dự đoán dòng đầu của kết quả cho cả hai lần.

::: check chk:f6-02-hours
Trong \qty{21}{h} có bao nhiêu lần nhân đôi, nếu cứ \qty{20}{min} có một lần? Vì sao một số đếm bắt đầu từ 1000 tế bào bị tràn sớm hơn, và sớm hơn khoảng mấy lần nhân đôi?
:::
