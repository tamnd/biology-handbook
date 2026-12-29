---
title: Nhiều bàn tay cùng lúc
source: content/F6-programming-for-biologists/13-speed/05-many-hands-at-once.md
source_hash: "5c68b9ac"
translator: agent:f6-ch13
reviewed_by: ""
---

Một lớp học phải đếm hạt trong một bao. Thầy giáo đưa cho mỗi nhóm trong bốn nhóm một cốc đầy, và mỗi nhóm đếm cốc của mình. Cuối cùng, bốn con số được viết lên bảng, và có người cộng chúng lại. Cách này nhanh gấp khoảng bốn lần một nhóm.

Bây giờ hãy cho bốn nhóm dùng chung một tờ giấy. Một em đọc số 57 trên đó, đếm một hạt, rồi viết 58. Cùng lúc ấy, một em khác cũng đã đọc 57 và cũng viết 58. Hai hạt đã được đếm, mà con số chỉ tăng một.

Máy tính của bạn có lẽ có nhiều lõi, và mỗi lõi có thể tự mình chạy một chương trình.

::: definition def:f6-13-parallel-program (Chương trình song song)
**Chương trình song song** là chương trình chia công việc của nó cho nhiều người làm, và họ làm các bước của mình cùng một lúc.
:::

Trong Go, một người làm như thế được gọi là goroutine. Chữ `go` trước một lời gọi cho hàm ấy bắt đầu như một người làm mới, và dòng sau nó chạy tiếp ngay, không chờ. Ta hãy dựng cả hai lớp học, lớp làm sai trước.

## Bốn bàn tay, một ô

Việc cần làm là đếm các chữ G và C trong hệ gene của lambda. Để những người làm có đủ việc, chương trình đặt 1 000 bản của hệ gene nối tiếp nhau. Một bản có 12 820 chữ G và 11 362 chữ C, nên đáp số đúng là 24 182 000.

```go file=examples/F6/c13race/main.go region=wrong
// countWrong counts G and C with four workers that share one box.
func countWrong(genome string) int {
    total := 0
    quarter := len(genome) / 4
    var group sync.WaitGroup
    for k := range 4 {
        part := genome[k*quarter : (k+1)*quarter]
        group.Go(func() { // start a worker, do not wait for it
            for _, letter := range part {
                if letter == 'G' || letter == 'C' {
                    total++ // all four write in this box
                }
            }
        })
    }
    group.Wait() // here the four come together again
    return total
}
```

Một `sync.WaitGroup` là danh sách những người làm chưa xong việc. `group.Go` ghi một người làm vào danh sách và cho người ấy bắt đầu. Người làm là một hàm không tên, được viết ngay tại chỗ giữa `func() {` và `}`. `group.Wait()` dừng lại cho tới khi danh sách trống [@gosync2026]. Bốn người làm nhận mỗi người một phần tư. Chương trình được chạy một lần và đếm ba lượt.

```text file=examples/F6/c13race/session.txt region=run-timed
$ go run . lambda.fasta
23969925 letters G and C
23847291 letters G and C
23764726 letters G and C
```

Ba lượt, ba con số, và không số nào đúng. Từ 212 000 đến 418 000 chữ cái đã biến mất. Không có thông báo lỗi nào. Trong một lần chạy khác cùng ngày, một trong các số đếm lại đúng, và đó là điều tệ nhất: một bài kiểm thử có thể qua hôm nay rồi hỏng ngày mai. @fig:f6-13-lost-count cho thấy một lần đếm bị mất ra sao.

::: figure fig:f6-13-lost-count {fig=f6-13-lost-count width=1 alt="Ba thời điểm của ô chung total và hai người làm. Thứ nhất: total giữ 57, và cả hai người làm đọc 57. Thứ hai: mỗi người làm giữ 58 trong tay mình. Thứ ba: cả hai ghi 58, nên total giữ 58. Một dòng chú thích nói hai chữ cái đã được đếm mà ô chỉ tăng một."}
Ba thời điểm của `total++`. Nó trông như một bước, nhưng máy đọc, cộng rồi ghi.
:::

::: definition def:f6-13-data-race (Tranh chấp dữ liệu)
**Tranh chấp dữ liệu** là lỗi của một chương trình song song, trong đó hai người làm dùng cùng một ô vào cùng một lúc, và ít nhất một trong hai người ghi vào ô ấy.
:::

