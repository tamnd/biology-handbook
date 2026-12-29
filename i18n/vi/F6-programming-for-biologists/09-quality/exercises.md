---
title: Bài tập
source: content/F6-programming-for-biologists/09-quality/exercises.md
source_hash: "337b3823"
translator: agent:f6-ch09
reviewed_by: ""
---

Hãy cầm bút chì trước khi chạm vào bàn phím. Các chương trình mà bạn sửa nằm trong các thư mục `c09...` của phần ví dụ, và các đoạn đọc là của phage lambda [@foley2023].

::: exercise exr:f6-09-four-signs {level=1 kind=computation}
Một đoạn đọc bốn chữ cái có các kí hiệu `I5+?`.

1. Viết điểm và xác suất chữ cái sai cho mỗi kí hiệu.
2. Bạn chờ đợi bao nhiêu chữ cái sai trong đoạn đọc?
3. Chữ cái nào mang lại phần lớn của tổng?
:::

::: exercise exr:f6-09-three-poor-letters {level=1 kind=computation}
Hãy nói chương trình này in ra gì, trước khi chạy nó. Các mã là `/` 47, `-` 45, `3` 51, `>` 62, `A` 65, `B` 66, `F` 70.

```go file=examples/F6/c09poor/main.go region=poor
poor := 0
for i, sign := range "3>AB-FF/" {
    score := int(sign) - 33
    if score < 20 {
        poor++
        fmt.Println("letter", i+1, "has the score", score)
    }
}
fmt.Println(poor, "poor letters")
```
:::

::: exercise exr:f6-09-broken-read {level=1 kind=data}
Một lần tải về đã dừng quá sớm. Chương trình `c09count` trả lời:

```text file=examples/F6/c09count/session.txt region=broken
$ go run . part.fastq
broken read: "@SRR22857920.2 2/2"
exit status 1
```

1. Đoạn đọc nào bị hỏng, và nó có phải đoạn đầu tiên của tệp không?
2. Tệp `part.fastq` có 6 dòng. Những dòng nào của đoạn đọc hỏng còn đó, và những dòng nào thiếu?
3. Một chương trình chia số dòng cho bốn có báo cho bạn biết không?
:::

::: exercise exr:f6-09-twice-as-good {level=1 kind=estimation}
Một người bạn nói: "Các đoạn đọc mới của tôi có điểm 40 còn của bạn có 20, vậy của tôi tốt gấp đôi."

1. Người bạn ấy chờ đợi bao nhiêu chữ cái sai trong 1 000 chữ cái, và bạn chờ đợi bao nhiêu?
2. Hãy sửa lại câu nói.
:::

::: exercise exr:f6-09-forgot-to-subtract {level=1 kind=context}
Hàm này phải cộng các xác suất của một đoạn đọc. Chương trình dùng nó in ra `1000 of 1000 reads are good`, tức là cả 1 000 đoạn đọc đều tốt.

```go file=examples/F6/c09forgot/main.go region=forgot
func wrongLetters(scores string) float64 {
    sum := 0.0
    for _, code := range scores {
        sum += math.Pow(10, -float64(code)/10)
    }
    return sum
}
```

1. Tìm lỗi.
2. Hàm dùng điểm nào và xác suất nào cho kí hiệu `+`?
3. Đưa ra một phép kiểm thử, với tổng tính bằng tay, có thể đã bắt được lỗi này.
:::

::: exercise exr:f6-09-longest-read {level=2 kind=derivation}
Mọi chữ cái của một đoạn đọc có cùng điểm $Q$, và đoạn đọc có $L$ chữ cái. Quy tắc của ta giữ nó khi số chữ cái sai kì vọng nhỏ hơn một.

1. Hãy chỉ ra rằng quy tắc giữ đoạn đọc khi $Q > 10 \log_{10} L$.
2. Một đoạn đọc 154 chữ cái cần điểm nào, và một đoạn đọc 1 540 chữ cái cần điểm nào?
3. Hãy nói kết quả mà không dùng công thức.
:::

::: exercise exr:f6-09-letters-that-stay {level=2 kind=computation compute=true}
Quy tắc giữ 768 đoạn đọc nguyên, và 954 đoạn đọc khi adapter được cắt trước. Hãy sửa chương trình `c09keep` để nó đếm chữ cái chứ không đếm đoạn đọc, với giới hạn 1.

1. Dự đoán cách nào trong hai cách giữ được nhiều chữ cái hơn. Rồi chạy.
2. Giải thích kết quả cho một người muốn có càng nhiều chữ cái càng tốt.
:::

::: exercise exr:f6-09-somebody-elses-function {level=2 kind=context}
Một đồng nghiệp để lại hàm này, không có chú thích và mang tên `f`.

```go file=examples/F6/c09tail/main.go region=tail
func f(letters, scores string) string {
    n := len(scores)
    for n > 0 && scores[n-1] < '5' {
        n--
    }
    return letters[:n]
}
```

