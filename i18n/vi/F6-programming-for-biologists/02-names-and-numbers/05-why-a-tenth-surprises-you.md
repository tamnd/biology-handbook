---
title: Vì sao một phần mười làm bạn ngạc nhiên
source: content/F6-programming-for-biologists/02-names-and-numbers/05-why-a-tenth-surprises-you.md
source_hash: "c60817eb"
translator: agent:f6-ch02
reviewed_by: ""
---

Pipet là bàn tay thứ ba của nhà sinh học. Bạn chỉnh nó ở \qty{0.1}{mL} và cho tế bào nấm men vào một ống. Bạn chỉnh nó ở \qty{0.2}{mL} và thêm nước đường. Bây giờ trong ống có \qty{0.3}{mL}, một đứa trẻ cũng nói được như thế. Hãy hỏi máy:

```go file=examples/F6/c02tenth/main.go region=program
func main() {
    fmt.Println(0.1 + 0.2)

    firstMillilitres := 0.1
    secondMillilitres := 0.2
    totalMillilitres := firstMillilitres + secondMillilitres
    fmt.Println(totalMillilitres)
    fmt.Println(totalMillilitres == 0.3)
    fmt.Printf("%.2f mL\n", totalMillilitres)
    fmt.Printf("%.20f\n", firstMillilitres)
}
```

```text file=examples/F6/c02tenth/session.txt region=run
$ go run .
0.3
0.30000000000000004
false
0.30 mL
0.10000000000000000555
```

Trước hết là một lời về dấu chấm. Trên giấy, ta viết 0,1 với dấu phẩy. Trong một chương trình phải là dấu chấm: Go đọc `0,1` thành số 0 và số 1.

Dòng thứ nhất nói `0.3`. Dòng thứ hai nói `0.30000000000000004`. Dòng thứ ba nói rằng tổng không bằng `0.3`. Máy của bạn không hỏng, và mọi máy tính bạn mua được đều sẽ nói như vậy. Vậy chuyện gì đã xảy ra giữa dòng 1 và dòng 2?

## Một chiếc thước có vạch không đúng chỗ

Hãy làm trên giấy. Bạn chỉ được dùng một nửa, một phần tư, một phần tám, một phần mười sáu và cứ thế tiếp tục, mỗi thứ nhiều nhất một lần. Hãy cộng vài số trong đó để được đúng một phần mười.

| Bạn thêm | Tổng đến lúc này | Còn thiếu |
| --- | --- | --- |
| 1/16 | 0,0625 | 0,0375 |
| 1/32 | 0,09375 | 0,00625 |
| 1/256 | 0,09765625 | 0,00234375 |
| 1/512 | 0,099609375 | 0,000390625 |
| 1/4096 | 0,099853515625 | 0,000146484375 |

Mỗi bước bạn đến gần hơn, và bạn không bao giờ đến nơi. Bạn đã biết điều này từ một phần ba: 0,3 rồi 0,33 rồi 0,333, và không một dãy số 3 nào là đúng một phần ba.

Máy giữ các con số bằng những công tắc bật hoặc tắt, nên nó dựng mọi thứ từ các phần một nửa. Một `float64` có chỗ cho 53 bước như thế, rồi nó phải dừng. Thứ nằm trong hộp là con số gần nhất mà nó dựng được, như @fig:f6-02-tenth cho thấy [@goldberg1991].

::: figure fig:f6-02-tenth {fig=f6-02-tenth width=1 alt="Hai chiếc thước. Trên chiếc thứ nhất, mũi tên ở 0,1 rơi vào giữa 3/32 và 4/32. Chiếc thứ hai phóng to đoạn này với các vạch dày hơn, và mũi tên lại rơi vào giữa hai vạch."}
Các vạch của máy là một nửa của một nửa. (a) Với các vạch cách nhau 1/32, một phần mười nằm giữa hai vạch. (b) Vẫn đoạn ấy, với các vạch dày gấp tám lần. Một phần mười vẫn nằm giữa hai vạch, và ở thang nào cũng thế.
:::

