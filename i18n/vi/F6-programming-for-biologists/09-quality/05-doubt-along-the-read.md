---
title: Mức ngờ dọc theo đoạn đọc
source: content/F6-programming-for-biologists/09-quality/05-doubt-along-the-read.md
source_hash: "f0b91bba"
translator: agent:f6-ch09
reviewed_by: ""
---

Một người đạp xe buông cả hai tay lúc đầu đi thẳng, về sau thì loạng choạng. Máy có loạng choạng không? Nếu lỗi của nó dồn về một đầu, bạn có thể cắt đầu ấy đi và cứu phần còn lại. Vậy ta hỏi: mức ngờ trung bình ở chữ cái 1 là bao nhiêu, ở chữ cái 2 là bao nhiêu, và cứ thế cho tới chữ cái 154?

## Bằng tay

Hãy lấy ba đoạn đọc ba chữ cái, một ví dụ với các điểm tự đặt. Viết chúng dưới nhau và tính theo từng cột.

| | chữ cái 1 | chữ cái 2 | chữ cái 3 |
| --- | --- | --- | --- |
| đoạn đọc 1 | 30 | 30 | 20 |
| đoạn đọc 2 | 30 | 30 | 10 |
| đoạn đọc 3 | 20 | 30 | 20 |
| tổng các xác suất | 0,012 | 0,003 | 0,12 |
| chia cho 3 đoạn đọc | 0,004 | 0,001 | 0,04 |

Bạn cần một ô cho mỗi cột. Sau đoạn đọc 1, các ô chứa 0,001, 0,001 và 0,01, và mỗi đoạn đọc mới cộng thêm ba xác suất của nó.

## Chương trình

Hàng ô là một *slice*. Vòng lặp trong đi dọc theo một đoạn đọc, và vòng lặp ngoài lấy đoạn đọc kế tiếp.

```go file=examples/F6/c09along/main.go region=along
scoreSum := make([]float64, readLength)
chanceSum := make([]float64, readLength)
for _, r := range reads {
    for i, sign := range r.scores {
        score := float64(sign) - 33
        scoreSum[i] += score
        chanceSum[i] += math.Pow(10, -score/10)
    }
}
n := float64(len(reads))
for _, letter := range []int{1, 10, 50, 100, 125, 150, 154} {
    i := letter - 1 // the boxes are counted from 0
    fmt.Printf("letter %3d  score %.1f  chance %.4f\n",
        letter, scoreSum[i]/n, chanceSum[i]/n)
}
```

`make([]float64, readLength)` cho 154 ô chứa số 0. Trong câu văn, ta đếm các chữ cái từ 1, còn Go đếm từ 0, nên chữ cái 154 nằm ở ô có chỉ số 153. Dòng `i := letter - 1` làm bước này ở đúng một chỗ.

```text file=examples/F6/c09along/session.txt region=run
$ go run . lambda-reads.fastq
letter   1  score 31.5  chance 0.0017
letter  10  score 35.4  chance 0.0006
letter  50  score 37.9  chance 0.0006
letter 100  score 35.1  chance 0.0031
letter 125  score 32.7  chance 0.0074
letter 150  score 29.2  chance 0.0125
letter 154  score 26.6  chance 0.0163
```

Chữ cái đầu tiên hơi đáng ngờ. Ở chữ cái 50, máy sai sáu lần trong 10 000, và ở chữ cái 150 thì thường gấp khoảng hai mươi lần. Vậy câu trả lời cho dự đoán thứ hai của bạn là: ở cuối.

**Đổi một dòng.** Cho vòng lặp cuối chạy qua `[]int{1, 2, 3, 4, 5}`. Có phải chỉ chữ cái đầu tiên là kém không?

## Vì sao phần cuối kém

Một lí do bạn đã thấy trong @fig:f6-09-pictures-in-rounds. Mỗi vòng để lại thêm vài bản sao lệch nhịp. Sau 150 vòng, ánh sáng của một đốm giống một dàn hợp xướng có nhiều giọng hát sai lời [@schirmer2015; @pfeiffer2018].

Lí do kia đến từ bàn thí nghiệm. Trước khi đọc, phòng thí nghiệm dán một đoạn DNA ngắn đã biết vào cả hai đầu của mỗi đoạn, gọi là adapter. Nó giữ đoạn DNA trên tấm kính và cho máy một chỗ để bắt đầu. Bây giờ giả sử một đoạn của virus chỉ dài 40 chữ cái, mà máy đọc 154. Nó đọc 40 chữ cái, chạy tiếp sang adapter, rồi chạy quá cả đầu của adapter [@criscuolo2014]. Từ đó trở đi, nó viết chữ cái cho một phân tử không có ở đó.

Hãy nhìn đoạn đọc 171, đoạn có điểm trung bình trông rất ổn:

`GGTGAGCCGGTCACCTGGCAGGGGCGACAGTCTGTCTCTTATACACATCTGACGCTGCCGACGATCG` và về sau `ATCATTAAAAAAAAAAAAAAAAAAAAAGAAAGAAAGGACAAGGA`

31 chữ cái đầu là của virus. Tiếp theo là `CTGTCTCTTATA`, mười hai chữ cái đầu của adapter trong thí nghiệm này. Sau adapter là nhiều chữ A, rồi tới nhiễu.

Một chương trình có thể tìm mười hai chữ cái ấy bằng `strings.Contains`, hàm trả lời `true` khi một văn bản nằm bên trong một văn bản khác. Chương trình `c09split` chia các đoạn đọc thành hai nhóm và cho điểm trung bình của chữ cái cuối trong mỗi nhóm.

```text file=examples/F6/c09split/session.txt region=run
$ go run . lambda-reads.fastq
adapter false  405 reads  last score 32.0
adapter true   595 reads  last score 22.9
```

Ở 595 trong 1 000 đoạn đọc, máy đã chạy sang adapter, và chính các đoạn đọc này có phần cuối kém. @fig:f6-09-along-the-read có cả câu chuyện, từng chữ cái một.

::: figure fig:f6-09-along-the-read {fig=f6-09-along-the-read width=1 alt="Một đồ thị của số chữ cái sai kì vọng trong 1 000, từ 0 đến 25, theo chữ cái của đoạn đọc, từ 1 đến 154. Ba đường nằm gần 1 cho tới khoảng chữ cái 40. Đường đỏ, 595 đoạn đọc có adapter, leo tới khoảng 22. Đường đen, tất cả các đoạn đọc, leo tới khoảng 16. Đường xanh, 405 đoạn đọc không có adapter, nằm dưới 5 và nhảy lên 8 ở chữ cái cuối."}
Nên ngờ từng chữ cái đến mức nào, theo điểm của 1 000 đoạn đọc [@foley2023]. Phần lớn độ tăng thuộc về các đoạn đọc đã chạy sang adapter. Các đoạn đọc nằm trọn trong virus cũng tăng, nhưng ít hơn nhiều. Bước nhảy ở chữ cái cuối có trong dữ liệu, và chúng tôi không biết nguyên nhân của nó.
:::

Một đường cong đã chứa hai nguyên nhân, và ta chỉ thấy điều này sau khi chia các đoạn đọc. Một nguyên nhân thứ hai ẩn trong một phép so sánh được gọi là [[confounder>|yếu tố gây nhiễu]], và Tập F20 đi săn chúng.

::: check chk:f6-09-index
Điều gì xảy ra trong chương trình khi một đoạn đọc của tệp có 200 chữ cái?
:::
