---
title: Một vòng lặp biết chờ
source: content/F6-programming-for-biologists/03-choices-and-loops/05-a-loop-that-waits.md
source_hash: "a12c8aa5"
translator: agent:f6-ch03
reviewed_by: ""
---

Buổi tối bạn đặt một hạt đậu khô vào nước, và sáng ra nó to và nhẵn. Hạt khô lúc đầu hút nước nhanh, rồi chậm dần, cho tới khi gần như không hút thêm nữa. Về sau, nếu hạt còn sống, rễ non chui ra và việc hút nước lại bắt đầu [@waterworth2019]. Bạn sẽ để hạt đậu trong bát bao lâu? Bạn sẽ không nói "sáu vòng". Bạn sẽ nói "tới khi nó gần no nước".

Vậy vòng lặp này không có sẵn số vòng. Nó có một điều kiện. Hãy lấy một hạt đậu với số bịa ra: khi khô nó nặng 200 mg, và khi no nước nó nặng 400 mg. Quy tắc bịa ra của chúng ta là mỗi giờ nó hút một phần mười lượng nước mà nó còn thiếu. Tính bằng tay:

- Giờ 1: nó thiếu 200, hút 20, và có 220.
- Giờ 2: nó thiếu 180, hút 18, và có 238.
- Giờ 3: nó thiếu 162, hút 16,2, và có 254,2.

Dạng thứ ba của `for` chỉ có điều kiện. Hãy đọc nó là "chừng nào còn":

```go file=examples/F6/c03soak/main.go region=loop
massMilligrams, fullMilligrams := 200.0, 400.0
hours := 0
for massMilligrams < 390 {
    gap := fullMilligrams - massMilligrams
    massMilligrams += 0.1 * gap
    hours++
    if hours <= 3 {
        fmt.Printf("hour %d: %.1f mg\n", hours, massMilligrams)
    }
}
fmt.Printf("%d hours, %.1f mg, stop\n", hours, massMilligrams)
```

```text file=examples/F6/c03soak/session.txt region=run
$ go run .
hour 1: 220.0 mg
hour 2: 238.0 mg
hour 3: 254.2 mg
29 hours, 390.6 mg, stop
```

Dòng đứng trước `hours` bỏ giá trị vào hai ô cùng lúc, tên bên trái nhận giá trị bên trái. Ba giờ đầu khớp với phép tính bằng tay. Sau đó chương trình không in gì cho tới khi điều kiện sai, ở giờ thứ 29. @fig:f6-03-water-curve vẽ tất cả các giờ đó.

::: figure fig:f6-03-water-curve {fig=f6-03-water-curve width=1 alt="Một đồ thị của khối lượng hạt đậu tính bằng mg, từ 200 đến 400, theo thời gian tính bằng giờ, từ 0 đến 40. Các điểm lúc đầu đi lên dốc rồi thoải dần. Một đường ngang đứt nét ở 400 mg ghi no nước, và một đường nét liền ở 390 mg ghi dừng ở đây. Các điểm vượt qua đường thấp hơn ở giờ thứ 29. Một hạt đậu nhỏ và nhăn đứng gần đầu, một hạt to và nhẵn đứng gần cuối."}
Một hạt đậu với số bịa ra, theo từng giờ. Các điểm vượt qua đường 390 mg ở giờ thứ 29, và không bao giờ vượt qua đường 400 mg.
:::

Kết quả có hợp lí không? Sau mỗi giờ, 90 phần trăm của khoảng thiếu còn lại. Khoảng thiếu bắt đầu từ 200 mg và phải co lại còn 10 mg hoặc ít hơn, tức một phần hai mươi. Và $0.9^{28} = 0.0523$ vẫn còn trên $0.05$, trong khi $0.9^{29} = 0.0471$ thì ở dưới. Vậy 29 giờ là đúng với quy tắc này. Quy tắc có đúng với một hạt đậu hay không lại là câu hỏi khác, và chỉ một cái cân với một cái bát mới trả lời được.

## Một vòng lặp không bao giờ dừng

