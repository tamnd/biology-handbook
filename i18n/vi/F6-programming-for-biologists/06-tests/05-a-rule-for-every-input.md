---
title: Một quy tắc cho mọi đầu vào
source: content/F6-programming-for-biologists/06-tests/05-a-rule-for-every-input.md
source_hash: "fdf8be13"
translator: agent:f6-ch06
reviewed_by: ""
---

Có bốn cái ao, và ở một cái có thể có sa giông. Động vật để lại dấu vết DNA trong nước, và một mẫu nước có thể cho biết ai sống ở đó: với loài ếch bò ở Pháp, cách này tìm thấy con vật ở nhiều ao hơn là ngồi quan sát [@dejean2012]. Một chiếc máy đọc DNA của cả bốn mẫu cùng một lượt. Để không lẫn, trước đó mỗi mẫu được gắn một *nhãn* (tag), một đoạn DNA ngắn nhân tạo với những chữ cái của riêng mình [@hamady2008].

Đây là bốn nhãn sáu chữ: AAGAGG cho ao 1, CCAATC cho ao 2, CGCATT cho ao 3, ACCGAA cho ao 4. Bây giờ máy đưa cho bạn một đoạn bắt đầu bằng CCAATT. Không ao nào có nhãn này. Một chữ đã bị đọc sai. Nó đến từ ao nào?

Bạn so từng chỗ một. CCAATT và CCAATC khác nhau ở một chỗ. CCAATT và CGCATT khác nhau ở hai chỗ. Nhiều khả năng là ao 2.

**Khoảng cách Hamming** của hai trình tự dài bằng nhau là số chỗ mà các chữ cái của chúng khác nhau. Nó mang tên Richard Hamming, người đã dùng nó năm 1950 để tìm và sửa các lỗi trong thông điệp [@hamming1950].

```go file=examples/F6/c06tags/main.go region=distance
// hammingDistance gives the number of places where x and y have
// different letters. The two must have the same length.
func hammingDistance(x, y string) (int, error) {
    if len(x) != len(y) {
        return 0, fmt.Errorf("%q and %q differ in length", x, y)
    }
    places := 0
    for i := range len(x) {
        if x[i] != y[i] {
            places++
        }
    }
    return places, nil
}
```

Hàm từ chối hai trình tự có độ dài khác nhau, vì khi đó không ai nói được chỗ nào ứng với chỗ nào. Chương trình so ba đoạn với bốn nhãn: một đoạn sạch, một đoạn có một chữ sai, và một đoạn có hai chữ sai:

```text file=examples/F6/c06tags/session.txt region=run
$ go run .
CCAATC:  5  0  3  5
CCAATT:  5  1  2  5
CCCATT:  5  2  1  4
```

CCAATT cách ao 2 một khoảng là 1 và cách các ao khác ít nhất là 2, nên nó về đúng nhà. CCCATT có hai chữ sai. Nó cách ao của chính nó 2, mà chỉ cách ao 3 là 1. Nó sẽ bị xếp nhầm ao.

## Điều gì luôn phải đúng

Bạn biết gì về *mọi* khoảng cách, trước khi biết giá trị của nó? Hai nhãn khác nhau không bao giờ cách nhau 0. Đường từ x tới y dài bằng đường từ y về x. Và đi vòng qua một trình tự thứ ba không bao giờ ngắn hơn đi thẳng. @fig:f6-06-triangle vẽ điều cuối cùng này với ba từ.

::: figure fig:f6-06-triangle {fig=f6-06-triangle width=0.8 alt="Một tam giác, mỗi đỉnh có một từ ba chữ: ATG ở dưới bên trái, ACG ở trên, GCT ở dưới bên phải. Trên mỗi cạnh ghi số chỗ thay đổi: 1 giữa ATG và ACG, 2 giữa ACG và GCT, 3 giữa ATG và GCT. Cạnh đi thẳng được vẽ đậm. Dưới tam giác ghi 3 nhiều nhất bằng 1 + 2."}
Từ ATG tới GCT, đi thẳng hoặc đi qua ACG. Đi vòng phải đổi ít nhất là bấy nhiêu chữ như khi đi thẳng.
:::

::: proposition prop:f6-06-differences-distance (Số chỗ khác nhau là một khoảng cách)
Gọi $d(x, y)$ là số chỗ mà hai trình tự $x$ và $y$ dài bằng nhau khác nhau. Khi đó với mọi trình tự $x$, $y$ và $z$ có độ dài này:

1. $d(x, y) = 0$ chỉ khi $x = y$;
2. $d(x, y) = d(y, x)$;
3. $d(x, z) \le d(x, y) + d(y, z)$.
:::

::: proof
Nếu không có chỗ nào khác nhau thì hai trình tự có cùng chữ ở mọi chỗ, vậy chúng là một. Câu hỏi "hai chữ ở đây có khác nhau không?" có cùng câu trả lời theo cả hai thứ tự, và ta được dòng thứ hai. Với dòng thứ ba, hãy lấy một chỗ mà $x$ và $z$ khác nhau. Chữ của $y$ ở chỗ này không thể bằng cả hai chữ kia. Vậy ở đó $y$ khác $x$ hoặc khác $z$, và chỗ này được đếm ít nhất một lần ở vế phải. Điều đó đúng với mọi chỗ được đếm ở vế trái.
:::

