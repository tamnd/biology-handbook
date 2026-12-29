---
title: Một gene trong một thế giới nhỏ
source: content/F6-programming-for-biologists/12-a-small-world/04-a-gene-in-a-small-world.md
source_hash: "1ac57410"
translator: agent:f6-ch12
reviewed_by: ""
---

Sáu con thằn lằn sống trên một hòn đảo nhỏ mà ta bịa ra. Mỗi con có hai bản sao của một gene nào đó, một từ mẹ và một từ bố. Vậy hòn đảo giữ 12 bản sao. Một [[gene>|gene]] là một đoạn [[dna>|DNA]], phân tử dài mà tế bào dùng để giữ các chỉ dẫn của mình, và nó được sao chép lại mỗi khi một con vật sinh con. Chuyện gì xảy ra với 12 bản sao nếu không bản nào tốt hơn bản nào?

Hãy chỉ giữ lại các bản sao. Mỗi bản là một tác tử, và nó chỉ có một chữ cái, từ a đến l, là tên dòng họ của nó. Số bản sao luôn là 12. Mỗi bản sao mới bắt nguồn từ một trong 12 bản cũ, rút ngẫu nhiên, với xác suất như nhau cho mỗi bản.

Hãy làm bằng tay với bốn bản sao a, b, c và d, ở các chỗ từ 0 đến 3. Bạn rút bốn lần một số từ 0 đến 3 và được 1, 3, 1 và 0. Các bản sao mới là b, d, b và a. Một dòng họ đã tăng gấp đôi, hai dòng họ vẫn như trước, và c không còn nữa.

```go file=examples/F6/c12gene/main.go region=next
// nextGeneration draws each new copy from the copies of now.
func nextGeneration(now []string, rng *rand.Rand) []string {
    next := make([]string, len(now))
    for i := range next {
        next[i] = now[rng.IntN(len(now))]
    }
    slices.Sort(next)
    return next
}
```

`next[i] = now[rng.IntN(len(now))]` là toàn bộ quy tắc: rút một chỗ, và lấy chữ cái đang đứng ở đó. `slices.Sort` xếp các chữ giống nhau cạnh nhau. Việc ấy chỉ để dễ nhìn.

Chương trình chạy tiếp cho tới khi còn một chữ cái. Lệnh `| head -6` chỉ cho thấy những dòng đầu của kết quả.

```text file=examples/F6/c12gene/session.txt region=run
$ go run . | head -6
seed 1
 0  a b c d e f g h i j k l
 1  b b d d e g j k k l l l
 2  b b b b d d e e g k l l
 3  b b b b b d e e g k k l
 4  b b b b b b d e e e l l
```

Sau một thế hệ, năm trong mười hai chữ cái đã mất: a, c, f, h và i. @fig:f6-12-gene cho thấy cả lần chạy.

::: figure fig:f6-12-gene {fig=f6-12-gene width=1 alt="Mười bảy cột, mỗi cột mười hai vòng tròn có chữ cái, các thế hệ từ 0 đến 16. Cột 0 có các chữ từ a đến l, cột 16 chỉ có chữ b. Một đường nối mỗi bản sao với bản mẹ của nó. Những đường đậm dẫn từ cột cuối về một chữ b duy nhất ở cột 0."}
Mười hai bản sao của một gene qua 16 thế hệ, từ chương trình với số mầm 1. Một đường nối mỗi bản sao với bản mà nó bắt nguồn. Các đường đậm đi ngược từ thế hệ cuối về một bản sao lúc đầu.
:::

Ở thế hệ 16, mọi bản sao đều là b, và cả 12 bắt nguồn từ một bản sao lúc đầu. Chữ b không làm gì để xứng đáng với điều này. Với số mầm 2, chữ a còn lại sau 12 thế hệ, và với số mầm 3 là chữ k sau 20 thế hệ. Các số mầm từ 1 đến 10 mất từ 10 đến 20 thế hệ.

