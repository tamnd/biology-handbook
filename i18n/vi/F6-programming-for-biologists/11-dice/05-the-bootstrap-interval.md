---
title: Khoảng bootstrap
source: content/F6-programming-for-biologists/11-dice/05-the-bootstrap-interval.md
source_hash: "931ef969"
translator: agent:f6-ch11
reviewed_by: ""
---

Mười con chim cánh cụt đã đứng lên cân, và khối lượng trung bình của chúng là 4 975 g. Con thuyền đã rời đảo. Con số ấy có thể cách số trung bình của cả đàn bao xa?

Nếu bạn quay lại được một nghìn lần và mỗi lần cân mười con mới, bạn sẽ thấy ngay: một nghìn số trung bình, và độ phân tán của chúng. Nhưng bạn không quay lại được. Tất cả những gì bạn có là mười con số trong một quyển sổ.

Năm 1979, Bradley Efron đặt tên cho một phương pháp dành cho trường hợp này: *bootstrap* [@efron1979bootstrap]. Trong tiếng Anh, đó là cái quai ở cổ ủng, và tên gọi đến từ câu nói về những người tự nắm quai ủng mà nhấc mình lên. Ý tưởng là thế này. Mười con chim là bức tranh tốt nhất về cả đàn mà bạn có. Vậy hãy để chúng đứng thay cho cả đàn, và rút các mẫu mới từ chính chúng.

::: definition def:f6-11-bootstrap (Bootstrap)
**Bootstrap** tìm ra từ chính mẫu xem một kết quả chắc chắn đến đâu. Nó rút nhiều mẫu mới từ mẫu ấy, có trả lại, mỗi mẫu có số giá trị bằng số giá trị của mẫu. Nó tính kết quả cho từng mẫu mới và xem các kết quả phân tán ra sao. Mỗi mẫu mới như thế được gọi là một mẫu rút lại.
:::

::: algorithm alg:f6-11-bootstrap-interval (Khoảng bootstrap 95 phần trăm của một số trung bình)
1. Lấy mẫu với $n$ giá trị của nó.
2. Rút từ đó $n$ giá trị, có trả lại, và tính số trung bình của chúng.
3. Lặp lại bước 2 nhiều lần, 10 000 lần, và giữ lại mọi số trung bình.
4. Xếp 10 000 số trung bình theo thứ tự.
5. Bỏ đi 250 số nhỏ nhất và 250 số lớn nhất. Khoảng đi từ số nhỏ nhất đến số lớn nhất trong những số còn lại, và chứa 95 phần trăm các số trung bình.
:::

`resample` lấy từ mục trước và `mean` lấy từ Chương 5. Cái mới là một vòng lặp bao quanh chúng:

```go file=examples/F6/c11bootstrap/main.go region=means
// bootstrapMeans gives the means of many resamples, in order.
func bootstrapMeans(dice *rand.Rand, xs []float64,
    rounds int) ([]float64, error) {
    var means []float64
    for range rounds {
        m, err := mean(resample(dice, xs))
        if err != nil {
            return nil, err
        }
        means = append(means, m)
    }
    slices.Sort(means)
    return means, nil
}
```

```go file=examples/F6/c11bootstrap/main.go region=interval
const seed, rounds = 11, 10000
dice := rand.New(rand.NewPCG(seed, 1))
means, err := bootstrapMeans(dice, sample, rounds)
if err != nil {
    log.Fatal(err)
}
// Leave out the 250 smallest and the 250 largest means.
low, high := means[250], means[rounds-251]
fmt.Printf("from %.1f to %.1f g, seed %d\n", low, high, seed)
```

*Slice* đã xếp có các chỉ số từ 0 đến 9 999. 250 số trung bình nhỏ nhất đứng ở chỗ 0 đến 249, nên số đầu tiên được ở lại có chỉ số 250. Số cuối cùng được ở lại có chỉ số $10000 - 251 = 9749$.

```text file=examples/F6/c11bootstrap/session.txt region=run
$ go run .
from 4660.0 to 5295.0 g, seed 11
standard deviation of the means: 161.4 g
```

Vậy mười con chim của ta nói: 4 975 g, với khoảng 95 phần trăm từ 4 660 g đến 5 295 g. @fig:f6-11-bootstrap-means vẽ cả 10 000 số trung bình.

