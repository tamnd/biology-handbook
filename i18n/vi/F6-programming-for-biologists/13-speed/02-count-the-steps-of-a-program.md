---
title: Đếm số bước của một chương trình
source: content/F6-programming-for-biologists/13-speed/02-count-the-steps-of-a-program.md
source_hash: "be7e2b08"
translator: agent:f6-ch13
reviewed_by: ""
---

Trong một bữa tiệc nhỏ, mỗi người khách chạm li với mọi người khách khác. Với 4 khách, bạn nghe 6 tiếng cạch. Với 8 khách có 28 tiếng, và với 16 khách có 120 tiếng. Số người trong phòng gấp bốn lúc đầu, còn tiếng ồn gấp hai mươi.

Chương trình cũng có những bữa tiệc như thế. Vài đoạn trong 1 000 đoạn đọc của ta giống nhau từng chữ cái. Điều đó có thể xảy ra khi một mẩu DNA được sao chép trước khi được đọc. Với nhà sinh học, chuyện này quan trọng, vì mười bản sao của một mẩu không phải là mười nhân chứng. Vậy đây là một câu hỏi cho chương trình: có bao nhiêu cặp đoạn đọc giống nhau?

Làm bằng tay, bạn sẽ lấy đoạn đầu tiên và để sang một bên. Rồi bạn lấy đoạn thứ hai và so với đoạn thứ nhất. Đoạn thứ ba được so với hai đoạn trước nó, và cứ thế.

```go file=examples/F6/c13pairs/main.go region=pairs
// samePairs compares each read with each read before it.
func samePairs(reads []string) (same, steps int) {
    for i := range reads {
        for j := range i { // j takes the values 0 to i-1
            steps++
            if reads[i] == reads[j] {
                same++
            }
        }
    }
    return same, steps
}
```

Đây là một vòng lặp nằm trong một vòng lặp. Với bốn đoạn đọc đầu tiên, máy làm như sau.

| `i` | các giá trị của `j` | số phép so trong vòng này | `steps` sau đó |
| --- | --- | --- | --- |
| 0 | không có | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 2 | 0, 1 | 2 | 3 |
| 3 | 0, 1, 2 | 3 | 6 |

Vòng lặp của `j` dài thêm sau mỗi đoạn đọc. Với $n$ đoạn đọc, tổng là $0 + 1 + 2 + \dots + (n-1)$, tức là $n(n-1)/2$. @fig:f6-13-pairs cho thấy vì sao: mỗi đoạn trong $n$ đoạn đọc có đường nối tới $n-1$ đoạn khác, và mỗi đường được đếm từ cả hai đầu của nó.

::: figure fig:f6-13-pairs {fig=f6-13-pairs width=1 alt="Ba vòng tròn gồm các chấm, mỗi chấm được nối với mọi chấm khác bằng một đường. (a) 4 đoạn đọc, 6 cặp. (b) 8 đoạn đọc, 28 cặp. (c) 16 đoạn đọc, 120 cặp. Vòng tròn thứ ba gần như kín đường."}
Mỗi đường là một phép so. Số đoạn đọc gấp đôi thì số đường gấp khoảng bốn.
:::

Chương trình được chạy với 125 đoạn đọc đầu tiên, rồi với 250, 500 và 1 000 đoạn.

```text file=examples/F6/c13pairs/session.txt region=run
$ go run . lambda-reads.fastq
 125 reads   7750 pairs, 22 the same
 250 reads  31125 pairs, 133 the same
 500 reads 124750 pairs, 711 the same
1000 reads 499500 pairs, 3291 the same
map: 1000 questions, 3291 the same
```

Hãy đọc cột giữa từ trên xuống. Mỗi lần số đoạn đọc gấp đôi, số cặp lại tăng khoảng bốn lần. Một triệu đoạn đọc sẽ cần nửa triệu triệu cặp. (Dòng cuối thuộc về @sec:a-better-place-to-look.)

Còn sinh học thì sao? Có 3 291 cặp giống nhau, nhưng điều đó không có nghĩa là có 3 291 đoạn đọc lạ. Một đoạn đọc có mặt 59 lần trong tệp, và riêng các bản sao ấy đã tạo ra $59 \times 58/2 = 1711$ cặp với nhau. Số cặp tăng theo cùng một kiểu như tiếng ồn của bữa tiệc. Vậy hãy nói rõ bạn đã đếm cái gì.

## Một cái tên cho phương pháp, một cái tên cho sự tăng

::: definition def:f6-13-algorithm (Thuật toán)
**Thuật toán** là một phương pháp giải một việc theo từng bước, được viết chính xác đến mức một người hay một chiếc máy có thể làm theo mà không phải đoán. Một thuật toán có thể được viết thành nhiều chương trình, trong nhiều ngôn ngữ.
:::

"Cho từ trượt dọc hệ gene" là một thuật toán. "So mỗi đoạn đọc với mọi đoạn trước nó" là một thuật toán khác. Số giây của một chương trình phụ thuộc vào máy tính, ngôn ngữ và những việc khác mà máy đang làm. Số bước thì thuộc về thuật toán và dữ liệu.

::: definition def:f6-13-order-of-growth (Bậc tăng trưởng)
**Bậc tăng trưởng** của một thuật toán nói số bước của nó tăng ra sao khi dữ liệu tăng. Nó giữ lại hình dạng của sự tăng, chẳng hạn "dữ liệu gấp mười, số bước gấp một trăm", và bỏ qua các hệ số không đổi.
:::

Phép tìm ở @sec:a-program-that-runs-all-night tăng cùng nhịp với hệ gene: số chữ cái gấp mười thì số bước gấp khoảng mười. Phép tìm các cặp giống nhau tăng theo bình phương của số đoạn đọc: số đoạn đọc gấp mười thì số bước gấp khoảng một trăm. Trong sách, bạn sẽ gặp các tên $O(n)$ và $O(n^2)$ cho hai hình dạng này.

Muốn tìm hình dạng, hãy nhìn các vòng lặp. Một vòng lặp đi dọc dữ liệu cho $n$. Một vòng lặp trong một vòng lặp, cả hai đều đi dọc dữ liệu, cho $n^2$. Hai vòng lặp nối tiếp nhau vẫn cho $n$, vì các bước được cộng lại. Hãy để ý những vòng lặp nấp trong một hàm: một lời gọi `findWord` trông như một dòng, mà nó đi dọc cả hệ gene.

::: check chk:f6-13-four-rounds
Một chương trình cho 200 con chim so tiếng hót của mỗi con với tiếng hót của mọi con khác, mỗi cặp một lần. Nó làm bao nhiêu phép so? Còn với 400 con chim?
:::

::: check chk:f6-13-which-shape
Một chương trình tìm đoạn dài nhất trong $n$ đoạn đọc. Một chương trình khác tìm hai đoạn đọc khác nhau ở ít chữ cái nhất. Với mỗi chương trình, hãy nói số bước tăng theo $n$ ra sao.
:::
