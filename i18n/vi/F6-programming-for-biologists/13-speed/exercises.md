---
title: Bài tập
source: content/F6-programming-for-biologists/13-speed/exercises.md
source_hash: "67e1f5f1"
translator: agent:f6-ch13
reviewed_by: ""
---

Một sao là một bài ngắn, và ba sao là một dự án nhỏ. Hãy đếm số bước trên giấy trước khi chạy bất cứ thứ gì. Các thời gian trong bài là tưởng tượng, trừ khi bài nói khác.

::: exercise exr:f6-13-slide-by-hand {level=1 kind=computation}
Từ `AAT` trượt dọc `AAAAAAAT`. `findWord` làm bao nhiêu phép so trước khi trả về, và nó cho vị trí nào? Vì sao hệ gene này tốn công hơn một hệ gene có các chữ cái lẫn lộn?
:::

::: exercise exr:f6-13-count-the-rounds {level=1 kind=computation}
Mỗi chương trình sau in ra gì với `n := 10`? Hãy tính bằng tay.

1. `s := 0`, rồi `for range n { s++ }`, rồi `for range n { s++ }`, rồi `fmt.Println(s)`.
2. `s := 0`, rồi `for range n { for range n { s++ } }`, rồi `fmt.Println(s)`.
3. `s := 0`, rồi `for i := range n { for range i { s++ } }`, rồi `fmt.Println(s)`.

Còn với `n := 20`?
:::

::: exercise exr:f6-13-doubling-time {level=1 kind=estimation}
Chương trình A đi dọc một danh sách một lần. Chương trình B so mỗi giá trị với mọi giá trị khác. Chương trình C tra một từ bằng tìm kiếm nhị phân. Với 10 000 giá trị, chúng cần 2 s, 2 s và 0,02 ms. Hãy ước lượng ba thời gian ấy cho 20 000 giá trị, và cho một triệu.
:::

::: exercise exr:f6-13-which-tool {level=1 kind=context}
Đi dọc, danh sách đã xếp, hay map? Hãy chọn cho mỗi việc và nêu lí do.

1. Tìm con nặng nhất trong 344 con chim cánh cụt.
2. Với mỗi đoạn trong một triệu đoạn đọc, nói nó có trong một bảng các trình tự đã biết hay không.
3. Tìm trong danh sách cái tên đứng ngay sau "Panthera" theo bảng chữ cái.
4. Tìm một từ trong một văn bản ngắn, một lần.
:::

::: exercise exr:f6-13-longest-part {level=1 kind=computation}
Một chương trình cần 200 s: 20 s để đọc, 30 s để làm sạch, 140 s cho một vòng lặp qua mọi cặp, và 10 s cho hình vẽ. Bạn sẽ sửa phần nào trước? Nếu chỉ sửa phần ấy, cả chương trình có thể đạt thời gian ngắn nhất là bao nhiêu? Còn nếu chỉ sửa phần hình vẽ thì sao?
:::

::: exercise exr:f6-13-stranger-program {level=2 kind=data}
Chương trình của một người lạ có hàm này. Trong chương trình ấy, `a` giữ các loài cây của một khu vườn và `b` giữ các loài cây của một công viên, và không danh sách nào ghi một loài hai lần.

```go file=examples/F6/c13sol3/main.go region=stranger
func f(a, b []string) int {
    n := 0
    for _, x := range a {
        for _, y := range b {
            if x == y {
                n++
            }
        }
    }
    return n
}
```

1. Hàm này tìm ra điều gì? Hãy đặt cho nó và các ô của nó những cái tên tốt hơn.
2. Với hai danh sách, mỗi danh sách 40 000 tên, nó làm bao nhiêu phép so?
3. Hãy viết một phiên bản làm khoảng 80 000 bước.
4. Dòng nào trong phiên bản của bạn sẽ cho số đếm sai nếu `b` ghi một loài hai lần? Phiên bản của người lạ khi ấy có đúng không?
:::

::: exercise exr:f6-13-missing-words {level=2 kind=data}
Một đồng nghiệp viết một phép tìm kiếm nhị phân khác với @sec:a-better-place-to-look ở hai chỗ nhỏ. Dòng đầu là `low, high := 0, len(list)-1`, và dòng cuối trong vòng lặp là `high = middle - 1`. Vòng lặp vẫn bắt đầu bằng `for low < high`. Hàm trả về `true` hoặc `false`.

1. Hãy thử bằng tay với từng từ trong bảy từ `AC`, `CA`, `CC`, `GT`, `TA`, `TG`, `TT`, theo đúng thứ tự này. Nó bỏ sót những từ nào?
2. Hãy nói trong một câu xem sai ở đâu.
3. Hãy sửa nó bằng một kí tự.
4. Bài kiểm thử nào sẽ tìm ra lỗi này?
:::

