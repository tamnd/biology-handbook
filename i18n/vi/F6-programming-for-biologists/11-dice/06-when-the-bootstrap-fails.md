---
title: Khi bootstrap sai
source: content/F6-programming-for-biologists/11-dice/06-when-the-bootstrap-fails.md
source_hash: "ade96979"
translator: agent:f6-ch11
reviewed_by: ""
---

Ba con chim cánh cụt đứng gần một căn lều. Một vị khách cân chúng rồi cho *bootstrap* chạy mười nghìn vòng. Chương trình in ra một khoảng, và nó trông tử tế như mọi khoảng khác. Ba con chim ấy vào quyển sổ bằng cách nào, máy không nói cho bạn được.

*Bootstrap* để mẫu đứng thay cho cả đàn. Vì thế nó sai ở nơi mẫu là một bức tranh tồi về cả đàn. Có bốn trường hợp đáng biết.

## Ít giá trị

Chỉ lấy ba con chim. Khoảng 95 phần trăm sẽ chứa số trung bình thật thường xuyên đến đâu? Ta tìm ra được, vì đàn chim của ta là một cái bảng. Rút một mẫu từ đó, làm ra khoảng, và xem 5 076 g có nằm trong không. Rồi làm lại, 2 000 lần:

```go file=examples/F6/c11cover/main.go region=hits
// hits draws many samples of n birds from the island, and counts
// the intervals that hold the true mean.
func hits(dice *rand.Rand, island []float64, truth float64,
    n, samples int) (int, error) {
    const rounds = 1000
    count := 0
    for range samples {
        sample := make([]float64, n)
        for i := range sample {
            sample[i] = island[dice.IntN(len(island))]
        }
        means, err := bootstrapMeans(dice, sample, rounds)
        if err != nil {
            return 0, err
        }
        if means[25] <= truth && truth <= means[rounds-26] {
            count++
        }
    }
    return count, nil
}
```

Ở đây xúc xắc được dùng cho hai việc. Vòng lặp trong rút chim từ cả đàn, như một nhà động vật học (có trả lại, như thể đàn chim lớn hơn nhiều). `bootstrapMeans` lại rút từ mẫu, như máy tính của nhà động vật học.

```text file=examples/F6/c11cover/session.txt region=run
$ go run . penguins-raw.csv
birds  intervals with the true mean, seed 11
    3  1465 of 2000, 73 %
    5  1702 of 2000, 85 %
   10  1810 of 2000, 90 %
   20  1841 of 2000, 92 %
   50  1882 of 2000, 94 %
```

Một khoảng 95 phần trăm giữ lời hứa sẽ chứa số trung bình thật trong 95 trên 100 mẫu. Với 50 con, khoảng của ta tiến gần đến đó. Với ba con, nó chỉ làm được trong 73 trên 100 mẫu, mà vẫn nói "95 phần trăm". Nửa trái của @fig:f6-11-failures vẽ điều này. Có hai nguyên nhân cùng tác động. Độ phân tán nhỏ hơn mức đúng, theo hệ số $\sqrt{(n-1)/n}$ như bạn đã thấy. Và ba con chim cỡ trung bình của đàn không kể được gì về những con nhẹ và những con nặng. Với mẫu nhỏ từ một đàn như thế này, hãy dùng khoảng của F4.

## Giá trị lớn nhất

Con chim cánh cụt Gentoo nặng nhất đàn nặng bao nhiêu? Con nặng nhất trong mười con của ta có 5 800 g. Hãy để *bootstrap* nói điều đó chắc chắn đến đâu. Thay cho số trung bình, vòng lặp giờ lấy `slices.Max(resample(dice, masses))`:

```text file=examples/F6/c11largest/session.txt region=run
$ go run .
heaviest of the ten: 5800 g
the same in 6454 resamples of 10000
heavier in 0 of them, seed 11
```

Trong khoảng 65 trên 100 mẫu rút lại, con nặng nhất vẫn là con ấy. Trong những mẫu còn lại, đó là một con nhẹ hơn, và không bao giờ là một con nặng hơn. Làm sao có được? Một mẫu rút lại chỉ có những con chim của mẫu. Bảng của cả đàn có một con 6 300 g, và không số vòng nào đưa được nó vào quyển sổ của ta.

::: figure fig:f6-11-failures {fig=f6-11-failures width=1 alt="Đồ thị a vẽ số phần trăm khoảng chứa số trung bình thật theo số chim, từ 3 đến 50. Các điểm leo dần lên gần một đường đứt ở 95. Đồ thị b vẽ con chim nặng nhất của một mẫu rút lại: một cột cao ở 5 800 g, những cột thấp hơn bên trái nó, và xa về bên phải một đường đứt ở 6 300 g, ghi con nặng nhất thật."}
Hai lần sai. (a) Với ít chim, khoảng 95 phần trăm chứa số trung bình thật quá ít lần (mô phỏng, 2 000 mẫu cho mỗi điểm). (b) Con nặng nhất của 10 000 mẫu rút lại, mô phỏng, không bao giờ vượt qua con nặng nhất của mẫu.
:::

::: estimate est:f6-11-largest-again (Vì sao là 65 trên 100)
Một mẫu rút lại trượt mất con nặng nhất với xác suất $0.9^{10} = 0.35$, nên nó chứa con ấy với xác suất 0,65. Với một trăm con chim, con số vẫn là $1 - 0.99^{100} = 0.63$.
:::

Peter Bickel và David Freedman đã chứng minh cho một trường hợp đơn giản rằng *bootstrap* không tìm ra độ phân tán của giá trị lớn nhất, dù mẫu có lớn đến đâu [@bickel1981bootstrap; @bickel2008extrema]. Giá trị lớn nhất phụ thuộc vào một con chim đứng ở mép.

## Một con chim, mười lần

Một sinh viên cân một con chim cánh cụt mười lần. Cân hiện 4 990, 5 010, 5 000 g và cứ thế. *Slice* có mười giá trị, chương trình chạy, và ra một khoảng rộng 10 g. Nó cho biết cái cân vững đến đâu. Về cả đàn, nó không nói gì.

Bạn đã biết chuyện này từ F4 với tên [[pseudoreplication|giả lặp]]. Hàm `resample` coi mọi giá trị như thể mỗi giá trị đến từ một con chim riêng. Nếu bạn có năm tổ, mỗi tổ bốn chim non, hãy rút trong năm tổ, và để chim non của tổ được rút đi cùng nhau (@exr:f6-11-chicks-in-nests).

## Một mẫu bị lệch

Vị khách của ta đã lấy ba con đứng gần lều nhất. Biết đâu vào giờ ấy những con nặng đang ở ngoài biển. *Bootstrap* đo xem ngẫu nhiên đẩy một kết quả đi bao xa. Nó không đo xem một cách chọn tồi đẩy kết quả ấy đi bao xa.

Vậy hãy hỏi ba câu trước khi tin một khoảng như thế. Có nhiều hơn dăm ba giá trị không? Kết quả đến từ khoảng giữa của mẫu chứ không phải từ mép của nó? Mỗi giá trị có được rút một cách ngẫu nhiên và riêng rẽ không?

::: check chk:f6-11-million-rounds
Một đồng nghiệp có năm con chim và cho chương trình chạy một triệu vòng, "để bù cho mẫu nhỏ". Việc đó thay đổi điều gì, và không thay đổi điều gì?
:::