1. Nó làm gì? Hãy đi theo nó bằng tay với `f("GATTACA", "II+III/")`.
2. Nó cho gì với `f("GATTACA", "IIII+-/")`?
3. Điểm nào đứng sau kí hiệu `'5'`?
4. Hãy đặt cho hàm một cái tên và viết một dòng chú thích.
:::

::: exercise exr:f6-09-few-carry-most {level=2 kind=data compute=true}
1 000 đoạn đọc báo trước 530,8 chữ cái sai. Hãy viết một chương trình đếm các chữ cái có điểm dưới 20 và cộng các xác suất của chúng.

1. Chúng chiếm phần nào trong 154 000 chữ cái?
2. Chúng mang phần nào của số chữ cái sai?
3. Điều này nói gì về kế hoạch "cắt các chữ cái kém đi"?
:::

::: exercise exr:f6-09-a-human-genome {level=2 kind=estimation}
Một hệ gene người có khoảng 3,1 tỉ chữ cái [@nurk2022]. Một phòng thí nghiệm đọc mỗi chữ cái trung bình 30 lần, ở điểm 30.

1. Có bao nhiêu chữ cái sai trong tệp?
2. Trung bình có bao nhiêu chữ cái sai nằm trên một chỗ?
3. Vì sao phòng thí nghiệm vẫn tìm được chữ cái đúng ở hầu hết mọi chỗ?
:::

::: exercise exr:f6-09-twelve-letters-by-chance {level=2 kind=estimation}
Adapter trong các đoạn đọc của ta được tìm bằng mười hai chữ cái đầu của nó, `CTGTCTCTTATA`.

1. Giả sử bốn chữ cái phổ biến như nhau và độc lập. Xác suất để mười hai chữ cái cho trước đứng ở một chỗ cho trước là bao nhiêu?
2. Bạn chờ đợi mười hai chữ cái ấy xuất hiện ngẫu nhiên bao nhiêu lần trong 1 000 đoạn đọc, mỗi đoạn có 143 chỗ bắt đầu?
3. Một đồng nghiệp chỉ tìm ba chữ cái đầu, `CTG`. Bạn chờ đợi bao nhiêu lần khớp nhầm trong một đoạn đọc, và điều này làm gì với virus?
:::

::: exercise exr:f6-09-judge-the-average {level=2 kind=data}
Một báo cáo viết: "Mọi đoạn đọc có điểm trung bình từ 30 trở lên. Vậy xác suất chữ cái sai dưới 1/1 000, và một đoạn đọc 154 chữ cái có ít hơn 0,154 chữ cái sai."

1. Đoạn đọc 171 có trung bình 30,2 và 1,77 chữ cái sai kì vọng. Bước nào của báo cáo bị hỏng?
2. Trong các đoạn đọc của ta, 891 đoạn có trung bình từ 30 trở lên, và 123 đoạn trong đó có số lỗi kì vọng từ 1 trở lên. Đó là phần nào?
3. Hãy viết một câu tốt hơn cho báo cáo.
:::

::: exercise exr:f6-09-back-to-a-score {level=2 kind=computation compute=true}
154 000 chữ cái mang lại 530,8 chữ sai. Hãy viết hàm `scoreOf` đổi một xác suất ngược lại thành điểm Phred, bằng `math.Log10`.

1. Tính bằng tay xem đáp án nằm giữa hai điểm tròn nào.
2. Điểm nào ứng với xác suất trung bình của một chữ cái?
3. Trung bình của tất cả các điểm là 35,2. Vì sao hai số này không bằng nhau?
:::

::: exercise exr:f6-09-cut-the-poor-end {level=3 kind=computation compute=true}
Sau khi cắt adapter, bạn cũng có thể lấy bớt chữ cái ở cuối chừng nào điểm của chúng còn dưới một giới hạn.

1. Viết hàm `trimEnd` và kiểm thử nó với hai đoạn đọc mà bạn biết đáp án.
2. Cắt adapter, rồi tỉa với các giới hạn 0, 15, 20, 25 và 30, rồi áp dụng quy tắc của ta. Đếm số đoạn đọc và số chữ cái còn lại.
3. Việc này thay đổi nhiều hơn hay ít hơn việc cắt adapter? Hãy nói vì sao.
:::

::: exercise exr:f6-09-promise-and-truth {level=3 kind=data compute=true}
Các điểm có giữ lời hứa không?

1. Cắt adapter. Tìm chỗ của mỗi đoạn đọc trong hệ gene bằng 25 chữ cái ở giữa nó, trên một trong hai mạch, và đếm các chữ cái mà cả đoạn đọc đã cắt khác với hệ gene. Để riêng các đoạn đọc có hơn 15 chỗ khác.
2. Cộng các xác suất của chính các đoạn đọc ấy. So sánh tổng với số đếm.
3. Đưa ra ít nhất ba lí do vì sao số đếm có thể lớn hơn tổng ngay cả khi mọi điểm đều trung thực. Hãy nhìn các chỗ 37 742 và 37 589, và các chữ cái cuối của vài đoạn đọc.
:::
