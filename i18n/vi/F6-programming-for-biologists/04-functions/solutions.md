---
title: Lời giải
source: content/F6-programming-for-biologists/04-functions/solutions.md
source_hash: "b09bd21d"
translator: agent:f6-ch04
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f6-04-ready
1. Dòng thứ nhất tạo một ô mới tên là `width` và đặt 5 vào đó. Dòng thứ hai đặt 6 vào chính ô ấy, và số 5 mất đi.
2. Bằng 3. Phép chia số nguyên bỏ đi phần sau dấu phẩy.
3. `s[0]` là chữ đầu tiên và `s[3]` là chữ thứ tư, chữ cuối cùng.
4. Chúng được chạy khi điều kiện sau `if` là đúng.
5. Có lẽ không. Các số đếm từ cùng một bình tản ra quanh một giá trị trung bình, nên 17 hay 25 cũng không có gì lạ.
:::

## Tự kiểm tra

::: answer chk:f6-04-ten-wide
Rộng gấp đôi nghĩa là thể tích gấp $2 \times 2 \times 2 = 8$ lần: $8 \times 65.45 = \qty{523.6}{\micro m^3}$.
:::

::: answer chk:f6-04-trace-two
`widthMicro` bằng 2, `surface` bằng $3.14 \times 4 = 12.56$, và `volume` bằng $12.56 \times 2/6 = 4.19$.
:::

::: answer chk:f6-04-wrong-order
Trình biên dịch chấp nhận dòng này, vì ở đó có ba con số. Thời gian đứng vào chỗ của mật độ đầu, và hai số kia bị đẩy đi một chỗ. Thế là hàm tính với một mẻ nuôi tăng từ 180 lên 520 000 tế bào trong mỗi mL trong 2 100 000 phút, tức là bốn năm.
:::

::: answer chk:f6-04-one-job
1. Một việc. 2. Bốn việc: chẳng hạn có thể có `withoutSpaces`, `toNumber` và một hàm cho biết con số có thể đúng hay không, còn lời cảnh báo thì để bên gọi in. 3. Một việc.
:::

::: answer chk:f6-04-tenth
Con số 21 000 quay về: $21 \times 0.1 / 0.0001$. Số này thấp hơn một trăm lần. Bạn nhận ra khi so với số đếm buổi sáng, 520 000, hoặc khi tự hỏi độ pha loãng có thể nhỏ hơn 1 hay không. Hàm có thể từ chối một con số như thế.
:::

::: answer chk:f6-04-first-version-n
Chín trong mười hai chữ là G hoặc C, nên nó cho 0,75. NaN trông lạ và khiến bạn dừng lại. Còn 0,75 trông như mọi tỉ lệ khác, nên không ai hỏi gì.
:::

::: answer chk:f6-04-zero-or-error
(a) Số 0 là đúng: không có G và không có C. (b) Một lỗi: không có cá thì không có trung bình. (c) Số 0 là đúng. (d) Một lỗi: không có lần nhân đôi nào, nên không có thời gian cho một lần.
:::

::: answer chk:f6-04-four-rounds
`cells := 30` và `for round := range 4`. Dòng cuối là `round 4 cells 480`, vì $30 \times 16 = 480$.
:::

::: answer chk:f6-04-inner-first
`doublings` xong đầu tiên, rồi đến `doublingMinutes`, và `main` xong cuối cùng. Hàm bên ngoài phải chờ hàm bên trong.
:::

::: answer chk:f6-04-hundred-wide
$6/100 = 0.06$. Nó nằm giữa nấm men, 1,2, và trứng người, 0,05, rất gần trứng người.
:::

## Nhớ lại

::: answer chk:f6-04-recall
1. Cái tên, các đầu vào trong ngoặc kèm kiểu của chúng, và kiểu của các kết quả.
2. Chúng biến mất. Chỉ các giá trị được trả về là quay lại.
3. Nó tìm ra số lượng đầu vào sai và kiểu sai. Nó không tìm ra hai đầu vào cùng kiểu bị đổi chỗ, hoặc một đơn vị sai.
4. Con số được in ra nằm trên màn hình, và chương trình không dùng nó được nữa. Con số được trả về thì dùng được ngay ở dòng sau.
5. Cái gì quay về và theo đơn vị nào, các đầu vào nghĩa là gì, và khi nào thì không có đáp án.
6. Không có lỗi, nên có thể dùng kết quả kia.
7. Số 0 là một câu trả lời sai trông như đúng. NaN cho thấy không có con số nào, nhưng không nói vì sao. Một lỗi thì nói vì sao.
8. Nó không tạo ra chương trình nào cả, nên không có gì chạy, và nó cho biết vị trí cùng lí do.
9. Chạy 12 lần, và `i` đi từ 0 đến 11.
10. Số đếm thay đổi do ngẫu nhiên. Độ dao động của số đếm 21 là lớn so với chính số 21, còn độ dao động của 210 là một phần nhỏ hơn của 210.
:::

