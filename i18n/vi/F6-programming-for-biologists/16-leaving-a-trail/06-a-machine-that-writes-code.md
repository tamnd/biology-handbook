---
title: Cái máy viết mã nguồn
source: content/F6-programming-for-biologists/16-leaving-a-trail/06-a-machine-that-writes-code.md
source_hash: "aeb27e02"
translator: agent:f6-ch16
reviewed_by: ""
---

Khi có người ghi lại đàn chim sẻ, mỗi lần có mấy con ở cùng nhau? Hãy lấy ba bản ghi trong bảng: bốn con, một ô trống, hai con. Bạn đã có câu trả lời trong đầu. Hai bản ghi có đếm, và sáu con chia cho hai là ba.

Có những cái máy viết được mã nguồn. Bạn gõ một yêu cầu bằng lời thường, và một chương trình hiện ra. Hãy nhờ một cái máy như thế viết "một hàm cho biết số chim trung bình trong mỗi bản ghi". Hàm dưới đây được viết cho cuốn sách này, với một lỗi do chúng tôi chọn, vì đó là lỗi mà Chương 7 đã dạy bạn nhìn ra. Hãy đọc nó trước khi đọc tiếp:

```go file=examples/F6/c16machine/main.go region=faulty
// meanBirds returns the average number of birds per record.
func meanBirds(cells []string) float64 {
    total := 0
    for _, cell := range cells {
        birds, _ := strconv.Atoi(cell)
        total += birds
    }
    return float64(total) / float64(len(cells))
}
```

Nó có chú thích và những cái tên tốt, và nó dịch được. Bạn có dùng nó không?

## Đọc, rồi kiểm thử

Hãy coi văn bản này như công việc của một người mà bạn không quen. Họ không thể biết cái bảng của bạn, và người kí tên dưới kết quả là bạn.

Hãy đi qua từng dòng. `strconv.Atoi` trả về một con số và một lỗi, và lỗi ấy đi vào cái tên trống `_`. Đến đây người đọc phải dừng lại. `Atoi` cho gì với một ô trống? Con số 0, và một lỗi mà không ai nhìn đến. Vậy là ô trống thành một đàn có không con chim.

Nếu bạn không nhìn ra thì bài kiểm thử sẽ nhìn ra. Bạn đã có sẵn câu trả lời đúng, vì bạn làm nó bằng tay trước khi thấy mã nguồn:

```go file=examples/F6/c16machine/testdata/known_test.go.txt region=known
func TestMeanBirds(t *testing.T) {
    got := meanBirds([]string{"4", "", "2"})
    if got != 3 {
        t.Errorf("4, empty, 2: got %v birds, want 3", got)
    }
}
```

```text file=examples/F6/c16machine/session.txt region=test
$ go test .
--- FAIL: TestMeanBirds (0.00s)
    known_test.go:9: 4, empty, 2: got 2 birds, want 3
FAIL
FAIL    machine 0.305s
FAIL
```

@fig:f6-16-three-cells cho thấy chuyện gì đã xảy ra với ba bản ghi.

::: figure fig:f6-16-three-cells {fig=f6-16-three-cells width=1 alt="Ba bản ghi. Ở bản ghi thứ nhất có người đếm được bốn con chim sẻ, ở bản ghi thứ hai con số bị trống, ở bản ghi thứ ba có hai con. Sáu con trong hai bản ghi có đếm cho 3, và sáu con trong ba bản ghi cho 2."}
Vẫn sáu con chim ấy, chia cho hai bản ghi hoặc cho ba. Phép tính nào cũng dễ. Chỉ có ý nghĩa của ô trống mới phân định được giữa hai phép tính.
:::

Bản sửa bỏ các ô trống ra, và cho biết nó đã dùng bao nhiêu bản ghi:

```go file=examples/F6/c16machine/main.go region=repaired
// meanCounted leaves out the records without a number of birds.
func meanCounted(cells []string) (mean float64, counted int) {
    total := 0
    for _, cell := range cells {
        birds, err := strconv.Atoi(cell)
        if err != nil {
            continue
        }
        total += birds
        counted++
    }
    return float64(total) / float64(counted), counted
}
```

Trên bảng thật, hai hàm cho ra:

```text file=examples/F6/c16machine/session.txt region=run
$ go run . records.csv
first version: 7.35 birds per record
repaired:      8.57 birds in 1083 records
```

Con số thứ nhất nhỏ hơn mức đúng hơn một con chim, và trông nó cũng tốt như con số thứ hai.

Cũng nên để ý rằng các ô trống phải được đếm cho câu hỏi của @sec:a-mistake-and-its-repair và phải bỏ ra cho câu hỏi này. Cái máy chỉ nhận được lời của yêu cầu. Câu hỏi là của bạn.

## Bốn quy tắc

1. **Biết trước một câu trả lời.** Hãy làm một trường hợp nhỏ bằng tay trước khi nhờ viết mã nguồn, và biến nó thành một bài kiểm thử. Nếu bạn nhờ cái máy viết luôn bài kiểm thử, cả hai có thể mang cùng một lỗi.
2. **Đọc từng dòng.** Nếu bạn không giải thích được một dòng cho bạn mình nghe, dòng ấy không được vào dự án.
3. **Giữ giấy phép.** Nếu bạn thấy một đoạn lấy từ tác phẩm của người khác, giấy phép của nó vẫn còn hiệu lực. Nếu bạn không biết một đoạn dài từ đâu ra, hãy bỏ nó.
4. **Nói rằng bạn đã dùng nó.** Một câu trong lời nhắn của *commit* hoặc trong phần phương pháp là đủ: dùng cho phần nào, và bạn đã kiểm tra ra sao. Trường học và tạp chí có quy định riêng. Hãy đọc chúng trước.

Và một quy tắc về sự cẩn thận: những gì bạn gõ vào một dịch vụ như thế có thể đi đến máy tính của người khác. Tên người, nơi ở của các loài hiếm và dữ liệu chưa công bố không thuộc về chỗ đó.

Những gì các máy này làm được thì thay đổi. Lí do của các quy tắc thì không: một kết quả mang tên bạn là của bạn, dù ai đã gõ ra chương trình.

::: check chk:f6-16-average-of-what
Bạn đưa cho `meanCounted` một bảng mà mọi ô đều trống. Khi vòng lặp kết thúc nó giữ hai giá trị nào, và dòng cuối khi đó chia cái gì cho cái gì?
:::
