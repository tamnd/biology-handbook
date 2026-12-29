---
title: Một struct cho một con vật
source: content/F6-programming-for-biologists/05-many-things/04-a-struct-for-one-animal.md
source_hash: "ab2de75a"
translator: agent:f6-ch05
reviewed_by: ""
---

Một con chim cánh cụt Gentoo đứng bên tổ trên một hòn đảo gần Nam Cực. Người ta đo cánh chèo của nó bằng thước, \qty{211}{mm}, rồi cân nó, \qty{4500}{g}. Trên hai hòn đảo khác cách đó không xa, họ cân một con chim cánh cụt Adélie nặng \qty{3750}{g} và một con chim cánh cụt quai mũ nặng \qty{3500}{g}. Đây là những con chim có thật trong bảng của @gorman2014, và bảng ấy viết tên các loài dưới dạng: Adelie, Chinstrap (quai mũ) và Gentoo.

Bạn có thể giữ các tên trong một slice và các khối lượng trong một slice khác, mỗi con chim ở cùng một vị trí trong cả hai. Cách này dùng được, cho tới khi bạn muốn xếp các tên theo thứ tự chữ cái:

```go file=examples/F6/c05lists/main.go region=lists
species := []string{"Gentoo", "Adelie", "Chinstrap"}
masses := []float64{4500, 3750, 3500}
slices.Sort(species)
for i, name := range species {
    fmt.Println(name, masses[i], "g")
}
```

```text file=examples/F6/c05lists/session.txt region=run
$ go run .
Adelie 4500 g
Chinstrap 3750 g
Gentoo 3500 g
```

Hãy so với những con chim ở trên. Con Adélie mang khối lượng của con Gentoo, còn con Gentoo thành con nhẹ nhất trong ba con. `slices.Sort` đã xếp các tên theo thứ tự. Nó không làm gì với các khối lượng, vì không dòng nào bảo nó rằng hai hàng đi cùng nhau. @fig:f6-05-drifted vẽ điều này ở phần (a). Chuyện tương tự xảy ra khi bạn sắp xếp riêng một cột của bảng tính.

Các thông tin về một con vật nên nằm trong một chiếc hộp.

::: definition def:f6-05-struct (Struct)
Một **struct** là một giá trị ghép từ nhiều phần có tên, và mỗi phần có kiểu riêng. Các phần ấy gọi là trường.
:::

Bạn mô tả chiếc hộp một lần, bên ngoài `main`, và đặt tên cho nó:

```go file=examples/F6/c05bag/main.go region=penguin
type penguin struct {
    species string  // "Adelie", "Chinstrap" or "Gentoo"
    flipper float64 // flipper length in mm
    mass    float64 // body mass in g
}
```

Đây là bản thiết kế của chiếc hộp, và nó chưa chứa con chim nào. Từ đây `penguin` là một kiểu dữ liệu, như `int` hay `string`. Các chú thích cho biết đơn vị, vì một trường tên là `mass` có thể chứa số tính bằng g hoặc bằng kg mà không ai nhìn ra là đơn vị nào.

::: figure fig:f6-05-drifted {fig=f6-05-drifted width=1 alt="(a) Các ô tên, Gentoo, Adelie, Chinstrap, nằm trên các ô khối lượng, 4500, 3750, 3500. Sau khi sắp xếp, các tên là Adelie, Chinstrap, Gentoo, còn các khối lượng không nhúc nhích. (b) Một con chim cánh cụt Gentoo bên chiếc hộp mang tên bird có ba phần, species Gentoo, flipper 211, mass 4500."}
(a) Hai danh sách mà chỉ mình bạn biết là một cặp. Sau khi sắp xếp, mỗi khối lượng nằm dưới một tên sai. (b) Một struct giữ các thông tin về một con chim trong một chiếc hộp, nên không gì tách chúng ra được. Ở đây species là loài, flipper là chiều dài cánh chèo, mass là khối lượng.
:::

Bạn tạo ra một con chim bằng cách điền các phần, và bạn lấy một phần bằng dấu chấm và tên của nó:

```go file=examples/F6/c05bag/main.go region=use
bird := penguin{species: "Gentoo", flipper: 211, mass: 4750}
takeOffCopy(bird, 250)
fmt.Println(bird.species, bird.mass, "g")
takeOff(&bird, 250)
fmt.Println(bird.species, bird.mass, "g")
```

Vì sao con chim này nặng \qty{4750}{g} chứ không phải 4500? Những người đi thực địa cân từng con chim cánh cụt bằng một chiếc cân lò xo và một cái túi [@gorman2014]. Giả sử cân chỉ \qty{4750}{g} cho cả chim lẫn túi, và cái túi nặng \qty{250}{g}. (Hai con số này là tưởng tượng.) Phải trừ cái túi đi. Chương trình có hai hàm cho việc đó, và kết quả cho thấy chỉ một trong hai làm được:

```text file=examples/F6/c05bag/session.txt region=run
$ go run .
Gentoo 4750 g
Gentoo 4500 g
```

## Bản sao, hay chính con chim

Đây là hai hàm ấy. Hãy tìm chỗ khác nhau trước khi đọc tiếp.

```go file=examples/F6/c05bag/main.go region=take-off
func takeOffCopy(bird penguin, bag float64) {
    bird.mass -= bag
}

func takeOff(bird *penguin, bag float64) {
    bird.mass -= bag
}
```

Chỗ khác nhau là một dấu sao. Hàm thứ nhất nhận một bản sao của cả chiếc hộp, như mọi hàm trong Chương 4, Hàm, đều nhận bản sao. Nó trừ \qty{250}{g} ở bản sao, hàm kết thúc, và bản sao biến mất. Con chim của `main` vẫn nặng 4750.

Hàm thứ hai có đầu vào kiểu `*penguin`. Đây là một con trỏ: một mẩu giấy ghi con chim nằm ở chỗ nào trong bộ nhớ. Bên gọi viết mẩu giấy ấy bằng dấu `&`, và bạn có thể đọc `&bird` là "chỗ của `bird`". Bây giờ `bird.mass` bên trong hàm nghĩa là khối lượng của con chim ở chỗ ấy, và chỉ có một con thôi.

Bạn cần con trỏ khi một hàm phải đổi một ô của bên gọi. Khi hàm chỉ đọc, hãy đưa cho nó giá trị. Chiếc hộp nhỏ của một slice cũng giữ một chỗ trong bộ nhớ như thế. Vì vậy `clean := raw` đã cho hai cái tên của một hàng.

::: check chk:f6-05-which-form
Một chương trình giữ, cho mỗi cây, loài của nó, chiều cao tính bằng cm và cây có đang ra hoa hay không. Hãy viết kiểu dữ liệu ấy. Ba trường có ba kiểu nào?
:::