Nếu bạn chờ cho tới khi hạt no nước hoàn toàn thì sao? Nghe như một thay đổi nhỏ. Chương trình kế tiếp có dòng `for massMilligrams < fullMilligrams {`, và cứ sau một trăm giờ nó báo một lần. Ta tạo chương trình bằng `go build` rồi khởi động nó. `| head -3` chỉ cho hiện ba dòng đầu, và sau ba dòng ấy chương trình bị dừng.

```text file=examples/F6/c03endless/session.txt region=run
$ go build
$ ./endless | head -3
hour 100: 400.0 mg
hour 200: 400.0 mg
hour 300: 400.0 mg
```

Không có `head`, nó sẽ in cho tới khi bạn dừng nó. Màn hình ghi `400.0`, thế mà vòng lặp vẫn đi tiếp. Hai điều gặp nhau ở đây. Thứ nhất, một phần mười của chỗ còn thiếu không bao giờ lấp đầy khoảng thiếu: luôn còn thiếu một chút. Thứ hai, các con số chỉ có một số chữ số nhất định, như bạn đã thấy ở Chương 2. Sau vài trăm giờ, bước hút nhỏ đến mức cộng nó vào không còn làm ô thay đổi. Ô đứng dưới 400 một chút xíu, `%.1f` làm tròn nó khi in, và điều kiện đúng mãi mãi.

Nếu điều này xảy ra với bạn, không có gì hỏng cả. Giữ phím Ctrl và nhấn C, chương trình sẽ dừng. Rồi hãy đặt hai câu hỏi cho mỗi vòng lặp biết chờ:

- Điều gì sẽ có lúc làm cho điều kiện sai? Trong vòng lặp phải có thứ gì đó tiến về phía ấy. Ở đây khối lượng có tiến tới, nhưng nó không bao giờ đến nơi.
- Điều kiện có đòi trúng đúng một giá trị không? Với các số đo, hãy hỏi "đủ gần chưa", chẳng hạn 390 trên 400.

## Bỏ qua một vòng, hoặc rời đi sớm

`continue` kết thúc vòng này và đi tiếp với vòng kế. `break` kết thúc cả vòng lặp. Ở đây bạn xếp 100 hạt nặng cho đầy một khay. Bạn bỏ qua những hạt bị mọt đục, và bạn dừng khi khay đầy, dù ngăn kéo chưa trống. Con mọt cũng là bịa ra: cứ chín hạt nó đục một hạt. Dòng in ra ở cuối cho biết số hạt đã gieo và số hạt đã nhặt lên.

```go file=examples/F6/c03tray/main.go region=loop
sown, pickedUp := 0, 0
for seed := range 10000 {
    pickedUp++
    if seed%9 == 4 { // made up: a beetle has eaten into it
        continue
    }
    if 200+seed*93%301 > 350 {
        sown++
    }
    if sown == 100 { // the tray is full
        break
    }
}
fmt.Println(sown, "beans sown,", pickedUp, "picked up")
```

```text file=examples/F6/c03tray/session.txt region=run
$ go run .
100 beans sown, 224 picked up
```

Hãy kiểm tra bằng một phép tính nhẩm. Khoảng một nửa số hạt là hạt nặng, và cứ chín hạt có tám hạt lành. Vậy khoảng $0.498 \times 8/9 = 0.443$ số hạt có thể gieo, và để có 100 hạt như thế bạn phải nhặt khoảng $100 / 0.443 \approx 226$ hạt. Chương trình đã nhặt 224.

Hãy để ý `pickedUp++` đứng ở đâu. Hạt có lỗ cũng đã được nhặt lên, nên dòng này đứng trước `continue`.

::: check chk:f6-03-which-for
Dạng nào của `for` hợp với mỗi việc? (a) Đo từng lá trong 24 chiếc lá. (b) Nuôi một mẻ vi khuẩn cho tới khi nó đạt một mật độ cho trước. (c) Nhìn từng chữ cái của một gene.
:::

::: check chk:f6-03-does-it-end
Một ô `cells` chứa 1. Một vòng lặp chạy chừng nào `cells != 1000`, và trong mỗi vòng số tế bào tăng gấp đôi. Vòng lặp này có dừng đúng lúc không? Hãy theo mười vòng đầu tiên.
:::