Một chữ cái đã mất thì không bao giờ trở lại, và không có gì tạo ra chữ mới. Vì vậy số chữ cái có thể giảm chứ không thể tăng. Kết cục đã rất sít sao: chữ l có một bản sao ở thế hệ 8, bốn bản ở thế hệ 10, và không bản nào ở cuối.

::: remark rem:f6-12-drift-in-words (Tên gọi của nó)
Khi tỉ lệ của một biến thể gene thay đổi chỉ vì sự ngẫu nhiên trong việc ai để lại bản sao, đó là [[genetic-drift>|phiêu bạt di truyền]]. Một biến thể không tạo ra khác biệt nào cho con vật mang nó là một [[neutral-variant>|biến thể trung tính]]. Khi chỉ còn một biến thể, đó là [[fixation>|sự cố định]]. Tập E1 làm điều tương tự với những hạt cườm lấy từ một cái cốc.
:::

## Mười nghìn hòn đảo

Bây giờ hãy để gene có hai cách viết. Trong 12 bản sao, 3 bản mang cách viết mới, gọi là biến thể, và 9 bản mang cách viết cũ. Cả hai hoạt động tốt như nhau. Tỉ lệ của biến thể là $3/12 = 0.25$. Ở thế hệ sau nó sẽ là bao nhiêu?

Nó có thể là bất cứ giá trị nào từ 0 đến 1. Vậy hãy hỏi trung bình trên nhiều hòn đảo. Để làm điều này, chương trình không cần chữ cái. Chỉ cần biết trong $m$ bản sao có bao nhiêu bản thuộc biến thể, $k$.

```go file=examples/F6/c12share/main.go region=copies
// nextCount draws m new copies out of m old ones, of which k are
// the variant, and counts the variants among the new copies.
func nextCount(k, m int, rng *rand.Rand) int {
    count := 0
    for range m {
        if rng.IntN(m) < k {
            count++
        }
    }
    return count
}
```

Một số rút từ các số 0 đến $m - 1$ nhỏ hơn $k$ trong $k$ trên $m$ trường hợp. Vì vậy `rng.IntN(m) < k` là đúng với xác suất $k/m$. Chương trình chạy 10 000 hòn đảo trong 100 thế hệ.

```text file=examples/F6/c12share/session.txt region=run
$ go run .
seed 1, 10000 worlds, 3 of 12 copies
generation  mean share  lost  fixed
         0      0.2500     0      0
         1      0.2497   311      0
         5      0.2540  3191     85
        10      0.2575  5008    648
        20      0.2559  6591   1702
        50      0.2527  7408   2454
       100      0.2525  7474   2524
```

Cột `lost` đếm các hòn đảo không còn biến thể, và cột `fixed` đếm các hòn đảo không còn gì ngoài biến thể. Sau 100 thế hệ chỉ còn 2 hòn đảo chưa ngã ngũ. Mọi đảo khác đã đi về phía này hoặc phía kia. Vậy mà tỉ lệ trung bình (`mean share`) trên tất cả các đảo hầu như không rời khỏi 0,25.

Đây không phải là sự tình cờ của số mầm, và đây là chứng minh.

::: proposition prop:f6-12-neutral-mean (Tỉ lệ trung bình của một biến thể trung tính giữ nguyên)
Một quần thể có $m$ bản sao của một gene, $m \ge 1$, và $k$ bản trong số đó thuộc biến thể. Mỗi bản sao của thế hệ sau lấy ngẫu nhiên một trong $m$ bản sao, với xác suất như nhau cho mỗi bản. Khi đó tỉ lệ trung bình của biến thể ở thế hệ sau là $k/m$, bằng tỉ lệ hôm nay.
:::

::: proof
Hãy nhìn một bản sao mới. Nó lấy mỗi bản trong $m$ bản cũ với xác suất như nhau, và $k$ bản trong số này thuộc biến thể. Vậy nó thuộc biến thể với xác suất $k/m$.