## Bài tập

::: answer exr:f6-04-lay-and-hatch
`hatch(lay(7))` bằng 17 và `lay(hatch(7))` bằng 15.
:::

::: solution exr:f6-04-lay-and-hatch
Lời gọi bên trong làm việc trước, vì lời gọi bên ngoài cần kết quả của nó. 7 con chim đẻ 35 trứng, và $35/2$ trong số nguyên là 17 chim con. Ở biểu thức thứ hai, 7 đi vào `hatch` và cho 3, rồi 3 đi vào `lay` và cho 15. Các kiểu khớp nhau, vì cả hai hàm đều nhận và trả về `int`. Nhưng 7 con chim đã bị coi là 7 quả trứng.
:::

::: answer exr:f6-04-five-doublings
Một lần nhân đôi mất 20 phút.
:::

::: solution exr:f6-04-five-doublings
100, 200, 400, 800, 1 600, 3 200: đó là năm lần nhân đôi. $100/5 = 20$. Hàm cũng đi theo đường ấy: hệ số tăng là 32, `math.Log2(32)` bằng 5, và $100/5$ bằng 20.
:::

::: answer exr:f6-04-no-way-back
Nó hứa một `float64`, và không dòng nào trả về một giá trị như thế. Hãy viết `return volume` thay cho lệnh in, hoặc bỏ chữ `float64` thứ hai khỏi dòng đầu.
:::

::: solution exr:f6-04-no-way-back
Máy chỉ vào ngoặc nhọn cuối cùng, chỗ mà hàm kết thúc khi chưa giữ lời hứa. Với `return volume`, hàm trao con số cho bên gọi, và bên gọi có thể in nó. Bỏ kiểu dữ liệu đi thì nó là một hàm chỉ biết in. Cách sửa thứ nhất tốt hơn, vì sau đó ta có thể đem thể tích ra so sánh và chia.
:::

::: answer exr:f6-04-judge-the-names
Ví dụ: `func leafGrams(areaCm2, gramsPerCm2 float64) float64`; `func kelvin(celsius float64) float64`; `func onlyACGT(s string) bool`.
:::

::: solution exr:f6-04-judge-the-names
1. Bạn phải đoán hàm tính cái gì, `a` và `b` là gì, và theo đơn vị nào. 2. Bạn phải đoán đơn vị đi vào và đơn vị đi ra, và đoán sai thì lệch 273. 3. Bạn phải đoán hàm kiểm tra cái gì, và `true` nghĩa là tốt hay xấu.
:::

::: answer exr:f6-04-duckweed
Không ai đón lấy kết quả. Hãy viết `leaves = nextWeek(leaves)`, và chương trình in `after 4 weeks: 1620`.
:::

::: solution exr:f6-04-duckweed
Hàm nhân bản sao của nó với 3 và trả về 60, bốn lần như thế, và lần nào số 60 cũng bị mất. Ô `leaves` trong `main` vẫn giữ 20. Sau khi sửa, nó lần lượt chứa 60, 180, 540 và 1 620. Tính tay: $20 \times 3^4 = 20 \times 81 = 1620$.
:::

::: answer exr:f6-04-share-of-nothing
Các số nguyên được chia trước, và `43 / 50` bằng 0. Câu trả lời chỉ đúng với 0 mầm và với 50 mầm. Hãy viết `float64(sprouts) / float64(sown)`.
:::

::: solution exr:f6-04-share-of-nothing
`float64(sprouts / sown)` đổi kiểu sau phép chia, khi phần lẻ đã mất rồi. Với 1 đến 49 mầm, phép chia số nguyên cho 0. Hai phép thử kia lại là đúng hai đầu vào duy nhất mà lỗi không lộ ra. Vậy hãy thử cả 25 trên 50, phải ra 0,5.
:::

::: answer exr:f6-04-a-rod
Một hàm có thể viết:

```go file=examples/F6/c04sol1/main.go region=program
// rodVolume gives the volume (µm³) of a rod with round ends:
// a cylinder, and two half balls that make one ball.
// long is the whole length and wide the width, both in µm.
func rodVolume(long, wide float64) float64 {
    cylinder := math.Pi / 4 * wide * wide * (long - wide)
    ball := math.Pi / 6 * wide * wide * wide
    return cylinder + ball
}
```

