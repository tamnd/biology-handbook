---
title: Thừa một bước
source: content/F6-programming-for-biologists/03-choices-and-loops/06-one-step-too-many.md
source_hash: "177a39c7"
translator: agent:f6-ch03
reviewed_by: ""
---

Bạn gieo đậu dọc theo một sợi dây dài \qty{100}{cm}, cứ \qty{10}{cm} một hạt. Bạn cần bao nhiêu hạt? Nhiều người nói mười. Hãy đi dọc theo sợi dây: có một hạt ở 0, một hạt ở 10, một hạt ở 20, và hạt cuối ở 100. Tất cả là mười một. Có mười khoảng cách, và số hạt nhiều hơn số khoảng cách một hạt.

Trong một vòng lặp, lỗi này hiện ra ở hai đầu: vòng đầu và vòng cuối. Chương trình này là chuyến đi dọc `ATGCGA` với một dấu mới, `<=` thay cho `<`:

```go file=examples/F6/c03toofar/main.go region=line
for i := 0; i <= len(dna); i++ {
```

```text file=examples/F6/c03toofar/session.txt region=run
$ go run .
panic: runtime error: index out of range [6] with length 6

goroutine 1 [running]:
main.main()
    /home/reader/toofar/main.go:12 +0xf0
exit status 2
```

Hãy đọc lá thư. Dòng đầu nêu lí do: `index out of range [6] with length 6`, nghĩa là chỉ số 6 nằm ngoài một văn bản dài 6. Văn bản có 6 chữ cái, và có người đòi chữ có chỉ số 6. Không có chữ nào như thế, vì các chỉ số chạy từ 0 đến 5, như @fig:f6-03-one-step-too-many cho thấy. Từ `panic` (hoảng loạn) có nghĩa là chương trình gặp một điều khiến nó không thể đi tiếp, và nó dừng ngay. Xuống dưới nữa là địa chỉ trong văn bản của bạn, `main.go` với một số dòng: dòng mà ở đó chữ cái được đọc. Dòng có `goroutine` và con số có `0x` giúp những người xây dựng các chương trình lớn, và bạn có thể bỏ qua.

Lần này trình biên dịch không nói gì. Ngữ pháp đúng, và lỗi chỉ lộ ra trong khi chạy, ở vòng thứ bảy.

::: figure fig:f6-03-one-step-too-many {fig=f6-03-one-step-too-many width=1 alt="Một mạch DNA là một hàng sáu ô với các chữ cái A T G C G A, đầu 5' bên trái và đầu 3' bên phải. Phía trên các ô là các số từ 1 đến 6, ghi chữ cái, cho người. Phía dưới các ô là các số từ 0 đến 5, ghi chỉ số, trong Go. Sau ô cuối là một ô trống đứt nét với chỉ số 6 ở dưới, ghi không có chữ nào."}
Hai cách đếm trên một mạch. Số thứ tự của chữ cái cho người bằng chỉ số trong Go cộng 1. Chỉ số 6 là một bước vượt quá đầu cuối.
:::

::: example ex:f6-03-where-is-letter-n (Từ cách đếm này sang cách đếm kia)
Một bài báo nói có một đột biến ở chữ số 4 của `ATGCGA`. Trong Go đó là `dna[3]`, vì $4 - 1 = 3$. Đó là chữ C: trong @fig:f6-03-one-step-too-many, chữ C có số 4 ở trên và số 3 ở dưới.

Chương trình của bạn tìm thấy thứ gì đó ở chỉ số 5 và bạn cần báo cáo lại. Với người đọc, đây là chữ số $5 + 1 = 6$, chữ A cuối cùng.

Trong một văn bản có $n$ chữ cái, chữ số $n$ có chỉ số $n - 1$. Vậy một vòng lặp qua mọi chỉ số bắt đầu ở 0 và chạy chừng nào `i < n`.
:::

## Bước bị thiếu trong im lặng

Cú panic là một lỗi tử tế, vì nó đã báo cho bạn. Lỗi ở đầu bên kia thì im lặng. Nhà sinh học đếm từ 1, nên họ thấy tự nhiên khi bắt đầu vòng lặp bằng `i := 1`. Sáu chữ cái này là mới, và phần còn lại của vòng lặp vẫn như trước.

```go file=examples/F6/c03falsestart/main.go region=loop
dna := "GCATTA"
gc := 0
for i := 1; i < len(dna); i++ {
```

Nó in `1 of 6 letters are G or C`. Hãy đếm bằng tay: G và C đều có mặt, nên câu trả lời là 2. Chương trình đã bỏ sót chữ G, vì chữ G có chỉ số 0 còn chuyến đi bắt đầu ở 1. Không có thông báo nào, và một con số trông hợp lí.

Có một chi tiết hiểm. Với các chữ cái của chương trình trước, `ATGCGA`, vòng lặp có lỗi này cho 3, và như thế là đúng, vì chữ mà nó bỏ sót là chữ A. Một phép thử cho kết quả đúng không chứng minh được vòng lặp là đúng. Hãy chọn một phép thử có thứ để tìm ở chỗ đầu tiên và ở chỗ cuối cùng.

Hai thói quen bắt được phần lớn các lỗi này:

- Hãy hỏi ô `i` chứa gì trong vòng đầu và trong vòng cuối.
- Thử vòng lặp trên một văn bản ngắn có thứ bạn tìm ở cả hai đầu, chẳng hạn `GAAAAC`.

Và khi bạn cần mỗi thứ đúng một lần, hãy để `range` đếm: không có giới hạn nào phải viết, nên cũng không có giới hạn nào để viết sai.

::: check chk:f6-03-first-and-last
Một vòng lặp phải in các chữ cái từ số 10 đến số 20 của một gene, đếm theo cách của nhà sinh học, kể cả hai đầu. Chỉ số đầu là bao nhiêu và chỉ số cuối là bao nhiêu? Có bao nhiêu chữ cái được in?
:::