::: figure fig:f6-11-bootstrap-means {fig=f6-11-bootstrap-means width=1 alt="Biểu đồ cột của 10 000 số trung bình. Các cột từ 4 660 đến 5 295 có màu đậm, với dấu ngoặc ghi 95 phần trăm số trung bình. Một đường liền ở 4 975 ghi mười con, và một đường đứt ở 5 076 ghi cả 123 con."}
Số trung bình của 10 000 mẫu rút lại, mô phỏng với số mầm 11. Các cột đậm nằm trong khoảng, và mỗi bên ngoài khoảng có chừng 250 số trung bình. Đường đứt là đáp số mà một nghiên cứu thật không bao giờ thấy.
:::

Lần này ta nhìn được ra sau tấm màn, vì đàn chim của ta là một cái bảng. Số trung bình của cả 123 con chim cánh cụt Gentoo là 5 076 g, và khoảng của ta chứa nó.

F4 cho gì với cùng mười con chim ấy? Độ lệch chuẩn với số chia $n - 1$ là 532 g, [[standard-error|sai số chuẩn]] là $532 / \sqrt{10} = 168$ g, và với hệ số 2,262 dành cho mười giá trị, [[confidence-interval|khoảng tin cậy]] đi từ 4 594 g đến 5 356 g. Khoảng của F4 rộng hơn một chút, và với mười con chim thì nó là khoảng tốt hơn. Mục sau nói vì sao.

Vậy dùng *bootstrap* để làm gì? Vì nó không đòi công thức. Với số trung bình, F4 có một công thức. Với trung vị, hoặc với tỉ số của hai số trung bình, công thức thì khó tìm hoặc cần những giả định, còn chương trình chỉ cần đổi một dòng (@exr:f6-11-median-interval).

## Vì sao độ phân tán ấy đúng

Dòng thứ hai của đầu ra cho độ lệch chuẩn của 10 000 số trung bình. Không cần xúc xắc cũng biết nó phải ở gần đâu. Với ba giá trị, bạn viết ra được mọi mẫu rút lại.

::: example ex:f6-11-all-resamples (Cả 27 mẫu rút lại của ba chiếc lá)
Ba chiếc lá dài 1, 2 và 6, tính bằng cm (số bịa ra). Số trung bình của chúng là 3. Bình phương khoảng cách tới số ấy là 4, 1 và 9, với trung bình $\frac{14}{3}$.

Để có một mẫu rút lại, bạn rút ba lần, và mỗi lần có ba chiếc lá để rút. Vậy có $3 \times 3 \times 3 = 27$ mẫu rút lại, từ 1, 1, 1 với số trung bình 1 đến 6, 6, 6 với số trung bình 6.

Hãy tính cả 27 số trung bình, hoặc để một chương trình tính (@exr:f6-11-all-27). Trung bình của chúng lại là 3, và phương sai của chúng là $\frac{14}{9}$. Đó chính là $\frac{14}{3}$ ở trên, chia cho 3.
:::

Điều ấy đúng với mọi mẫu.

::: proposition prop:f6-11-bootstrap-variance (Giá trị kì vọng và phương sai của trung bình bootstrap)
Cho $x_1, \dots, x_n$ là $n \ge 1$ số có trung bình $m$, và đặt
$$s^2 = \frac{1}{n} \sum_{i=1}^{n} (x_i - m)^2 .$$
Rút từ chúng $n$ giá trị, có trả lại, sao cho các lần rút độc lập với nhau và trong mỗi lần rút mỗi $x_i$ có cùng xác suất $\frac{1}{n}$. Khi đó trung bình của các giá trị rút được có giá trị kì vọng $m$ và phương sai $\frac{s^2}{n}$.
:::

::: proof
Trước hết hãy xét một lần rút. Nó cho mỗi $x_i$ với xác suất $\frac{1}{n}$. Vậy giá trị kì vọng của nó là $\frac{1}{n}(x_1 + \dots + x_n) = m$. Phương sai của nó là trung bình của các bình phương khoảng cách tới $m$, và đó là $s^2$.

Bây giờ lấy tổng của $n$ lần rút. Các giá trị kì vọng cộng lại, nên tổng có giá trị kì vọng $n m$. Các lần rút độc lập, nên phương sai của chúng cũng cộng lại, và tổng có phương sai $n s^2$.