Nó cho 0,52 với `rodVolume(1, 1)` và 4,60 với `rodVolume(3.9, 1.3)`.
:::

::: solution exr:f6-04-a-rod
Một cái que có chiều dài bằng chiều rộng là một khối cầu, nên đáp số đã biết là 0,52 của vi khuẩn tròn. Với *Escherichia coli*, hình trụ có $\pi/4 \times 1.3^2 \times 2.6 = \qty{3.45}{\micro m^3}$, và hai nửa khối cầu cộng lại có $\pi/6 \times 1.3^3 = \qty{1.15}{\micro m^3}$. Tổng là $\qty{4.60}{\micro m^3}$, cao hơn 5 phần trăm so với giá trị trung bình đo được là 4,4. Như vậy là gần, vì thể tích trung bình của nhiều tế bào không phải là thể tích của một tế bào có chiều dài và chiều rộng trung bình.
:::

::: answer exr:f6-04-seeds-with-errors
Một hàm có thể viết:

```go file=examples/F6/c04sol2/main.go region=program
// germinated gives the share of the seeds that germinated.
func germinated(sprouts, sown int) (float64, error) {
    if sown <= 0 {
        return 0, fmt.Errorf("%d seeds were sown", sown)
    }
    if sprouts < 0 || sprouts > sown {
        return 0, fmt.Errorf("%d sprouts from %d seeds",
            sprouts, sown)
    }
    return float64(sprouts) / float64(sown), nil
}
```

Bốn lần gọi cho 0,86, rồi 0, rồi lỗi `50 sprouts from 43 seeds` (50 mầm từ 43 hạt), rồi lỗi `0 seeds were sown` (đã gieo 0 hạt).
:::

::: solution exr:f6-04-seeds-with-errors
Có ba điều không thể đúng: không gieo hạt nào hoặc gieo ít hơn không hạt, có ít hơn không mầm, và có nhiều mầm hơn hạt. Lần gọi thứ hai cho thấy vì sao 0 không được mang nghĩa "không có đáp án": 0 trên 50 là một kết quả buồn, và là một kết quả đúng. Lần gọi thứ ba là chuyện xảy ra khi hai con số đổi chỗ cho nhau. Chú thích nên nói: "Hàm cho một lỗi khi sown không lớn hơn 0 hoặc khi sprouts không nằm từ 0 đến sown."
:::

::: answer exr:f6-04-a-strangers-function
Độ dài của đoạn dài nhất chỉ gồm một chữ cái lặp lại. Với `ACCGTTTTGA`, nó là 4.
:::

::: solution exr:f6-04-a-strangers-function
Bảng ghi, với `i` đếm từ 0:

| `i` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chữ cái | A | C | C | G | T | T | T | T | G | A |
| `now` | 1 | 1 | 2 | 1 | 1 | 2 | 3 | 4 | 1 | 1 |
| `best` | 1 | 1 | 2 | 2 | 2 | 2 | 3 | 4 | 4 | 4 |

`now` đếm xem đoạn lặp hiện tại dài bao nhiêu. Nó quay về 1 khi chữ cái thay đổi. `best` giữ giá trị lớn nhất từ đầu tới giờ. Một dòng đầu tốt là `func longestRun(s string) int`, với chú thích "longestRun cho độ dài của đoạn lặp dài nhất gồm cùng một chữ cái trong s, và cho 0 với một văn bản rỗng."
:::

::: answer exr:f6-04-a-flask-in-numbers
1. 7,4 triệu trong mỗi mL, và khoảng 1,9 tỉ trong cả bình. 2. Khoảng 0,12 mL. 3. Vài giọt nước.
:::

::: solution exr:f6-04-a-flask-in-numbers
$37 \times 20 / 0.0001 = 7.4 \times 10^6$ tế bào trong mỗi mL. Nhân với 250 mL, ta có $1.85 \times 10^9$ tế bào. Nhân với $\qty{65}{\micro m^3}$, ta có $1.2 \times 10^{11}\,\unit{\micro m^3}$, và chia cho $10^{12}$ thì được $\qty{0.12}{mL}$. Đó là khoảng hai giọt, nếu một giọt có $\qty{0.05}{mL}$. Hơn 99,9 phần trăm của chất lỏng đục ấy không phải là nấm men.
:::

::: answer exr:f6-04-minus-one
20 đoạn rỗng kéo trung bình xuống mà không có thông báo nào. Người đồng nghiệp chỉ đúng khi có người nhìn từng con số một.
:::