Viết 1 cho một bản sao mới thuộc biến thể và 0 cho bản khác. Trung bình của con số này là $k/m$. Số biến thể mới là tổng của $m$ con số như thế. Trung bình của một tổng bằng tổng các trung bình, nên nó là $m \times k/m = k$. Chia cho $m$ bản sao: tỉ lệ trung bình là $k/m$.
:::

Chứng minh không nói rằng tỉ lệ giữ nguyên. Trên một hòn đảo, nó nhảy lên nhảy xuống, và chỉ trung bình là giữ nguyên. Chứng minh cũng cần xác suất như nhau cho mỗi bản sao. Nếu một biến thể để lại bản sao giỏi hơn, bước đầu tiên sẽ sai.

Trong đó còn nhiều hơn thế. Cuối cùng, mỗi hòn đảo có tỉ lệ 0 hoặc 1. Trung bình của các số 0 và 1 này vẫn là 0,25, nên cứ bốn hòn đảo phải có một đảo mang tỉ lệ 1. Với một biến thể trung tính, xác suất được cố định bằng tỉ lệ của nó lúc đầu. Ở đây là $3/12$, và chương trình đếm được 2 524 trên 10 000.

::: check chk:f6-12-single-copy
Đổi một dòng: `start = 1`. Một biến thể mới đã xuất hiện trên một bản sao duy nhất. Bạn chờ đợi nó thắng ở bao nhiêu trong 10 000 hòn đảo? Điều này nói gì về số phận của phần lớn các biến thể trung tính mới?
:::

::: simulation sim:f6-12-drift (Mười sáu bản sao đầu tiên, và một bản còn lại) {sim=drift}
Trong chương trình `drift`, mỗi bản sao của một gene là một tác tử. Một hòn đảo có 16 bản sao, và 4 bản thuộc một biến thể không tạo ra khác biệt nào. Mỗi bản sao biết tổ tiên của nó, tức là bản sao lúc đầu mà nó bắt nguồn. Ở mỗi thế hệ, từng bản trong 16 bản sao mới lấy ngẫu nhiên một bản cũ và trở nên giống bản ấy. Trên hòn đảo đầu tiên, đến thế hệ 22 chỉ còn một tổ tiên, và tổ tiên ấy không thuộc biến thể. Sau đó chương trình chạy 10 000 hòn đảo. Tỉ lệ trung bình của biến thể bắt đầu ở 0,25, và sau 200 thế hệ là 0,2486. Biến thể được cố định trên 2 486 hòn đảo, so với 2 500 theo dự tính. Các tổ tiên cho thấy vì sao. Không tổ tiên nào tốt hơn tổ tiên nào, nên mỗi tổ tiên là kẻ cuối cùng còn lại trên khoảng $10000/16 = 625$ hòn đảo. Chương trình đếm được từ 597 đến 669. Biến thể có 4 trong 16 tổ tiên, nên cứ 16 hòn đảo thì nó thắng trên khoảng 4 hòn. Trung bình phải mất 29,4 thế hệ mới chỉ còn một tổ tiên. Chương trình ghi các bảng vào `sims/F6/drift/out/`.

*Điều nó bỏ qua.* Không có biến thể mới xuất hiện, không có bản sao nào đến từ đảo khác, và số bản sao không bao giờ thay đổi. Mọi bản sao được thay cùng một lúc. Trên một hòn đảo thật, con già và con non sống bên nhau.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F6/drift -variants 1`. Một biến thể bắt đầu từ một bản sao duy nhất thắng trên 669 trong 10 000 hòn đảo. Sau đó hãy chạy với `-copies 32 -variants 8`, một hòn đảo lớn gấp đôi với cùng tỉ lệ. Trước hết hãy nói số hòn đảo mà biến thể thắng sẽ thay đổi ra sao, và thời gian sẽ thay đổi ra sao.
:::

::: check chk:f6-12-larger-island
Một hòn đảo có 1 200 bản sao, 300 bản thuộc biến thể. Xác suất cố định là bao nhiêu, và điều gì sẽ khác với hòn đảo có 12 bản sao?
:::