Trung bình là tổng chia cho $n$. Phép chia ấy chia giá trị kì vọng cho $n$, và ta được $m$. Nó chia phương sai cho $n^2$, và ta được $\frac{n s^2}{n^2} = \frac{s^2}{n}$.
:::

Với mười con chim của ta, $s^2 = 255125$. Chia cho 10 ta được 25 512,5, và căn bậc hai của nó là 159,7 g. Chương trình tìm được 161,4 g bằng xúc xắc của nó. Vậy chương trình đã qua một bài kiểm thử có đáp số biết trước.

::: simulation sim:f6-11-bootstrap (Mười con chim cánh cụt, mười nghìn mẫu rút lại) {sim=bootstrap}
Chương trình `bootstrap` nhận khối lượng của mười con chim cánh cụt gentoo [@gorman2014; @horst2020]. Số trung bình của chúng là 4 975 g. Nó rút mười giá trị từ mười giá trị ấy, có trả lại, rồi tính số trung bình. Nó làm như thế 10 000 lần. Phương sai của các số trung bình là \qty{25407}{g^2}. @prop:f6-11-bootstrap-variance cho giá trị chính xác mà không cần xúc xắc: phương sai của mẫu với số chia $n$, đem chia cho $n$. Đó là một phần mười của \qty{255125}{g^2}, tức là \qty{25512.5}{g^2}. Độ lệch chuẩn của các số trung bình là 159,4 g, còn giá trị chính xác là 159,7 g. Cứ 100 số trung bình thì 95 số nằm từ 4 665 đến 5 290 g. Chương trình ghi các số trung bình vào `sims/F6/bootstrap/out/`.

*Điều nó bỏ qua.* Chương trình coi mười con chim là bức tranh trung thực của cả đàn. Nếu chỉ những con dạn người bước lên cân, mọi mẫu rút lại đều mang cùng một sai lệch. Mười giá trị cũng là ít, và khoảng tìm được hơi hẹp hơn mức cần có.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F6/bootstrap -rounds 100000`. Số mẫu rút lại nhiều gấp mười cho độ lệch chuẩn 159,9 g. Nó không nhỏ đi mười lần, vì không có con chim nào mới đến. Sau đó hãy chạy với `-what largest`, để giữ lại khối lượng lớn nhất của mỗi mẫu rút lại thay cho số trung bình. Trước hết hãy nói có mẫu rút lại nào cho được hơn 5 800 g không, tức là hơn con nặng nhất trong mười con.
:::

Mệnh đề cũng cho thấy một khuyết điểm nhỏ của phương pháp. Công thức của F4 chia cho $n - 1$ ở chỗ $s^2$ chia cho $n$. Vì thế với mười con chim, độ phân tán của *bootstrap* nhỏ hơn khoảng 5 phần trăm so với mức đúng. Với một trăm con thì là nửa phần trăm.

## Xúc xắc khác, số vòng khác

Bao nhiêu phần của khoảng này là do số mầm? Hãy đổi 11 thành 12:

```text file=examples/F6/c11bootstrap/session.txt region=other
$ go run .
from 4670.0 to 5285.0 g, seed 12
standard deviation of the means: 159.3 g
```

Hai đầu xê dịch 10 g, trong khi khoảng rộng 635 g. Nếu chỉ chạy 100 vòng, lại với số mầm 11, thì hai đầu kém vững hơn: chúng xê dịch 45 g và 20 g, tới 4 705 g và 5 275 g.

Nhiều vòng hơn làm xúc xắc yên lại. Chúng không làm bầy chim yên lại. Sau một triệu vòng, đó vẫn là mười con chim. Muốn khoảng hẹp hơn, hãy cân nhiều con hơn.

Đừng lẫn cách này với [[permutation-test|phép thử hoán vị]] của F4. Phép thử ấy xáo nhãn của hai nhóm và hỏi ngẫu nhiên làm được gì nếu nghiệm thức không có tác dụng. *Bootstrap* hỏi một kết quả sẽ xê dịch bao xa nếu là những con vật khác.

::: check chk:f6-11-what-spreads
Mười khối lượng trải từ 4 200 g đến 5 800 g, còn khoảng chỉ đi từ 4 660 g đến 5 295 g. Một người bạn nói khoảng ấy phải sai, vì tám trong mười con nằm ngoài nó. Bạn trả lời thế nào?
:::
