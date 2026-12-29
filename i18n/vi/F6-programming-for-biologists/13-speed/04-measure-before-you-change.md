---
title: Đo trước khi sửa
source: content/F6-programming-for-biologists/13-speed/04-measure-before-you-change.md
source_hash: "681d385a"
translator: agent:f6-ch13
reviewed_by: ""
---

Một sinh viên xách nước từ giếng ra vườn, và việc ấy mất quá nhiều thời gian. Bạn ấy bèn mua một chiếc bình tưới rộng miệng hơn. Ngày làm việc vẫn quá dài, vì phần lớn thời gian nằm ở quãng đường tới giếng. Chưa ai nhìn đồng hồ cả.

Phép tìm của mục trước có bốn phần. Nó đọc hai tệp, nối các dòng của hệ gene thành một văn bản dài, lập bảng, rồi tra các từ. Tất cả mất khoảng một phần ba giây. Bạn muốn nó nhanh hơn. Bạn bắt đầu từ đâu? Hãy viết điều bạn đoán ra giấy trước khi đọc tiếp.

Giờ hãy đặt đồng hồ vào từng phần. `time.Now()` cho thời điểm lúc này, và `time.Since(start)` cho khoảng thời gian đã trôi qua kể từ `start`. Cả hai đến từ bộ đồ nghề `time`.

```go file=examples/F6/c13parts/main.go region=part
start = time.Now()
genome := joinPlus(lines[1:]) // without the line of the name
fmt.Println("join the lines:", time.Since(start))
```

`lines[1:]` bỏ dòng đầu tiên của tệp, dòng giữ cái tên. Ba phần kia cũng có hai dòng như thế kèm hai bên.

```text file=examples/F6/c13parts/session.txt region=run-timed
$ go run . lambda.fasta lambda-reads.fastq
read the files: 6.112605ms
join the lines: 286.324117ms
make the table: 52.183104ms
look up the words: 29.420086ms
835 of 1000 words found
```

`ms` là một phần nghìn giây. Điều bất ngờ nằm ở dòng thứ hai. Việc đọc tệp lẫn việc lập bảng đều không tốn nhiều thời gian nhất. Nối 809 dòng văn bản mất 286 trên 374 ms, khoảng ba phần tư của tất cả. Bạn có đoán ra không? Chúng tôi thì không. Đó là lí do phải đo. @fig:f6-13-time-parts cho thấy bốn phần ấy, và một chỗ sửa sẽ làm chúng thay đổi ra sao.

::: figure fig:f6-13-time-parts {fig=f6-13-time-parts width=1 alt="Hai thanh thời gian tính bằng ms. Trước: đọc 6, nối 286, lập bảng 52, tra từ 29, tổng cộng 374. Sau khi sửa: đọc 6, nối 2, lập bảng 52, tra từ 29, tổng cộng 90. Thang đo đi từ 0 đến 400."}
Các phần của thời gian, trước và sau một chỗ sửa. Các con số đã được làm tròn. Phần nối dài nhất, và chỉ sửa phần này mới thay đổi được nhiều.
:::

Điều gì ở đó mất nhiều thời gian đến vậy? Hãy nhìn hàm đầu trong hai hàm này.

```go file=examples/F6/c13parts/main.go region=join
// joinPlus puts the lines of a genome together with +=.
func joinPlus(lines []string) string {
    genome := ""
    for _, line := range lines {
        genome += line // a new text, as long as all lines so far
    }
    return genome
}

// joinBuilder does the same with a strings.Builder.
func joinBuilder(lines []string) string {
    var genome strings.Builder
    for _, line := range lines {
        genome.WriteString(line)
    }
    return genome.String()
}
```

Trong Go, một văn bản không thay đổi được. Vì thế `genome += line` không viết tiếp vào sau văn bản cũ. Nó tạo một văn bản mới và chép tất cả chữ cái vào đó, cả những chữ cũ lẫn 60 chữ mới. Ở dòng 800, nó chép khoảng 48 000 chữ cái để thêm được 60 chữ. Tính chung, máy dời khoảng 20 triệu chữ cái cho một hệ gene 48 502 chữ. Lại là bữa tiệc của @sec:count-the-steps-of-a-program, trong một dòng ngắn: hệ gene gấp đôi, số lần chép gấp bốn. `strings.Builder` của Chương 8 giữ sẵn những ô trống ở cuối, nên phần lớn các dòng chỉ được viết một lần.