Dòng cuối của kết quả cho thấy chính chiếc hộp: `%.20f` in 20 chữ số thập phân, và thứ nằm trong đó là `0.10000000000000000555`. Nó lớn hơn một phần mười một chút. Hộp của 0,2 cũng hơi đầy quá. Tổng của hai số rơi vào vạch kế tiếp của chiếc thước, phía trên 0,3, và `Println` cho thấy điều đó.

Còn dòng 1? Ở đó hai con số đứng trong văn bản của chương trình, không có hộp nào. Với những số như thế, Go tính chính xác, từ trước khi chương trình chạy [@pikeconstants2014; @gospec2026]. Vì vậy máy nhận được một số `0.3` đã làm sẵn. Muốn có điều ngạc nhiên thì phải có hộp, và số đo thì luôn nằm trong hộp.

## Sai số lớn bao nhiêu?

Tổng lệch đi khoảng \qty{0.00000000000000004}{mL}. Pipet của bạn lệch hơn thế nhiều: giả sử nó chính xác đến \qty{0.001}{mL}. Khi ấy pipet sai gấp hơn mười triệu triệu lần máy. Đối với sinh học, máy là chính xác.

Vậy đừng sợ các chữ số. Nguy hiểm nằm ở chỗ khác, ở dòng 3. Một chương trình hỏi "thể tích có bằng 0,3 không?" sẽ nhận câu trả lời là không, rồi xử lí sai một ống hoàn toàn đúng. Cách chữa là câu hỏi mà bạn vẫn hỏi ở bàn thí nghiệm: thế này đã đủ gần chưa?

```go file=examples/F6/c02close/main.go region=program
func main() {
    firstMillilitres := 0.1
    secondMillilitres := 0.2
    totalMillilitres := firstMillilitres + secondMillilitres
    gapMillilitres := math.Abs(totalMillilitres - 0.3)
    toleranceMillilitres := 0.001 // the pipette is no better
    fmt.Println(gapMillilitres)
    fmt.Println(gapMillilitres < toleranceMillilitres)
}
```

```text file=examples/F6/c02close/session.txt region=run
$ go run .
5.551115123125783e-17
true
```

Hãy đặt `import "math"` thành một dòng riêng bên dưới `import "fmt"`. Bộ công cụ `math` chứa các dụng cụ để tính toán. `math.Abs` bỏ dấu trừ của một số, nên khoảng lệch luôn dương dù số nào lớn hơn, còn `math.Sqrt` lấy căn bậc hai [@gomath2026]. Dấu `<` hỏi "có nhỏ hơn không?" và cho một `bool`.

Con số `5.551115123125783e-17` là cách máy viết một số bé tí. Phần `e-17` nghĩa là: dời dấu chấm sang trái 17 chỗ.

Dung sai không đến từ máy. Nó đến từ pipet, chiếc cân hay chiếc thước của bạn.

**Đổi một dòng.** Trong chương trình đầu tiên của mục này, đổi `0.2` thành `0.4` ở cả hai chỗ, và đổi `0.3` thành `0.5`. Hãy dự đoán dòng thứ ba của kết quả nói `true` hay `false`. Lần này các sai số tình cờ triệt tiêu nhau, và đó là lí do những lỗi như thế ẩn mình được lâu.

::: check chk:f6-02-exact-numbers
Những số nào sau đây máy giữ được chính xác trong một `float64`: 0,5; 0,25; 0,75; 0,3; 17? Hãy dùng một nửa và một phần tư để quyết định.
:::

::: check chk:f6-02-tolerance
Chiếc cân lò xo nhỏ hơn trong nghiên cứu về chim cánh cụt chính xác đến \qty{25}{g} [@gorman2014]. Giả sử hai lần cân một con chim cho \qty{3800}{g} và \qty{3825}{g}. Bạn sẽ đặt dung sai nào vào một chương trình hỏi xem khối lượng có thay đổi không, và vì sao không đặt nhỏ hơn?
:::
