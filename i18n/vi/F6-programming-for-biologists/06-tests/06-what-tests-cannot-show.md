---
title: Điều mà kiểm thử không cho thấy
source: content/F6-programming-for-biologists/06-tests/06-what-tests-cannot-show.md
source_hash: "188e7271"
translator: agent:f6-ch06
reviewed_by: ""
---

Đứng trên cầu nhìn xuống, con sông có vẻ trống không. Bạn thả lưới ở ba chỗ và không bắt được gì. Bạn có viết "sông này không có cá" không? Bạn viết: không có cá ở ba chỗ này, với tấm lưới này, trong ngày hôm nay. Một bài kiểm thử đã đạt là một tấm lưới như thế. Nó cho thấy chương trình đưa ra đáp số đúng với những đầu vào này.

## Đầu vào mà không ai nghĩ tới

Một đồng nghiệp đưa cho bạn một hàm ngắn tính tỉ lệ G và C, kèm các bài kiểm thử cho TCGA, TAA và GCC. Tất cả đều đạt.

```go file=examples/F6/c06silent/main.go region=share
// gcShare gives the share of G and C among the letters of s.
func gcShare(s string) float64 {
    count := 0
    for i := range len(s) {
        if s[i] == 'G' || s[i] == 'C' {
            count++
        }
    }
    return float64(count) / float64(len(s))
}
```

Bạn dùng nó cho một đoạn DNA của ngô. Các tệp chứa cả hệ gene thường có một số chữ cái viết thường: chữ thường đánh dấu các đoạn lặp, tức những đoạn xuất hiện nhiều lần trong hệ gene, và chúng vẫn là base như mọi base khác [@ucschg38]. Ở ngô, gần 85 % hệ gene là những mẩu di động đã tự chép mình hết lần này đến lần khác [@schnable2009]. Vậy có thể có rất nhiều chữ thường. Đây là cùng một đoạn bịa ra, một lần viết ACGCGTGGCATA và một lần với nửa sau được đánh dấu là đoạn lặp, ACGCGTggcata:

```text file=examples/F6/c06silent/session.txt region=run
$ go run .
0.5833333333333334
0.3333333333333333
```

DNA thì vẫn thế, mà hai đáp số là 0,58 và 0,33. Với hàm này, chữ `g` thường không phải là G. Không thông báo, không bài kiểm thử nào hỏng, và hai con số trông đều có thể đúng. Hàm `gcFraction` của Chương 4 làm tốt hơn: nó từ chối chữ thường và cho biết chữ ấy ở chỗ nào.

Sao không kiểm thử mọi đầu vào? Với codon, ta đã làm thế. Nhưng cứ thêm một chữ cái thì số từ DNA tăng gấp 4. Có khoảng $1.2 \times 10^{18}$ từ dài 30 chữ. Một chiếc máy thử được một tỉ từ mỗi giây sẽ cần hơn 36 năm cho chúng, mà 30 chữ mới chỉ là một đoạn DNA ngắn. Với mọi thứ dài hơn, kiểm thử là một mẫu, và từ Tập F4 bạn đã biết một mẫu nói được gì và không nói được gì.

## Cái sai mà bài kiểm thử cũng mắc

Hãy nghĩ lại chuyện nấm men. Giả sử bạn tin rằng 1 phần và 9 phần là pha loãng 9 lần. Khi đó bạn viết 9 vào hàm, và cũng dùng 9 để tính đáp số mong muốn. Bài kiểm thử đạt, mà một phần mười số tế bào của bạn vẫn biến mất. Bài kiểm thử so hai thứ do bạn làm ra. Khi cả hai đến từ cùng một chỗ hiểu lầm, chúng khớp nhau.

Cách chữa là một đáp số từ nơi khác: một ví dụ có lời giải trong sách, một mẫu mà phòng thí nghiệm khác đã đo, hoặc một đồng nghiệp tự tính mà không nhìn vào bài của bạn.

## Câu hỏi đã không được đặt ra

Bài kiểm thử hỏi hàm có làm điều bạn muốn không. Nó không hỏi điều bạn muốn có đúng không. Nếu một nửa số tế bào nấm men đã chết mà bạn đếm hết, thì bài kiểm thử nào cũng đạt, và con số không trả lời câu hỏi "bao nhiêu tế bào còn phân chia được?". Phần này thuộc về việc thiết kế thí nghiệm.

## Một đôi mắt thứ hai

Go còn có thêm một người giúp việc. Lệnh `go vet` đọc chương trình mà không chạy nó, và chỉ ra những dòng trình biên dịch chấp nhận nhưng trông như một chỗ nhầm. Đây là một dòng như thế: `fmt.Printf("%d percent\n", 100*gcShare("TCGA"))`. Chỗ trống `%d` dành cho số nguyên, mà giá trị lại là một `float64`. Chương trình vẫn chạy và in `%!d(float64=50) percent`. Còn `go vet` nói thế này:

```text file=examples/F6/c06silent/session.txt region=vet
$ go vet
main.go:16:14: fmt.Printf format %d has arg 100 * gcShare("TCGA") of wrong type float64
```

Chính những người làm ra `go vet` nói rằng nó đi theo dấu hiệu: không phải báo cáo nào cũng là một vấn đề thật, và nó không tìm ra hết [@govet2026]. Hãy chạy nó trước khi bạn chia sẻ một chương trình.

Vậy có đáng kiểm thử không, khi còn nhiều chỗ bỏ ngỏ đến thế? Có: mỗi bài kiểm thử bạn giữ lại bịt được một lỗ hổng. Chỗ nào còn ngỏ thì bạn nói thẳng ra: "Đã thử trên sáu đoạn đã biết, chỉ với chữ hoa."

::: check chk:f6-06-three-holes
Hãy xếp ba chuyện này vào các loại của mục này. (a) Một chương trình về khối lượng cơ thể chưa bao giờ được thử với một bảng có ô trống. (b) Người viết cho rằng một quả trứng gà nặng \qty{60}{mg}, trong hàm lẫn trong bài kiểm thử. (c) Một chương trình cho đúng số trứng trung bình, nhưng câu hỏi là có bao nhiêu tổ không có trứng nào.
:::