## Một chiếc đồng hồ chưa đủ

Bạn có thể chạy lại chương trình và được những thời gian khác. Máy còn việc khác phải làm, và một phép đo chỉ dài 2 ms rất dễ bị quấy rầy. Vì thế Go có một công cụ lặp lại một việc nhỏ nhiều lần rồi cho trung bình. Nó được gọi là benchmark (phép đo tốc độ), và nó đứng trong một tệp kiểm thử, bên cạnh các bài kiểm thử của Chương 6.

```go file=examples/F6/c13parts/main_test.go region=bench
func BenchmarkJoinPlus(b *testing.B) {
    lines, err := readLines(fasta)
    if err != nil {
        b.Fatal(err)
    }
    for b.Loop() {
        joinPlus(lines[1:])
    }
}
```

Tên bắt đầu bằng `Benchmark`, và ô `b` có kiểu `*testing.B`. Các dòng trước vòng lặp chuẩn bị công việc và không được tính. `for b.Loop()` quay cho tới khi phép đo đủ dài, khoảng một giây nếu bạn không dặn gì khác [@gotesting2026]. Một benchmark thứ hai làm như vậy cho `joinBuilder`. Bạn chạy chúng bằng `go test -bench .`, trong đó dấu chấm nghĩa là "tất cả". Phần sau dấu gạch `|` chỉ cho các dòng kết quả đi qua.

```text file=examples/F6/c13parts/session.txt region=bench-timed
$ go test -bench . | grep Benchmark
BenchmarkJoinPlus-2               30     213185015 ns/op
BenchmarkJoinBuilder-2           700       1814228 ns/op
```

Hãy đọc các dòng từ trái sang phải. Việc thứ nhất được lặp lại 30 lần, và một vòng mất 213 185 015 ns. Một ms có một triệu ns, nên đây là 213 ms. Việc thứ hai được lặp lại 700 lần, mỗi vòng 1,8 ms. Ở việc này, builder nhanh hơn khoảng 118 lần. (Phần `-2` nói chương trình được dùng bao nhiêu lõi.)

Chiếc đồng hồ lúc đầu nói 286 ms, còn benchmark nói 213 ms cho cùng một việc. Trên một chiếc máy bận rộn, những chênh lệch như thế là bình thường. Hãy báo cáo thời gian như bạn báo cáo chiều dài lá: kèm số lần lặp lại, độ phân tán và các điều kiện. Và đừng tin một mức nhanh hơn chỉ vài phần trăm.

## Một chỗ sửa cho được bao nhiêu?

Sau khi sửa, chương trình cần $374 - 286 + 2 = 90$ ms, khoảng một phần tư thời gian trước đó. Việc nối nhanh hơn 118 lần, nhưng cả chương trình chỉ nhanh hơn bốn lần, vì các phần khác vẫn như cũ.

Giờ hãy lật ngược chuyện này lại, trước khi bạn bắt tay vào sửa. Giả sử bạn đã làm cho phần tra từ nhanh hơn thay vì phần nối, nhanh đến mức nó không mất chút thời gian nào. Bạn sẽ bớt được 29 trên 374 ms, tức là 8 %. Không tài nghệ nào trên đời lấy thêm được gì từ phần ấy. Vậy hãy đo trước, và sửa phần dài nhất. Rồi đo lại, vì lúc này một phần khác đã thành dài nhất.

::: check chk:f6-13-largest-saving
Một chương trình cần 100 s: 5 s để đọc, 80 s để so và 15 s để ghi. Bạn làm cho phần so nhanh hơn mười lần. Chương trình mất bao lâu? Còn nếu bạn làm cho phần đọc nhanh hơn mười lần thì sao?
:::
