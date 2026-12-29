---
title: Mười nghìn hạt trong một vòng lặp
source: content/F6-programming-for-biologists/03-choices-and-loops/02-ten-thousand-seeds-in-a-loop.md
source_hash: "3a9a3138"
translator: agent:f6-ch03
reviewed_by: ""
---

Một hạt đậu chỉ mất của bạn vài giây. Sau lưng bạn là một cái tủ của ngân hàng hạt giống, và một ngăn kéo của nó chứa mười nghìn hạt đậu. Bạn sẽ không viết mười nghìn chương trình. Bạn sẽ làm đi làm lại một việc: lấy hạt tiếp theo, cân, hỏi, đếm, cho tới khi ngăn kéo trống.

Chúng ta không có ngăn kéo như thế, nên ta bịa ra một cái. Mọi khối lượng trong chương này là số bịa ra, và không ai đã cân những hạt đậu này. Mỗi hạt có một số thứ tự, 0, 1, 2 và cứ thế, và một quy tắc cho nó một khối lượng: nhân số thứ tự với 93, chia cho 301, giữ lại phần dư, rồi cộng 200. Trong Go đó là `200 + seed*93%301`. Phần dư nằm từ 0 đến 300, nên mỗi khối lượng nằm từ 200 đến 500 mg. Quy tắc này không liên quan gì đến một cây sống. Ta dùng nó vì nó nhảy lung tung như một nắm hạt đậu, và vì bạn có thể kiểm tra nó bằng tay.

::: example ex:f6-03-masses-by-hand (Mấy hạt đầu tính bằng tay)
Hạt 0: $0 \times 93 = 0$, không dư gì, và khối lượng là \qty{200}{mg}.

Hạt 1: $1 \times 93 = 93$. Số này nhỏ hơn 301, nên nó là phần dư, và $200 + 93 = 293$.

Hạt 4: $4 \times 93 = 372$. Bớt đi 301 một lần, còn dư $372 - 301 = 71$. Khối lượng là $200 + 71 = 271$, tính bằng mg.
:::

Trước hết hãy cho chương trình cân năm hạt. Năm hạt là đủ ít để kiểm tra. Từ đây trở đi, sách chỉ in những dòng đáng chú ý. `package main`, `import` và `func main` vẫn như trước.

```go file=examples/F6/c03fiveseeds/main.go region=loop
for seed := range 5 {
    massMilligrams := 200 + seed*93%301
    fmt.Println("bean", seed, "has", massMilligrams, "mg")
}
```

```text file=examples/F6/c03fiveseeds/session.txt region=run
$ go run .
bean 0 has 200 mg
bean 1 has 293 mg
bean 2 has 386 mg
bean 3 has 479 mg
bean 4 has 271 mg
```

Các hạt 0, 1 và 4 khớp với phép tính bằng tay. Dòng mới là `for seed := range 5`. Nó tạo một ô tên là `seed` và thực hiện các dòng giữa cặp ngoặc nhọn năm lần. Ta gọi mỗi lần là một vòng. Trong vòng đầu `seed` chứa 0, trong vòng kế chứa 1, và trong vòng cuối chứa 4.

::: definition def:f6-03-loop (Vòng lặp)
Một **vòng lặp của chương trình**, gọi tắt là vòng lặp, là một phần của chương trình mà máy thực hiện lặp đi lặp lại. Mỗi lần gọi là một vòng. Phải có thứ gì đó thay đổi từ vòng này sang vòng khác, và phải có thứ gì đó kết thúc vòng lặp. Trong Go, vòng lặp bắt đầu bằng từ `for`.
:::

Hãy để ý các số bắt đầu từ đâu. Go đếm từ 0, nên năm hạt mang các số từ 0 đến 4, và không có hạt 5. @sec:one-step-too-many sẽ trở lại chuyện này.

Bây giờ hãy đặt câu hỏi vào trong vòng lặp. Chỉ có ô để đếm là mới. Dòng in ra ở cuối cho biết bao nhiêu hạt trong 10000 hạt đủ nặng để gieo:

```go file=examples/F6/c03drawer/main.go region=loop
heavy := 0
for seed := range 10000 {
    massMilligrams := 200 + seed*93%301
    if massMilligrams > 350 {
        heavy++
    }
}
fmt.Println(heavy, "beans of 10000 are heavy enough to sow")
```

```text file=examples/F6/c03drawer/session.txt region=run
$ go run .
4983 beans of 10000 are heavy enough to sow
```

Dòng `heavy++` cộng 1 vào số trong ô `heavy`. Nó nằm bên trong `if`, và `if` nằm bên trong vòng lặp. Vậy với mỗi hạt máy đều hỏi, và chỉ với hạt nặng nó mới đếm. @fig:f6-03-drawer-loop vẽ đường đi của chương trình như một chuyến đi khứ hồi.

::: figure fig:f6-03-drawer-loop {fig=f6-03-drawer-loop width=1 alt="Một mũi tên dẫn từ một ngăn kéo mở đầy hạt đậu tới một con đường tròn với ba trạm. Ở trên cùng là một hạt đậu trên cân, ghi cân hạt tiếp theo. Bên phải là câu hỏi hơn 350 không? Ở dưới cùng là một ô tên heavy, ghi nếu có thì cộng 1. Từ trên cùng, một mũi tên thứ hai, ghi hết hạt, dẫn tới một tờ giấy với chữ 4983 beans."}
Mỗi lần máy lại về đúng những dòng ấy, với hạt tiếp theo. Khi không còn hạt nào, nó đi tiếp ở phía dưới vòng lặp.
:::

::: estimate est:f6-03-how-many-heavy (Con số 4983 có thể đúng không?)
Các khối lượng chạy từ 200 đến 500 mg và trải đều, do cách ta tạo ra chúng. Có $500 - 200 + 1 = 301$ khối lượng có thể có. Trong đó, từ 351 đến 500 là nặng, tức là 150 giá trị. Vậy tỉ lệ hạt nặng phải vào khoảng $150 / 301 = 0.498$, và trong 10 000 hạt có khoảng $10000 \times 150 / 301 \approx 4983$.
:::

Ước lượng và chương trình khớp nhau. Nếu chương trình nói 498 hoặc 9 966, bạn đã đi tìm lỗi, dù không có thông báo nào hiện ra. Hạt đậu thật sẽ không khớp đẹp như vậy với một phép tính trên giấy, vì khối lượng của chúng tụ quanh một giá trị ở giữa.

::: check chk:f6-03-inside-or-outside
Chương trình sẽ in gì nếu dòng `heavy := 0` nằm bên trong vòng lặp, làm dòng đầu tiên của nó? Hãy nghĩ xem điều gì xảy ra với ô ấy trong mỗi vòng, và dòng cuối của chương trình nhìn thấy được gì.
:::

::: check chk:f6-03-last-seed
Vòng lặp chạy với `range 10000`. Hạt cuối mang số mấy? Hãy tính khối lượng của nó bằng tay. Bạn có thể dùng $301 \times 3089 = 929789$.
:::
