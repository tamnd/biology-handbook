---
title: Bảng gồm các struct
source: content/F6-programming-for-biologists/05-many-things/05-a-table-of-structs.md
source_hash: "a3bb5d7a"
translator: agent:f6-ch05
reviewed_by: ""
---

Một chiếc hộp cho một con chim, và một hàng những chiếc hộp như thế cho cả đàn. Đó chính là một bảng: mỗi hàng của bảng là một struct, và bảng là một slice gồm các struct ấy. Đây là năm con chim, gõ tay từ bảng thật có 344 con [@gorman2014; @horst2020]. Đi cùng chúng là một câu hỏi: những con nào là Gentoo?

```go file=examples/F6/c05table/main.go region=table
birds := []penguin{
    {"Adelie", 181, 3750},
    {"Chinstrap", 192, 3500},
    {"Gentoo", 211, 4500},
    {"Adelie", 186, 3800},
    {"Gentoo", 230, 5700},
}
gentoos := []penguin{}
for _, b := range birds {
    if b.species == "Gentoo" {
        gentoos = append(gentoos, b)
    }
}
fmt.Println(gentoos)
```

Nó in ra `[{Gentoo 211 4500} {Gentoo 230 5700}]`, hai con chim còn nguyên vẹn.

Kiểu `[]penguin` là một slice gồm các con chim cánh cụt. Bên trong nó, bạn có thể bỏ chữ `penguin` trước mỗi con chim, và cả tên các trường, nếu bạn viết đủ mọi giá trị theo đúng thứ tự trong bản thiết kế.

Vòng lặp nhìn từng hàng, đặt một câu hỏi, và đưa những hàng có câu trả lời "đúng" vào một slice mới. Bảng vẫn như cũ. Đổi câu hỏi là bạn có một chương trình khác: `b.mass > 4000`, hoặc `b.flipper < 190`. Không khối lượng nào lạc mất cánh chèo của nó trên đường đi, vì con chim chuyển từ slice này sang slice kia trong nguyên một chiếc hộp.

## Một lần hiệu chỉnh bị mất

Giả sử bạn phát hiện ra rằng hôm ấy chiếc cân chỉ dư \qty{25}{g} (con số tưởng tượng, như cái túi). Mọi khối lượng trong bảng đều cần hiệu chỉnh. Vòng lặp thứ nhất dưới đây trông có vẻ đúng. Hãy đoán xem hai dòng kết quả sẽ in gì cho con chim đầu tiên, con nặng \qty{3750}{g}:

```go file=examples/F6/c05lostchange/main.go region=lost
for _, b := range birds {
    b.mass -= 25
}
fmt.Println("first loop: ", birds[0].mass, "g")
for i := range birds {
    birds[i].mass -= 25
}
fmt.Println("second loop:", birds[0].mass, "g")
```

```text file=examples/F6/c05lostchange/session.txt region=run
$ go run .
first loop:  3750 g
second loop: 3725 g
```

Vòng lặp thứ nhất làm việc năm lần và không đổi được gì trong bảng. Ở mỗi vòng, `b` là một bản sao của con chim, và phần hiệu chỉnh rơi vào bản sao. Vòng lặp thứ hai không có bản sao. Nó đi theo số của các ô, và `birds[i].mass` là khối lượng nằm trong bảng.

Vậy hãy đọc các hàng bằng `for _, b := range birds`, và sửa chúng bằng `for i := range birds` cùng với `birds[i]`.

Ở @sec:two-slices-one-row-of-boxes, bạn muốn một bản sao mà không có. Ở đây bạn có một bản sao mà không muốn. Khi không chắc mình đang có cái nào, hãy đổi một giá trị rồi in bản gốc ra.

## Con nhẹ nhất đứng trước

Muốn sắp xếp một bảng, bạn phải nói cái gì đứng trước. Với số và với chữ, máy đã có sẵn một thứ tự. Với chim cánh cụt thì không: theo khối lượng, theo cánh chèo, hay theo tên? Bạn đưa ra quy tắc dưới dạng một hàm nhỏ so sánh hai con chim:

```go file=examples/F6/c05sorted/main.go region=by-mass
func byMass(a, b penguin) int {
    return cmp.Compare(a.mass, b.mass)
}
```

`cmp.Compare`, lấy từ bộ công cụ `cmp`, cho một số nhỏ hơn 0 khi giá trị thứ nhất nhỏ hơn, số 0 khi hai giá trị bằng nhau, và một số lớn hơn 0 khi giá trị thứ nhất lớn hơn. `slices.SortFunc` hỏi hàm của bạn về từng cặp chim cho tới khi cả hàng đúng thứ tự. Bạn viết `slices.SortFunc(birds, byMass)`, không có dấu ngoặc sau cái tên `byMass`, vì bạn không tự gọi nó.

@fig:f6-05-table cho thấy hàng ô trước và sau. Ở đây mỗi khối lượng vẫn ở lại với con chim của nó. Việc sắp xếp diễn ra ngay tại chỗ, nên nếu thứ tự cũ có ý nghĩa, chẳng hạn thứ tự của các tổ, hãy sắp xếp một bản sao.

::: figure fig:f6-05-table {fig=f6-05-table width=1 alt="Hai hàng, mỗi hàng năm hộp, mỗi hộp có loài, chiều dài cánh chèo và khối lượng của một con chim cánh cụt. Trước khi sắp xếp, các khối lượng là 3750, 3500, 4500, 3800, 5700. Sau đó chúng là 3500, 3750, 3800, 4500, 5700. Các đường nối đưa mỗi hộp tới chỗ mới."}
Slice `birds` trước và sau `slices.SortFunc(birds, byMass)`. Cả chiếc hộp di chuyển, nên khối lượng, cánh chèo và tên của một con chim luôn ở cùng nhau.
:::

::: check chk:f6-05-question-in-the-loop
Vòng lặp đầu tiên của mục này giữ lại những hàng nào khi điều kiện là `b.species != "Gentoo" && b.mass > 3600`? Hãy làm bằng tay với năm con chim.
:::

::: check chk:f6-05-heaviest-first
Bạn muốn con nặng nhất đứng trước. Bạn đổi gì trong `byMass`?
:::
