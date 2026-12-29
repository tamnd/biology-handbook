---
title: Dấu phẩy, dấu ngoặc kép và cột
source: content/F6-programming-for-biologists/07-files-and-tables/02-commas-quotes-and-columns.md
source_hash: "444d87d6"
translator: agent:f6-ch07
reviewed_by: ""
---

Một con chim cánh cụt của những hòn đảo này nặng bao nhiêu? Ba con chim ở những hàng đầu nặng 3 750 g, 3 800 g và 3 250 g. Đó là cỡ khối lượng của một con mèo nhà được ăn no. Vậy trung bình của cả bảng phải là vài nghìn gam.

Kế hoạch trông ổn. Đọc hết dòng này đến dòng khác, cắt mỗi dòng ở các dấu phẩy, lấy ô khối lượng cơ thể, biến nó thành một số, rồi gom các số vào một *slice*. Hãy đếm các tên trong dòng tiêu đề từ 0, như Go vẫn làm, và `Body Mass (g)` mang số 12. Có hai công cụ mới. `strings.Split` cắt một văn bản ở mọi kí hiệu mà bạn nêu và trả về một *slice* gồm các mảnh. `strconv.ParseFloat` đọc một văn bản và trả về một `float64` cùng một lỗi. Đây là vòng lặp:

```go file=examples/F6/c07falsemean/main.go region=loop
for scanner.Scan() {
    pieces := strings.Split(scanner.Text(), ",")
    mass, err := strconv.ParseFloat(pieces[12], 64)
    if err != nil {
        continue // the header, or a cell without a number
    }
    masses = append(masses, mass)
}
```

`continue` bỏ qua dòng tiêu đề và những con chim không được đo, vì các mảnh của chúng không phải là số. Hàm `mean` của Chương 5 làm phần còn lại:

```text file=examples/F6/c07falsemean/session.txt region=run
$ go run . penguins-raw.csv
342 birds, mean body mass 200.9 g
```

Không có lỗi, một số đếm hợp lí, và một con chim cánh cụt trung bình nặng 200,9 g, bằng một quả táo to. Một cái máy cộng các số thì không thể thấy điều đó là lạ. Bạn thì có thể, vì bạn đã viết một phỏng đoán ra trước.

## Mười tám mảnh cho mười bảy cái tên

Điều gì đã sai? Hãy làm bằng tay điều mà chương trình đã làm, với con chim thứ ba. @fig:f6-07-comma-shift cho thấy một đoạn dòng của nó với nhát kéo ở mọi dấu phẩy.

::: figure fig:f6-07-comma-shift {fig=f6-07-comma-shift width=1 alt="Hai hàng ô. Ở hàng trên, ô Adult, 1 Egg Stage bị cắt thành hai mảnh, nên 18 đứng dưới cánh chèo và 195 đứng dưới khối lượng. Ở hàng dưới, giai đoạn là một ô, 195 đứng dưới cánh chèo và 3250 đứng dưới khối lượng."}
Thừa một dấu phẩy. Giai đoạn của mỗi con chim được viết là `"Adult, 1 Egg Stage"` (trưởng thành, giai đoạn một trứng), với một dấu phẩy nằm trong dấu ngoặc kép. Nhát cắt ở mọi dấu phẩy chẻ đôi ô này, và mọi mảnh sau đó dời sang phải một chỗ.
:::

Dấu phẩy bên trong giai đoạn là một phần của văn bản. Hai dấu ngoặc kép bao quanh nói điều đó: "những gì đứng giữa chúng tôi là một ô". Cái kéo không nhìn đến chúng. Mỗi hàng trong 344 hàng bị cắt thành 18 mảnh, trong khi dòng tiêu đề có 17 cái tên. Vậy mảnh số 12 là chiều dài cánh chèo, và chương trình đã nói với bạn rằng cánh chèo trung bình dài 200,9 mm. Điều này đúng, và nó là câu trả lời cho một câu hỏi khác.

Dấu ngoặc kép không phải là thói quen riêng của các tác giả này. Một tài liệu ngắn năm 2005, RFC 4180, ghi lại định dạng ấy: ô nào có dấu phẩy, dấu ngoặc kép hoặc chỗ hết dòng thì đứng trong dấu ngoặc kép, và một dấu ngoặc kép bên trong ô như vậy được viết hai lần [@rfc4180].

## Một bộ đọc tôn trọng dấu ngoặc kép

Những người làm ra Go đã viết một bộ cắt tốt hơn và đặt nó trong thư viện chuẩn, ở gói `encoding/csv` [@gocsv2026]. Hãy dùng nó như sau, thay cho bộ quét:

```go file=examples/F6/c07csv/main.go region=rows
rows, err := csv.NewReader(file).ReadAll()
if err != nil {
    return nil, err
}
at := columns(rows[0])
for _, row := range rows[1:] {
    cell := row[at["Body Mass (g)"]]
    mass, err := strconv.ParseFloat(cell, 64)
    if err != nil {
        continue // a cell without a number
    }
    masses = append(masses, mass)
}
```

`ReadAll` trả về một *slice* gồm các hàng, và mỗi hàng là một *slice* gồm các văn bản. Vậy `rows[0]` là dòng tiêu đề, `rows[1]` là con chim thứ nhất, và `rows[1:]` là tất cả các con chim.

Thay đổi thứ hai cũng quan trọng không kém. Số 12 đã biến mất. Chương trình tra cột theo tên, bằng một *map* mà hàm nhỏ này làm ra từ dòng tiêu đề:

```go file=examples/F6/c07csv/main.go region=columns
// columns gives the place of each column name in the header.
func columns(header []string) map[string]int {
    at := map[string]int{}
    for i, name := range header {
        at[name] = i
    }
    return at
}
```

Nếu sang năm có người thêm một cột ở bên trái, một chương trình có số 12 sẽ sai trong im lặng, còn một chương trình có cái tên vẫn chạy đúng. Hãy chạy nó:

```text file=examples/F6/c07csv/session.txt region=run
$ go run . penguins-raw.csv
342 birds, mean body mass 4201.8 g
```

Trung bình là 4 201,8 g cho 342 con chim. Nó hợp với ba con chim mà bạn đã biết, và nó là khối lượng của một con chim cánh cụt.

Trong *map* còn một cái bẫy, và bạn đã gặp nó ở Chương 5. Hãy viết `"Body mass (g)"` với chữ m thường, và *map* không có cái tên đó nên cho 0. Khi ấy `row[0]` là tên của đợt nghiên cứu. Một cái tên sai một chữ phải làm chương trình dừng lại.

::: check chk:f6-07-which-column
Trong chương trình dùng kéo, bạn phải lấy mảnh số mấy để được khối lượng cơ thể? Vì sao đó là một cách sửa tồi?
:::

Bộ đọc của thư viện chuẩn cũng đếm số ô. Khi một hàng có ít ô hơn dòng tiêu đề, nó dừng lại. Ở đây dòng cuối của một bảng nhỏ bị đứt mất một phần:

```text file=examples/F6/c07csv/session.txt region=gap
$ go run . gap.csv
record on line 3: wrong number of fields
exit status 1
```

Thông báo nêu số dòng và nói rằng số ô không đúng, nên bạn biết phải nhìn vào đâu.
