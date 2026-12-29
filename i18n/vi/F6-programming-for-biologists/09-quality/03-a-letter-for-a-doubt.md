---
title: Một kí hiệu cho một mức ngờ
source: content/F6-programming-for-biologists/09-quality/03-a-letter-for-a-doubt.md
source_hash: "391fa1a5"
translator: agent:f6-ch09
reviewed_by: ""
---

Ở vị trí 120, đoạn đọc trong câu chuyện mở đầu nói T, còn virus có A. Dưới chữ T này là kí hiệu `1`, và cũng kí hiệu ấy nằm dưới chữ T đáng ngờ ở vị trí 136. Máy đã nói gì bằng kí hiệu đó?

Nó đã nói một con số. Mức ngờ là một xác suất, chẳng hạn một phần bốn mươi, và một con số như 0,0251189 dưới từng chữ trong 154 000 chữ cái sẽ chôn vùi DNA. Tệp có chỗ cho một kí hiệu. Vì thế xác suất được gói vào một số nguyên, và số nguyên được gói vào một kí hiệu.

## Từ xác suất tới điểm

Gọi xác suất một chữ cái bị sai là $p$. Điều ta muốn thấy ngay là số các số 0: một phần mười, một phần trăm, một phần nghìn. Logarit cơ số mười đếm chúng. Nó cho 1 với 10, cho 2 với 100 và cho 3 với 1 000. Với các xác suất nhỏ hơn 1, nó âm: $\log_{10} 0.001 = -3$.

**Điểm Phred** của một chữ cái là $-10$ lần logarit cơ số mười của xác suất chữ cái ấy bị sai. Tên này lấy từ một chương trình của những năm 1990, chương trình đã cho mỗi chữ cái một điểm như vậy [@ewing1998].

::: definition def:f6-09-phred-score (Điểm Phred) {lean="none: a scale agreed on by people for a measured chance; the arithmetic is one logarithm"}
Một chữ cái bị sai với xác suất $p$ có điểm Phred
$$ Q = -10 \log_{10} p, \qquad \text{và ngược lại} \qquad p = 10^{-Q/10}. $$
:::

Bạn có thể giữ cả bảng trong đầu bằng một câu: thêm mười điểm, thêm một số 0. Điểm 20 nghĩa là 1 chữ cái sai trong 100, và điểm 30 nghĩa là 1 trong 1 000. Điểm cao là mức ngờ nhỏ.

## Từ điểm tới kí hiệu

Mỗi kí hiệu trên bàn phím của bạn có một con số trong máy, gọi là mã của nó (Chương 2, Tên và số). Mã của `!` là 33, và đó là kí hiệu đầu tiên mà bạn nhìn thấy được trên giấy. Vì vậy điểm 0 nhận kí hiệu `!`, điểm 1 nhận kí hiệu kế tiếp, và cứ thế: cộng 33 vào điểm, rồi viết kí hiệu có mã này [@cock2010].

@fig:f6-09-score-ruler đặt cả ba cạnh nhau, kí hiệu, điểm và xác suất.

::: figure fig:f6-09-score-ruler {fig=f6-09-score-ruler width=1 alt="Một chiếc thước với các điểm 0, 10, 20, 30 và 40. Phía trên là các kí hiệu dấu chấm than, dấu cộng, số 5, dấu hỏi và chữ I, phía dưới là các xác suất 1, 1/10, 1/100, 1/1 000 và 1/10 000. Dưới mỗi điểm có một ô chấm với một chấm đỏ, giữa 1, 10, 100, 1 000 và 10 000 chấm."}
Thêm mười điểm, thêm một số 0. Mỗi ô có một chấm đỏ, tức là chữ cái sai, giữa tất cả các chữ cái có điểm ấy. Từ ô này sang ô kế tiếp, số chữ cái ứng với mỗi chữ sai tăng gấp mười.
:::

Bây giờ hãy giải mã bằng tay kí hiệu dưới hai chữ cái đáng ngờ.

::: example ex:f6-09-sign-one (Kí hiệu dưới chữ cái 120)
Kí hiệu `1` có mã 49. Vậy điểm là $49 - 33 = 16$, và xác suất chữ cái sai là
$$ 10^{-16/10} = 10^{-1.6} \approx 0.025, $$
tức là khoảng 1/40. Đoạn đọc có 27 chữ cái mang kí hiệu này. Mức ngờ của chúng cộng lại là $27 \times 0.025 \approx 0.68$, và hoá ra hai chữ trong số đó bị sai. Như vậy là nhiều hơn mức chờ đợi, và ngẫu nhiên thỉnh thoảng làm thế.
:::

## Chương trình

Chương trình làm đúng như vậy cho bốn kí hiệu. Công cụ mới là `math.Pow`: `math.Pow(10, 3)` cho 10 luỹ thừa 3, tức là 1 000. Trong `Printf`, `%c` hiện một mã thành kí hiệu của nó.

```go file=examples/F6/c09sign/main.go region=chance
// chance gives the chance that a letter with this score is wrong.
func chance(score int) float64 {
    return math.Pow(10, -float64(score)/10)
}

func main() {
    for _, sign := range "+5?I" {
        score := int(sign) - 33
        fmt.Printf("%c  %d - 33 = %d   chance %.4f\n",
            sign, sign, score, chance(score))
    }
}
```

```text file=examples/F6/c09sign/session.txt region=run
$ go run .
+  43 - 33 = 10   chance 0.1000
5  53 - 33 = 20   chance 0.0100
?  63 - 33 = 30   chance 0.0010
I  73 - 33 = 40   chance 0.0001
```

| Dòng | Máy làm gì | Các ô chứa gì với kí hiệu `5` |
| --- | --- | --- |
| `range "+5?I"` | lấy lần lượt từng kí hiệu | `sign` chứa mã 53 |
| `score := int(sign) - 33` | bớt 33 khỏi mã | `score` chứa 20 |

Một văn bản là một hàng số, và bạn có thể tính với chúng. `5` là một kí hiệu có mã 53, và ở đây nó nghĩa là điểm 20. Nó không nghĩa là năm.

**Đổi một dòng.** Đặt `"!"` vào chỗ `"+5?I"`. Chương trình in ra xác suất nào, và nó nói gì về một chữ cái như thế?

## Máy lấy mức ngờ từ đâu

Điểm chỉ có giá trị khi nó trung thực. Để biết, hãy cho máy đọc DNA mà ta đã biết các chữ cái, gom mọi chữ cái có điểm 20, rồi đếm xem bao nhiêu chữ sai. Phải vào khoảng một phần trăm. Các tác giả của phred đã làm một phép thử như vậy, và điểm của họ tách chữ tốt khỏi chữ kém khá đúng [@ewing1998].

Dù vậy, điểm là một dự báo. Trong một phép thử với loại máy đã đọc virus của chúng ta, điểm là một chỉ dẫn hữu ích về lỗi, nhưng chưa hoàn hảo [@schirmer2015].

::: check chk:f6-09-decode
Một đoạn đọc có các kí hiệu `?I5`. Hãy cho ba điểm và ba xác suất, không dùng máy tính.
:::