::: exercise exr:f6-13-all-places {level=2 kind=computation}
Hãy sửa cách đi dọc để nó cho một slice gồm mọi vị trí của một từ, chứ không chỉ vị trí đầu tiên. Nó cho những vị trí nào với `ATA` trong `GATTACAGATATA`? Bậc tăng trưởng có thay đổi không?
:::

::: exercise exr:f6-13-extra-reads {level=2 kind=computation}
Trước hết hãy xếp các đoạn đọc theo thứ tự. Khi ấy các đoạn giống nhau đứng cạnh nhau. Hãy viết một hàm đếm xem trong 1 000 đoạn đọc có bao nhiêu đoạn lặp lại một đoạn đứng trước nó trong danh sách đã xếp. Đáp số là 324. Con số này khớp ra sao với 3 291 cặp của @sec:count-the-steps-of-a-program? (Gợi ý bằng một trường hợp nhỏ: `ACG`, `ACG`, `ACG`.)
:::

::: exercise exr:f6-13-word-length {level=2 kind=data}
Một từ phải dài bao nhiêu để chỉ có một vị trí trong hệ gene? Với hệ gene của lambda, một chương trình đã đếm xem mỗi độ dài có bao nhiêu từ khác nhau, và bao nhiêu từ trong đó chỉ có ở một vị trí.

```text file=examples/F6/c13sol4/session.txt region=run
$ go run . lambda.fasta lambda-reads.fastq
length  words  at one place
     4    256      0
     6   4053     86
     8  30349  18679
    10  46378  44344
    12  48330  48169
    16  48487  48487
    25  48478  48478
```

1. Có thể có bao nhiêu từ 4 chữ cái khác nhau? Còn từ 8 chữ cái? Hãy so với bảng.
2. Bạn sẽ chọn độ dài nào cho một bảng của lambda, và vì sao không chọn 25?
3. Hãy ước lượng độ dài ngắn nhất dùng được cho hệ gene người, có khoảng 3,1 tỉ chữ cái. Hãy dùng điều này: 4 nhân với chính nó 16 lần là khoảng 4,3 tỉ.
:::

::: exercise exr:f6-13-shared-map {level=2 kind=context}
Một người bạn đếm các loài trong 8 tệp bằng 8 goroutine. Tất cả đều làm `counts[name]++` trên cùng một map. Thường thì chạy được. Một lần nó dừng lại với một lỗi, và một lần tổng số quá nhỏ. Người bạn hỏi: "Tôi có thể chạy lại cho tới khi nó chạy được không?" Hãy trả lời trong ba hoặc bốn câu, và vẽ cách sửa bằng các ô và mũi tên.
:::

::: exercise exr:f6-13-four-thirds {level=2 kind=derivation}
Trong một hệ gene có các chữ cái ngẫu nhiên, mỗi chữ cái khớp với xác suất 1/4. Hãy chứng tỏ rằng một từ không có mặt cần khoảng 4/3 phép so ở mỗi vị trí. Chương trình của @fig:f6-13-growth đã đếm được 1 333 320 phép so cho một triệu chữ cái. Hai con số có khớp nhau không?
:::

::: exercise exr:f6-13-read-a-benchmark {level=2 kind=data}
Hãy đọc hai kết quả benchmark này. (Chúng là tưởng tượng.)

| Tên | Số vòng | Thời gian cho một vòng |
| --- | --- | --- |
| `BenchmarkOld-8` | 1 200 | 1 000 000 ns/op |
| `BenchmarkNew-8` | 1 260 | 950 000 ns/op |

Chương trình mới có nhanh hơn không? Bạn sẽ làm gì trước khi viết điều đó vào báo cáo? Chương trình mới dài hơn 60 dòng. Bạn có chọn nó không?
:::

::: exercise exr:f6-13-your-own-clock {level=3 kind=data}
Hãy lấy một chương trình có đọc tệp mà bạn đã viết cho một chương trước.

1. Viết ra điều bạn đoán: phần nào mất nhiều thời gian nhất?
2. Đặt đồng hồ quanh từng phần, chạy năm lần, và lập một bảng có trung vị và khoảng của mỗi phần.
3. Tính xem mỗi phần có thể cho cái lợi lớn nhất là bao nhiêu.
4. Quyết định: có gì cần làm không? Nếu có, hãy đổi một thứ, giữ phiên bản cũ làm phép thử, rồi đo lại.
:::

::: exercise exr:f6-13-table-and-growth {level=3 kind=computation}
Hãy viết một chương trình đo cách đi dọc và cách lập bảng cho các hệ gene ngẫu nhiên có 1 000, 10 000, 100 000 và 1 000 000 chữ cái. Với mỗi kích thước, hãy lấy 20 từ ngẫu nhiên dài 25 chữ cái, và đo thời gian đi dọc, thời gian lập bảng và thời gian tra từ. Vẽ các thời gian theo độ dài, với cả hai trục logarit. Từ bao nhiêu từ trở lên thì lập bảng có lợi?
:::
