---
title: Khung đọc mở trong một virus
source: content/F6-programming-for-biologists/08-sequences/05-open-frames-in-a-virus.md
source_hash: "d68fef77"
translator: agent:f6-ch08
reviewed_by: ""
---

Bạn có 48 502 chữ cái và không có danh sách gene nào. Bạn sẽ tìm ở đâu?

Một codon dừng kết thúc một protein. Vì thế đoạn viết ra một protein 300 amino acid có 300 codon liền nhau mà không có codon dừng nào ở giữa. Trong một văn bản không mang thông điệp, các codon dừng hẳn sẽ xuất hiện hết lần này đến lần khác. Một đoạn dài không có codon dừng là thứ đáng nhìn.

Một đoạn bắt đầu bằng ATG và đi tiếp, từng codon một, đến codon dừng đầu tiên trong cùng khung là một **khung đọc mở**. Gọi ngắn là khung mở. Độ dài của nó là số codon trước codon dừng.

Làm bằng tay, hãy lấy `TAAATGGCTATGTGAATGGCT` trong khung 1. Các codon là TAA, ATG, GCT, ATG, TGA, ATG và GCT. Bạn đi dọc theo chúng với một ô trong đầu: tôi có đang ở trong một khung mở không, và nó bắt đầu ở đâu?

| Codon | Bạn làm gì | Chỗ bắt đầu của khung mở |
| --- | --- | --- |
| TAA | dừng, nhưng chưa có gì đang mở | không có |
| ATG | mở | chữ cái 4 |
| GCT | đi tiếp | chữ cái 4 |
| ATG | đi tiếp, đã có một khung đang mở | chữ cái 4 |
| TGA | dừng: ghi lại một khung 3 codon | không có |
| ATG | mở | chữ cái 16 |
| GCT | văn bản hết mà không có codon dừng, nên không ghi gì | chữ cái 16 |

Bảng cho thấy hai quyết định. ATG thứ hai không bắt đầu một khung mới, và một khung chạy tới hết văn bản thì không được tính. Các chương trình khác quyết định theo cách khác, nên hãy viết ra quy tắc của mình mỗi khi bạn đưa ra một con số. Trong hàm dưới đây, một `openFrame` là một struct có hai số nguyên, `start` và `codons`.

```go file=examples/F6/c08frames/frames.go region=search
// openFrames finds the open frames of one strand in one frame
// (shift 0, 1 or 2) with at least the given number of codons.
func openFrames(strand string, shift, least int) []openFrame {
    var found []openFrame
    start := -1 // -1 means that no frame is open
    for i := shift; i+3 <= len(strand); i += 3 {
        switch strand[i : i+3] {
        case "ATG":
            if start < 0 {
                start = i
            }
        case "TAA", "TAG", "TGA":
            codons := (i - start) / 3
            if start >= 0 && codons >= least {
                found = append(found, openFrame{start, codons})
            }
            start = -1
        }
    }
    return found
}
```

Ô `start` là cái ô trong đầu bạn. Nó giữ chỉ số của chỗ khung mở bắt đầu, hoặc -1 khi không có khung nào đang mở.

## Sáu cách đọc

Chương trình gọi hàm sáu lần, ba khung trên mạch của tệp và ba khung trên mạch kia. Nó đòi ít nhất 100 codon trước codon dừng.

```text file=examples/F6/c08frames/session.txt region=run
$ go run . lambda.fasta
this  strand, frame 1:  9 found, longest 1132 codons
this  strand, frame 2: 14 found, longest  426 codons
this  strand, frame 3: 14 found, longest  853 codons
other strand, frame 1: 13 found, longest  356 codons
other strand, frame 2:  5 found, longest  564 codons
other strand, frame 3: 12 found, longest  419 codons
in all: 67
```

Có 67 khung mở dài, và một khung bỏ xa các khung khác, với 1 132 codon. Đó là gene *J*, với 1 132 amino acid của mục trước.

66 phỏng đoán còn lại tốt đến đâu? Bản ghi công cộng liệt kê 66 gene cùng vị trí của chúng. Một chương trình thứ hai, `c08genes`, tìm các khung mở dài kết thúc đúng ở codon dừng của một gene.

Trong 67 khung, 46 khung kết thúc ở chỗ một gene kết thúc, và 21 khung thì không. Theo chiều ngược lại, 19 trong 66 gene không có khung mở dài nào. Phần lớn chúng ngắn hơn 100 codon, nên quy tắc của ta đã loại chúng. Một ít bắt đầu bằng GTG thay cho ATG, và ta đã không tìm điều đó. @fig:f6-08-open-frames cho thấy mọi khung trên bản đồ.

::: figure fig:f6-08-open-frames {fig=f6-08-open-frames width=1 alt="Sáu đường ngang, mỗi đường cho một cách đọc, trên một thang từ chữ cái 1 đến chữ cái 48 502. Các ô trên đường là 67 khung mở có từ 100 codon trở lên. 46 ô kết thúc ở codon dừng của một gene có màu đậm, và 21 ô khác màu trắng. Ô đậm dài nhất ghi chữ J. Một ô trắng dài, ghi số 564, nằm dưới nó trên mạch kia."}
Mọi khung mở của phage có từ 100 codon trở lên. Các ô đậm kết thúc ở codon dừng của một gene trong bản ghi. Ô trắng dài nhất nằm trên mạch kia của gene *J*.
:::

## Cái bóng của một gene

Khung dài nhất không phải là gene có 564 codon, dài hơn mọi gene của phage trừ ba gene. Nó nằm trên mạch kia, bên trong gene *J*. Có phải đó là một gene mà ai cũng bỏ sót?

Có một lí do đơn giản hơn. Hai mạch không tự do với nhau. Một codon dừng trên mạch kia, TAA, TAG hoặc TGA, đứng đối diện TTA, CTA hoặc TCA trên mạch này. Nếu các khung của hai mạch có cùng những vết cắt, một codon dừng chỉ có thể đến ở đó tại nơi gene dùng một trong ba codon này. Gene *J* có 1 132 codon và chỉ dùng ba codon ấy 5 lần. Trên một đoạn 705 codon nó không dùng codon nào trong số đó, nên mạch kia không có codon dừng ở đấy. Khung dài ấy là cái bóng của gene.

Vậy một khung mở dài có ít nhất ba cách giải thích. Nó viết ra một protein, nó là cái bóng của một gene thật, hoặc nó có được do ngẫu nhiên.

::: check chk:f6-08-end-of-frame
Một khung mở bắt đầu ở chữ cái 16 của một mạch và có 10 codon trước codon dừng. Codon dừng bắt đầu ở chữ cái nào, và kết thúc ở chữ cái nào?
:::

::: check chk:f6-08-least
Bạn hạ giới hạn từ 100 codon xuống 50. Bạn chờ đợi sẽ tìm thấy thêm các gene còn thiếu, thêm các khung sai, hay cả hai?
:::
