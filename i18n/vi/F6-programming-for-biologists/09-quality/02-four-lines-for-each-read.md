---
title: Bốn dòng cho mỗi đoạn đọc
source: content/F6-programming-for-biologists/09-quality/02-four-lines-for-each-read.md
source_hash: "08228c27"
translator: agent:f6-ch09
reviewed_by: ""
---

Một nghìn đoạn nhỏ của một virus nằm trong một tệp, và một nghìn hàng mức ngờ cũng vậy. Bạn ghi chúng ra sao để không mức ngờ nào lạc mất chữ cái của nó? Tệp `lambda-reads.fastq` dùng bốn dòng cho mỗi đoạn đọc. @fig:f6-09-four-lines cho thấy phần đầu của đoạn đọc trong câu chuyện mở đầu.

::: figure fig:f6-09-four-lines {fig=f6-09-four-lines width=1 alt="Bốn hàng trên một tờ giấy. Hàng 1, tên @SRR22857920.64 64/2. Hàng 2, hai mươi chữ cái, G C T G C A T T C T G C G G T A A G C A. Hàng 3, một dấu cộng. Hàng 4, hai mươi kí hiệu, > > A 1 A 1 D F F F @ B 1 A E 1 F 1 A 1. Một khung nối chữ cái thứ tư, G, với kí hiệu thứ tư, 1."}
Đoạn đọc 64, 20 chữ cái đầu trong số 154. Dòng 4 có một kí hiệu cho mỗi chữ cái của dòng 2, theo cùng thứ tự, nên kí hiệu thứ tư thuộc về chữ cái thứ tư.
:::

Đây là **định dạng FASTQ**, một tệp văn bản có bốn dòng cho mỗi đoạn đọc. Chữ Q là viết tắt của "quality", chất lượng, và phần còn lại lấy từ định dạng FASTA của Chương 8. Dòng tên trong tệp của ta chứa số của bản ghi công khai và số của đoạn đọc, còn `/2` nói rằng đoạn đọc này đến từ đầu thứ hai của đoạn DNA.

## Bằng tay

Hãy lấy bút chì và một tệp có hai đoạn đọc tí hon, một ví dụ với các chữ cái tự đặt.

`@first`, `GAT`, `+`, `II5`, `@second`, `CC`, `+`, `I+`

Bạn đọc bốn dòng và ghi chúng lên một tấm thẻ. Trước khi đi tiếp, bạn kiểm tra tấm thẻ. Dòng 1 có bắt đầu bằng `@` không? Dòng 3 có bắt đầu bằng `+` không? Dòng 2 và dòng 4 có dài bằng nhau không? Cả hai thẻ đều đạt. Rồi bạn tìm thêm dòng, không thấy, và dừng lại.

## Chương trình

Tấm thẻ là một *struct* có ba văn bản. Hàm `nextRead` điền mỗi lần một thẻ.

```go file=examples/F6/c09count/main.go region=next
// read holds one sequencing read of a FASTQ file.
type read struct {
    name, letters, scores string
}

// nextRead takes the next four lines of the file. The answer false
// means that the file has no more reads.
func nextRead(lines *bufio.Scanner) (read, bool, error) {
    var four []string
    for len(four) < 4 && lines.Scan() {
        four = append(four, lines.Text())
    }
    if len(four) == 0 {
        return read{}, false, lines.Err()
    }
    good := len(four) == 4 && strings.HasPrefix(four[0], "@") &&
        strings.HasPrefix(four[2], "+") &&
        len(four[1]) == len(four[3])
    if !good {
        return read{}, false, fmt.Errorf("broken read: %q", four[0])
    }
    return read{four[0], four[1], four[3]}, true, nil
}
```

Ô `lines` là một *scanner*, như trong Chương 7, Tệp và bảng. Nó nhớ chỗ của mình trong tệp. Hãy đi theo lần gọi cho tấm thẻ thứ hai.

| Dòng | Máy làm gì | Các ô chứa gì lúc này |
| --- | --- | --- |
| `var four []string` | tạo một *slice* rỗng | `four` rỗng |
| `for len(four) < 4 && lines.Scan()` | lấy một dòng khi trong *slice* còn ít hơn bốn dòng | `@second`, rồi `CC`, `+`, `I+` |
| `good := ...` | làm ba phép kiểm tra | `good` là `true` |
| `return read{four[0], four[1], four[3]}, true, nil` | đưa ra tấm thẻ, từ `true`, và không có lỗi | dòng dấu cộng bị bỏ ra |

Ở lần gọi thứ ba, `lines.Scan()` trả lời `false` ngay, và hàm cũng vậy: không còn đoạn đọc nào. Một tệp kết thúc giữa chừng một tấm thẻ sẽ cho một lỗi kèm tên của tấm thẻ ấy.

Hàm `main` gọi `nextRead` cho tới khi nó trả lời `false`, và đếm số đoạn đọc cùng số chữ cái.

```text file=examples/F6/c09count/session.txt region=run
$ go run . lambda-reads.fastq
1000 reads
154000 letters
```

Hệ gene của virus có 48 502 chữ cái. Nếu các đoạn nằm trải đều, mỗi chữ cái của virus sẽ được đọc khoảng ba lần.

**Đổi một dòng.** Viết `len(four) < 3` trong vòng lặp. Tấm thẻ đầu tiên chứa gì, và chương trình nói gì?

## Kí hiệu đứng ở hai chỗ

Mỗi cái tên bắt đầu bằng `@`. Vậy sao không đếm các dòng bắt đầu bằng `@`? Chương trình `c09atsign` làm việc đó bằng một vòng lặp ngắn.

```text file=examples/F6/c09atsign/session.txt region=run
$ go run . lambda-reads.fastq
1001 reads
```

Thừa một đoạn đọc, và không có thông báo nào. *Shell* có thể chỉ ra dòng gây lỗi. Phần đầu của lệnh in các dòng bắt đầu bằng `@`, kèm số dòng. Phần thứ hai bỏ đi các tên, tức là các dòng có `SRR`.

```text file=examples/F6/c09atsign/session.txt region=which
$ grep -n '^@' lambda-reads.fastq | grep -v SRR | cut -c 1-40
3344:@BBBBBBFFFFFG4AFGFGGGGGGGHHFHHHHHHH
```

::: pitfall pit:f6-09-count-the-names (Đừng đếm đoạn đọc theo kí hiệu đầu tiên)
Dấu `@` cũng là một trong các kí hiệu của dòng điểm, và ở đó nó có thể đứng ở bất cứ đâu, kể cả đầu dòng [@cock2010]. Một chương trình đi tìm `@` sẽ coi dòng ấy là một cái tên. Hãy đếm số dòng rồi chia cho bốn, hoặc đọc mỗi lần bốn dòng và kiểm tra từng tấm thẻ.
:::

Dòng 3 344 là dòng thứ tư của đoạn đọc 836, vì 4 nhân 836 là 3 344. Trong một tệp có một trăm triệu đoạn đọc, một lỗi như thế có thể bịa ra một trăm nghìn đoạn đọc mà không sinh vật nào từng có.

::: check chk:f6-09-unequal
Trong một tấm thẻ, dòng 2 có 154 chữ cái và dòng 4 có 153 kí hiệu. Vì sao chương trình phải dừng ở đây, dù nó có thể đoán kí hiệu cuối cùng?
:::