Bạn không thể tìm ra một lỗi như thế bằng cách nhìn chằm chằm vào các con số. Nhưng Go có một công cụ canh các ô trong khi chương trình chạy. Với chương trình của ta, `go run -race .` đã in `WARNING: DATA RACE` (cảnh báo: tranh chấp dữ liệu) và nêu đúng dòng có `total++`. Khi bị canh như vậy, chương trình chậm đi vài lần, và công cụ chỉ tìm ra những tranh chấp xảy ra trong lần chạy ấy [@gorace2026]. Vì thế hãy dùng nó cùng các bài kiểm thử của bạn.

## Mỗi bàn tay một ô

Cách sửa là lớp học làm đúng: đếm trong cốc của riêng mình, và nộp con số khi xong. Để nộp, Go có kênh (channel). `make(chan int)` tạo một kênh cho số nguyên. `totals <- mine` gửi đi, còn `<-totals` chờ cho tới khi có gì đó đến rồi nhận lấy. Lần này những người làm thực hiện phép tìm chậm của @sec:a-program-that-runs-all-night. Mỗi từ độc lập với mọi từ khác, nên không ai phải chờ người bên cạnh.

```go file=examples/F6/c13hands/main.go region=hands
// countFound gives each worker its own share of the words. A worker
// counts in its own box and sends its total through a channel.
func countFound(genome string, words []string, workers int) int {
    totals := make(chan int)
    for k := range workers {
        go func() {
            mine := 0
            for i := k; i < len(words); i += workers {
                if isThere(genome, words[i]) {
                    mine++
                }
            }
            totals <- mine // send
        }()
    }
    found := 0
    for range workers {
        found += <-totals // wait for the next total, and take it
    }
    return found
}
```

Với bốn người làm, người số 0 nhận các từ 0, 4, 8 và cứ thế, còn người số 1 nhận 1, 5, 9. Ô `mine` thuộc về một người làm. Chỉ vòng lặp cuối đụng tới `found`, và nó chạy ở một chỗ duy nhất.

```text file=examples/F6/c13hands/session.txt region=run-timed
$ go run . lambda.fasta lambda-reads.fastq
1 workers, 835 found, 382ms
2 workers, 835 found, 176ms
4 workers, 835 found, 225ms
8 workers, 835 found, 275ms
```

Hàng nào cũng cho số đếm 835. Mỗi thời gian là lần ngắn nhất trong 40 lần chạy, vì những việc khác trên máy có thể làm một lần chạy dài thêm chứ không bao giờ ngắn đi. Hai người làm cần khoảng một nửa thời gian của một người. Nhưng bốn và tám người làm không được lợi thêm gì. Chương trình của chúng tôi chỉ được dùng hai lõi, và tám người làm trên hai lõi phải thay phiên nhau.

Còn một giới hạn thứ hai. Có phần việc không chia được: phải có người đọc tệp và cộng các tổng. Giả sử một chương trình mất 100 phút, và 10 phút trong đó không chia sẻ được. Với 9 người làm, phần còn lại mất 10 phút, nên tất cả mất 20 phút. Với 90 người làm thì mất 11 phút. Dù có bao nhiêu người làm, thời gian vẫn trên 10 phút. Đây cũng là ý của @sec:measure-before-you-change: phần bạn không đổi đặt ra giới hạn. Ý này mang tên Gene Amdahl, người đã viết về nó năm 1967 [@amdahl1967].

Vậy nhiều bàn tay cho một hệ số không đổi, tốt nhất là bằng số lõi. Một thuật toán tốt hơn đã cho ta hệ số 1 000 ở phần tra từ. Hãy chọn thuật toán tốt hơn trước đã.

::: check chk:f6-13-share-the-work
Năm người làm phải tìm đoạn dài nhất trong 10 000 đoạn đọc. Mỗi người giữ gì trong ô của mình, và cuối cùng thì làm gì?
:::

::: check chk:f6-13-hands-limit
Một chương trình dài 60 phút có 6 phút không chia sẻ được. Với 6 người làm trên 6 lõi, nó mất bao lâu? Dù có bao nhiêu người làm, thời gian không thể xuống dưới mức nào?
:::
