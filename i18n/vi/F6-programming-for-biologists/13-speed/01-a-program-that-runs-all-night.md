---
title: Một chương trình chạy suốt đêm
source: content/F6-programming-for-biologists/13-speed/01-a-program-that-runs-all-night.md
source_hash: "9b12d758"
translator: agent:f6-ch13
reviewed_by: ""
---

Bạn nhặt được một mẩu báo rách, dài ba từ, và muốn biết nó từ trang nào mà ra. Bạn đặt nó lên dòng đầu tiên rồi nhích nó đi, từng từ một. Cách ấy chậm, nhưng không ai nói được là nó sai.

Một đoạn đọc DNA cũng là một mẩu giấy như thế. Hãy lấy một mẩu ngắn của nó và gọi mẩu ấy là từ. Rồi cho từ ấy trượt dọc hệ gene cho tới khi mọi chữ cái đều khớp. Một hệ gene tưởng tượng có 10 chữ cái và một từ có 3 chữ là đủ để thấy hết công việc. Hệ gene là `GATTACAGAT`, còn từ là `ACA`, như ở @fig:f6-13-slide-strip.

::: figure fig:f6-13-slide-strip {fig=f6-13-slide-strip width=1 alt="Các chữ cái G A T T A C A G A T trên một hàng, phía trên là các số từ 0 đến 9. Từ A C A nằm bên dưới trong năm hàng, mỗi hàng lùi sang phải thêm một chữ cái. Vị trí 0: đã so một chữ, không khớp. Vị trí 1: hai chữ. Vị trí 2: một. Vị trí 3: một. Vị trí 4: đã so ba chữ, khớp hết. Tổng là 8."}
Từ trượt sang phải. Những chữ cái có khung là những chữ đã được so. Ở phần lớn các vị trí, chữ đầu tiên đã nói không, nên máy so lần lượt 1, 2, 1, 1 và 3 cặp chữ cái.
:::

Hãy làm việc này bằng bút chì. Ở vị trí 0, máy so G với A. Hai chữ khác nhau, nên nó đi tiếp. Ở vị trí 1, chữ A khớp còn chữ T thì không. Vị trí 2 và 3 hỏng ngay ở chữ đầu. Ở vị trí 4, cả ba chữ đều khớp. Vậy là 8 phép so cho một từ.

Đây là hàm làm việc ấy. Nó đếm các phép so của mình trong ô `steps`, vì ta muốn biết nó làm bao nhiêu việc.

```go file=examples/F6/c13slide/main.go region=find
// findWord slides a word along a genome. It gives the first place
// where all letters fit, counted from 0, or -1 when no place fits.
func findWord(genome, word string) (place, steps int) {
    for place = 0; place+len(word) <= len(genome); place++ {
        i := 0
        for i < len(word) {
            steps++ // one more pair of letters compared
            if genome[place+i] != word[i] {
                break
            }
            i++
        }
        if i == len(word) {
            return place, steps
        }
    }
    return -1, steps
}
```

Vòng lặp ngoài dời từ đi. Vòng lặp trong đi dọc theo từ và dừng ở chữ cái đầu tiên bị khác. Nếu `i` tới được cuối từ thì mọi chữ cái đều khớp, và hàm trả về vị trí. Nếu không vị trí nào khớp, nó trả về -1.

Giờ đến dữ liệu thật: hệ gene của phage lambda, và 1 000 đoạn đọc từ một lần chạy máy trong một kho lưu trữ công cộng. Đó là các tệp của Chương 8, Trình tự, và Chương 9, Chất lượng. Từ mỗi đoạn đọc, ta lấy các chữ cái 21 đến 45, tức một từ 25 chữ. Một đoạn đọc có thể đến từ mạch kia. Vì thế, nếu từ ấy không có trong hệ gene, chương trình thử cả trình tự bổ sung đảo ngược của nó. Nó bấm đồng hồ trước đoạn đọc đầu tiên và nhìn đồng hồ sau đoạn cuối cùng.

```text file=examples/F6/c13slide/session.txt region=run-timed
$ go run . lambda.fasta lambda-reads.fastq
835 of 1000 words found
71619044 pairs of letters compared
time: 559ms
```

Trước hết hãy hỏi kết quả này có thể đúng không. Trong 835 trên 1 000 đoạn đọc, từ ấy có mặt, khớp từng chữ cái. Những đoạn còn lại không phải lỗi của chương trình: một chữ cái sai trong 25 chữ là đủ để có "không tìm thấy", và Chương 9 đã kể những chữ cái sai như thế từ đâu ra. Tệp đi kèm dữ liệu cũng ghi đúng số đếm 835, do một chương trình khác tìm ra.

Rồi hãy nhìn dòng thứ hai: khoảng 72 triệu phép so, cho một hệ gene tí hon và ít đoạn đọc. Và dòng thứ ba: 559 ms, tức khoảng nửa giây.

Mọi thời gian trong chương này đến từ một máy tính, trong một ngày của tháng 12 năm 2026: một máy chủ dùng chung có tám lõi, đang bận việc của những người khác, với Go 1.27.5. Các chương trình của chúng tôi được dùng hai lõi. Máy tính của bạn sẽ cho những thời gian khác, và máy của chúng tôi ngày mai cũng thế. Số bước thì vẫn như vậy.

## Cả đêm ấy gồm những gì

Bây giờ hãy lấy vi khuẩn *Escherichia coli*, với hệ gene \num{ecoli-genome} chữ cái [@blattner1997]. Nó dài khoảng 96 lần hệ gene của lambda. Với một triệu đoạn đọc, số từ cũng nhiều hơn 1 000 lần. Nếu mỗi bước vẫn mất chừng ấy thời gian, thì tổng thời gian là

$$ 0.559 \times 96 \times 1000 \approx 53{,}700, $$

tính bằng giây. Đó là khoảng 15 giờ. Chương trình không bị kẹt. Nó có việc để làm cả một đêm, và bạn có thể biết điều này trước khi bấm nút.

::: check chk:f6-13-by-hand
Hãy cho từ `GAT` trượt dọc `GATTACAGAT` bằng tay. Hàm làm bao nhiêu phép so trước khi trả về, và nó cho vị trí nào?
:::

Một máy tính nhanh hơn có thể bớt cho bạn một phần của đêm ấy. Nhưng trước hết ta hãy nhìn vào các bước.