Bây giờ hãy xem dòng thứ ba làm được gì cho các ao. Hai nhãn bất kì của ta cách nhau ít nhất là 3. Nếu một đoạn có một chữ sai, nó cách nhãn $x$ của chính nó 1. Với nhãn $z$ của một ao khác, khoảng cách từ $x$ tới $z$ nhiều nhất bằng 1 cộng với khoảng cách từ đoạn ấy tới $z$. Vậy đoạn ấy cách mọi nhãn khác ít nhất là 2. Một chữ sai không bao giờ đưa một đoạn vào nhầm ao. Những nhà sinh học phải đánh dấu hàng trăm mẫu chọn nhãn theo quy tắc này [@hamady2008].

## Hãy để máy thử tất cả

Mệnh đề không nói gì về chương trình của bạn, mà chương trình thì có thể gõ nhầm. Vậy hãy lấy quy tắc ra thử chương trình. **Kiểm thử theo tính chất** là kiểm tra một quy tắc phải đúng cho mọi đầu vào, trên rất nhiều đầu vào do chính máy tạo ra. Bạn không cần đáp số đã biết, nên có thể lấy hàng nghìn trường hợp.

Lấy những đầu vào nào? Các từ DNA ba chữ là một tập hợp tốt, vì chỉ có 64 từ như thế, chính là các codon. Một hàm nhỏ `allCodons` viết chúng ra bằng ba vòng lặp lồng vào nhau. Hàm giúp việc thứ hai, `distance`, gọi `hammingDistance` và kết thúc bài kiểm thử nếu có lỗi. Cả hai nằm trong thư mục của chương trình này. Rồi bài kiểm thử đi qua mọi codon:

```go file=examples/F6/c06tags/main_test.go region=rules
func TestDistanceRules(t *testing.T) {
    codons := allCodons()
    for _, x := range codons {
        for _, y := range codons {
            xy := distance(t, x, y)
            if (xy == 0) != (x == y) {
                t.Fatalf("%s and %s: distance %d", x, y, xy)
            }
            if xy != distance(t, y, x) {
                t.Fatalf("%s and %s: order matters", x, y)
            }
            for _, z := range codons {
                if distance(t, x, z) > xy+distance(t, y, z) {
                    t.Fatalf("detour %s, %s, %s", x, y, z)
                }
            }
        }
    }
}
```

Hai vòng lặp ngoài cho 64 nhân 64 = 4 096 cặp, và vòng lặp trong cùng cho 64 nhân 64 nhân 64 = 262 144 đường vòng. Dòng có `(xy == 0) != (x == y)` nói: hai điều này phải cùng đúng hoặc cùng sai. @fig:f6-06-codon-square cho thấy tất cả các cặp cùng một lúc.

::: figure fig:f6-06-codon-square {fig=f6-06-codon-square width=0.9 alt="Một hình vuông 64 hàng và 64 cột, mỗi hàng và mỗi cột ứng với một codon, từ AAA đến TTT theo thứ tự bảng chữ cái. Màu của mỗi ô nhỏ cho biết khoảng cách của hai codon, từ trắng là 0 đến đậm là 3. Một đường trắng chạy chéo từ góc trên bên trái xuống góc dưới bên phải, nơi mỗi codon gặp chính nó. Hai bên đường chéo giống hệt nhau. Các khối 16 và các khối 4 lặp lại cùng một hoa văn ở cỡ nhỏ hơn."}
Khoảng cách Hamming từ mỗi codon tới mỗi codon khác. Đường chéo trắng là quy tắc thứ nhất: khoảng cách chỉ bằng 0 với chính mình. Hai nửa soi gương nhau, và đó là quy tắc thứ hai.
:::

Bài kiểm thử đạt, và chỉ mất một phần nhỏ của một giây. Một bài như thế có tìm ra gì không? Hãy gài một lỗi rồi xem. Cho vòng lặp của `hammingDistance` bắt đầu từ `i := 1`, tức là bỏ qua chữ đầu tiên. Hai dòng đầu của câu trả lời là đủ:

```text file=examples/F6/c06tags/session.txt region=rules-fail
$ go test -run TestDistanceRules | head -2
--- FAIL: TestDistanceRules (0.00s)
    main_test.go:51: AAA and CAA: distance 0
```

Bạn không hề nghĩ tới cặp AAA và CAA. Máy đã gặp nó.

Một quy tắc không làm được mọi việc. Một hàm cho ra gấp đôi khoảng cách đúng vẫn giữ cả ba quy tắc. Vậy hãy dùng cả hai: vài đáp số đã biết để giữ cho độ lớn không sai, và các quy tắc để canh mọi thứ còn lại. Chương 11, Xúc xắc, để ngẫu nhiên chọn đầu vào khi có quá nhiều, không thử hết được.

**Đổi một dòng.** Cho `hammingDistance` trả về `2 * places`. Bài kiểm thử nào trong thư mục sẽ hỏng, và bài nào vẫn đạt?

::: check chk:f6-06-rule-for-share
Hãy tìm hai quy tắc mà `gcFraction` phải giữ với mọi đoạn DNA. Một quy tắc có thể nói về độ lớn của đáp số, một quy tắc khác về thứ tự các chữ cái.
:::