::: solution exr:f6-04-minus-one
Giả sử 980 đoạn còn lại có tỉ lệ trung bình 0,50. Tổng là $980 \times 0.5 - 20 = 470$, và trung bình trên 1 000 đoạn là 0,47. Con số này trông như một tỉ lệ, và không có gì cho bạn biết rằng 20 giá trị trong đó chưa bao giờ là tỉ lệ. Khi có một lỗi, hàm gọi buộc phải quyết định: bỏ đoạn ấy ra và đếm xem đã bỏ bao nhiêu, hoặc dừng lại. Trong một danh sách mười con số, số -1 đúng là đập vào mắt. Nhưng hôm nay không ai nói được sau này ai sẽ gọi hàm.
:::

::: answer exr:f6-04-cut-a-task
Một cách cắt có thể dùng gồm bốn hàm: diện tích một chiếc lá tính bằng cm², trung bình của các diện tích lá, số lá của cây, và tổng diện tích lá của cây tính bằng m².
:::

::: hint exr:f6-04-cut-a-task
Hãy bắt đầu từ cuối: bạn sẽ nhân hai con số nào để có câu trả lời? Mỗi số ấy là kết quả của một hàm. Một hàm là `leavesOnTree(leavesCounted, twigsCounted, twigsOnTree int) (float64, error)`. Nó cần có lỗi, vì số cành con đã đếm có thể bằng 0. Chiếc lá và cả cây thì có `leafCm2(longCm, wideCm float64) float64` và `treeM2(leaves, meanLeafCm2 float64) float64`. Việc đổi từ cm² sang m², tức là chia cho 10 000, chỉ nên nằm trong một hàm. Trung bình của mười diện tích cần một danh sách giá trị, đó là chủ đề của Chương 5.
:::

::: answer exr:f6-04-letters-n
`GGNAAT` cho 0,4 và một chữ N. `NNN` cho một lỗi, vì không có chữ nào đã biết. `GGXA` cho một lỗi về chữ X ở vị trí 3.
:::

::: hint exr:f6-04-letters-n
Hãy dùng ba ô chứa số nguyên: một ô cho G và C, một ô cho các chữ đã biết, một ô cho N. Một chữ G cộng 1 vào hai trong số đó. Hãy chia cho số chữ đã biết chứ không chia cho `len(s)`, và trước khi chia hãy hỏi xem có chữ nào không. Trong `GGNAAT` có năm chữ đã biết, và hai chữ là G hoặc C. Dòng đầu tiên là `func gcOfKnown(s string) (float64, int, error)`. Khi có lỗi, hãy cho tỉ lệ bằng 0 và nói rõ như vậy trong chú thích.
:::

::: answer exr:f6-04-six-over-width
1. $\pi d^2 / (\pi d^3/6) = 6/d$. 2. $6 d^2/d^3 = 6/d$. 3. $4/d$, nhỏ nhất trong ba hình. 4. $\qty{12}{\micro m}$.
:::

::: hint exr:f6-04-six-over-width
Một khối lập phương có sáu mặt, mỗi mặt có diện tích $d^2$. Với sợi dài, hãy trải mặt bên của một hình trụ dài $L$ ra: đó là một hình chữ nhật $\pi d$ nhân $L$, và thể tích là $\pi d^2 L/4$. Chiều dài biến mất khỏi tỉ số. Với câu cuối, hãy cho $6/d$ bằng 0,5. Vậy mà rễ cây và nấm lại dùng các sợi dài. Một sợi có thể dài thêm mà không mất gì, vì tỉ số của nó không phụ thuộc vào $L$. Một khối cầu lớn lên thì rộng ra.
:::

::: answer exr:f6-04-find-the-sign
1. Cả hai đầu vào có cùng kiểu, và phép trừ theo thứ tự nào cũng đúng ngữ pháp Go. 2. Ví dụ một lần gọi với các số đã biết đáp số, một lần chạy với dữ liệu mô phỏng, và một lần chạy với một protein đã biết hình dạng; cả ba đều tìm ra lỗi. 3. Ảnh gương có cùng các khoảng cách và cùng các góc như vật thật.
:::

::: hint exr:f6-04-find-the-sign
Với câu hỏi thứ hai, hãy bắt đầu từ chỗ nhỏ. `difference(5, 3)` phải bằng 2, và việc này mất một phút. Rồi đi lên: một bộ dữ liệu mà bạn biết toàn bộ đáp số. Hãy nghĩ cả tới một cách kiểm tra *không* tìm ra lỗi: chạy chương trình hai lần thì cho cùng một kết quả sai hai lần. Với câu hỏi thứ ba, hãy đưa bàn tay trái ra trước gương. Mọi thứ ở bàn tay trong gương đều đúng, trừ chuyện nó là tay nào. Chỉ có hiểu biết từ bên ngoài mới quyết định được.
:::
