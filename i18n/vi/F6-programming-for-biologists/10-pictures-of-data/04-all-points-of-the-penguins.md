---
title: Mọi điểm của đàn chim cánh cụt
source: content/F6-programming-for-biologists/10-pictures-of-data/04-all-points-of-the-penguins.md
source_hash: "a9e09ef4"
translator: agent:f6-ch10
reviewed_by: ""
---

Ta trở lại hòn đảo. Hàm `readPenguins` ở Chương 7 đọc bảng thô và cho một *slice* các con chim, còn một trục thì đặt một giá trị vào chỗ của nó. Vậy ta có thể đưa cả 342 con chim lên một tờ giấy.

Mỗi loài trong ba loài có một dấu riêng. Trong SVG, ta có thể vẽ một hình quanh điểm 0 và 0, rồi dời cả hình đến chỗ của nó. *Map* `mark` giữ ba hình ấy:

```go file=examples/F6/c10penguins/main.go region=draw-birds
// mark holds one shape and one colour for each species, drawn
// around the point (0, 0).
var mark = map[string]string{
    "Adelie":    `<circle r="3" fill="#1D4ED8"/>`,
    "Chinstrap": `<path d="M-3 -3 h6 v6 h-6 z" fill="#B45309"/>`,
    "Gentoo":    `<path d="M0 -4 l4 7 h-8 z" fill="#0D9488"/>`,
}

func drawBirds(w io.Writer, birds []penguin, x, y axis) {
    for _, bird := range birds {
        px, py := place(x, bird.flipper), place(y, bird.mass)
        fmt.Fprint(w, `<g opacity="0.6" transform=`)
        fmt.Fprintf(w, `"translate(%.1f %.1f)">`, px, py)
        fmt.Fprintln(w, mark[bird.species]+`</g>`)
    }
}
```

Trong mỗi vòng, `place` tính hai chỗ của một con chim, và `translate` dời dấu đến đó. Độ đục `opacity` 0,6 để cho nền giấy lộ qua. Các trục được tạo như ở mục trước, từ 170 đến 235 mm và từ 2 500 đến 6 500 g. Hãy chạy chương trình `examples/F6/c10penguins`, nó vẽ @fig:f6-10-all-penguins. Hai dòng đầu nó in ra nói rằng 342 con chim đã được vẽ, 2 hàng bị bỏ ra, và 68 con chim có chung chỗ với con khác:

```text file=examples/F6/c10penguins/session.txt region=run
$ go run . penguins-raw.csv
342 birds drawn, 2 rows left out
68 birds share their place with another
$ grep -c "#1D4ED8" penguins.svg
152
```

Trước khi ngắm bức hình, hãy đếm. $342 + 2 = 344$ là số hàng của bảng. Sau đó dòng lệnh tìm trong tệp những dòng có màu lam của chim Adélie. Có 152 dòng. Nhưng chỉ có 151 con Adélie đủ cả hai con số! Có con nào bị vẽ hai lần chăng? Không. Phần chú giải ở góc hình cũng có một hình tròn, bên cạnh cái tên.

::: figure fig:f6-10-all-penguins {fig=f6-10-all-penguins width=1 alt="Biểu đồ phân tán của 342 con chim cánh cụt, chiều dài cánh chèo từ 170 đến 235 mm sang phải và khối lượng cơ thể từ 2 500 đến 6 500 g lên trên. Hình tròn màu lam cho 151 con Adélie và hình vuông màu nâu cho 68 con Chinstrap tạo thành một đám ở phía dưới bên trái. Hình tam giác màu lục lam cho 123 con Gentoo tạo thành đám thứ hai ở phía trên bên phải, từ 203 đến 231 mm. Trong cả hai đám, các điểm đi lên về bên phải."}
Mỗi con chim là một dấu, như trong tệp SVG của chương trình bạn chạy. Để in trong sách, chúng được vẽ lại từ cùng cái bảng ấy [@gorman2014; @horst2020].
:::

Đây là một [[scatter-plot|biểu đồ phân tán]], như bạn đã biết từ tập F4. Chinstrap là chim cánh cụt quai mũ. 342 điểm nói được điều gì mà một bảng các số trung bình không nói được?

- **Có hai đám.** Chim Gentoo đứng riêng, cánh chèo dài và khối lượng lớn. Hai loài kia chung một đám: chỉ với hai con số này, bạn không phân biệt được chim Adélie với chim Chinstrap.
- **Trong mỗi đám, các điểm đi lên.** Nói chung, cánh chèo dài hơn đi với con chim nặng hơn.
- **Độ trải thì rộng.** Ở chiều dài cánh chèo \qty{190}{mm} có cả chim nhẹ lẫn chim nặng. Chiều dài không ấn định khối lượng.

Khối lượng trung bình của cả 342 con chim là \qty{4202}{g}. Độ cao ấy nằm ở chỗ cả hai đám đều thưa dần, và nếu dùng để mô tả "một con chim cánh cụt" thì nó gây hiểu lầm.

::: pitfall pit:f6-10-hidden-points
Chương trình tìm thấy 68 con chim có chung chỗ với một con khác. Thước được đọc đến milimét gần nhất, và cân đến 25 hoặc \qty{50}{g} gần nhất [@gorman2014]. Vì vậy dấu này hay che dấu kia, và bức hình của bạn cho thấy ít chim hơn số bạn đã đo. Nhờ `opacity`, hai dấu chồng lên nhau trông đậm hơn một dấu. Cách khác: dùng dấu nhỏ hơn, hoặc dời mỗi dấu đi một chút một cách ngẫu nhiên, và khi đó bạn phải nói cho người đọc biết.
:::

Bây giờ hãy đổi một dòng. Đặt đầu thấp của trục khối lượng từ 2500 về 0, và dự đoán bức hình. Hai đám trở nên dẹt hơn, và hai phần năm dưới cùng của tờ giấy bỏ trống. Với các điểm, trục có thể bắt đầu gần giá trị nhỏ nhất, vì người đọc nhìn *chỗ* của điểm so với các vạch chia. Các cột có quy tắc khác, và @sec:the-same-data-badly-and-well cho biết vì sao.

::: check chk:f6-10-count-the-triangles
Bạn đếm những dòng có `#0D9488`, màu của chim Gentoo, trong tệp SVG. Bạn chờ đợi con số nào? Còn với chim Chinstrap?
:::
