---
title: Ô trống của một bảng
source: content/F6-programming-for-biologists/07-files-and-tables/04-the-empty-cell-of-a-table.md
source_hash: "72b3d820"
translator: agent:f6-ch07
reviewed_by: ""
---

Hãy trở lại tổ số 2 trên Torgersen. Một con chim, N2A1, nặng \qty{3250}{g}. Con kia, N2A2, cũng đã đứng trên đám sỏi, có một quả tim, hai cánh chèo và một khối lượng. Ta biết rằng nó có khối lượng. Ta không biết là bao nhiêu.

Ô của một con chim như vậy cần một kí hiệu nói rằng "không ai biết". Bảng chim cánh cụt viết NA, "not available". Các bảng khác để ô trống, hoặc viết một dấu gạch, hoặc `-999`. Nhà thống kê Karl Broman khuyên nên điền mọi ô và dùng một mã duy nhất cho các lỗ hổng, để người đọc thấy rằng chỗ trống ấy là có chủ ý chứ không phải bị bỏ quên [@bromandataorg]. Một con số như `-999` là một mã tồi, vì chương trình có thể đem nó ra cộng.

::: definition def:f6-07-missing-value (Giá trị khuyết) {lean="none: a term of data handling, not a statement of mathematics"}
**Giá trị khuyết** là một giá trị có tồn tại hoặc có thể tồn tại, mà bảng không biết. Ô chứa một kí hiệu cho điều này, chẳng hạn `NA`, và không bao giờ chứa một con số.
:::

Giá trị khuyết không phải là số không. Một hộp tổ có 0 quả trứng là hộp đã được mở ra, và bên trong trống không. Một hộp tổ có NA là hộp chưa được mở. Cái thứ nhất là một kết quả, cái thứ hai là một lỗ hổng. @fig:f6-07-missing-map cho thấy mọi lỗ hổng trong sáu cột của bảng chim cánh cụt.

::: figure fig:f6-07-missing-map {fig=f6-07-missing-map width=0.95 alt="Một bản đồ có 344 hàng và sáu cột, với một gạch sẫm cho mỗi ô khuyết. Mỏ, cánh chèo và khối lượng mỗi cột có hai gạch, ở cùng hai hàng. Giới tính có 11, nitơ có 14 và cacbon có 13."}
Các lỗ hổng nằm ở đâu. Mỗi gạch là một ô có NA. Hai con chim không có số đo nào cả, và nhiều con hơn thì không có giới tính hoặc không có giá trị từ máu. Dữ liệu về chim cánh cụt ở quần đảo Palmer [@horst2020].
:::

Các lỗ hổng ít, và phần lớn đều có lí do. Hai con chim không có chiều dài cánh chèo cũng chính là hai con không có khối lượng: những con trưởng thành này chưa được lấy mẫu. Với những con khác, cột ghi chú viết "Not enough blood for isotopes.", tức là không đủ máu để đo đồng vị, hoặc "Sexing primers did not amplify.", nghĩa là phép thử giới tính không cho câu trả lời. Vì sao một giá trị bị khuyết cũng là một mẩu dữ liệu.

## Số không làm gì với số trung bình

Hãy tính tay với bốn con trưởng thành đầu tiên của bảng. Khối lượng của chúng là 3 750 g, 3 800 g, 3 250 g và NA. Ba khối lượng cộng lại được 10 800 g. Với ba con chim đã đo, trung bình là 10 800 / 3 = 3 600 g. Nếu lỗ hổng được tính là 0 thì có bốn giá trị, và trung bình là 10 800 / 4 = 2 700 g. Một số không giả kéo số trung bình xuống 900 g.

Không con nào trong ba con chim đã đo nhẹ hơn 3 250 g, vậy mà trung bình sai là 2 700 g. Một chương trình có làm một việc như thế không? Hãy xem `ParseFloat` cho gì với từng ô trong bốn ô:

```go file=examples/F6/c07zero/main.go region=means
// twoMeans adds up the same cells once. Then it divides by the
// number of cells, and by the number of measured birds.
func twoMeans(cells []string) (naIsZero, naLeftOut float64) {
    sum, measured := 0.0, 0
    for _, cell := range cells {
        mass, err := strconv.ParseFloat(cell, 64)
        fmt.Println(mass, err)
        sum += mass
        if err == nil {
            measured++
        }
    }
    return sum / float64(len(cells)), sum / float64(measured)
}
```

```text file=examples/F6/c07zero/session.txt region=run
$ go run .
3750 <nil>
3800 <nil>
3250 <nil>
0 strconv.ParseFloat: parsing "NA": invalid syntax
2700 3600
```

Hãy nhìn dòng thứ tư. Với `NA`, hàm cho hai thứ: số 0 và một lỗi nói rõ vì sao. Ba ô đầu cho số của chúng và `<nil>`, nghĩa là không có lỗi. Số 0 ấy không phải là câu trả lời. Phần đáng kể là lỗi. Một chương trình bỏ qua bước kiểm tra sẽ coi số 0 là một khối lượng. Dòng cuối là hai số trung bình mà bạn đã tính tay.

Trong cả bảng, 2 trên 344 con chim không có khối lượng. Nếu tính chúng là số không, trung bình chuyển từ 4 201,8 g xuống 4 177,3 g. Lỗi này tệ hơn con chim cánh cụt 200,9 g, vì 4 177,3 g trông hoàn toàn ổn. Sẽ không ai nhận ra. Vậy hãy kiểm tra lỗi mỗi lần bạn biến một văn bản thành một số, và đừng bao giờ để một ô tự nó trở thành số.

::: check chk:f6-07-empty-text
Bạn thêm một ô trống `""` vào bốn ô trong `main`. Hãy dự đoán dòng mới của kết quả, và dự đoán điều gì xảy ra với từng số trung bình.
:::

## Có được phép bỏ một con chim ra không?

Bỏ hai con chim ấy ra có vẻ vô hại, và ở đây đúng là vô hại: 342 trong 344 con chim ở lại. Nhưng quy tắc "bỏ nó ra" nói một điều gì đó về thế giới. Nó nói rằng những con chim có lỗ hổng cũng giống những con không có.

Hãy hình dung một chiếc cân chỉ cân được đến 5 000 g, và một ghi chú "NA, nặng quá". Bỏ những con chim ấy ra, và số trung bình của bạn là trung bình của những con nhẹ hơn. Đây là một [[sampling-bias|thiên lệch chọn mẫu]] lọt vào sau khi mẫu đã được lấy. Những người trên đảo có một cân lò xo đến \qty{5}{kg} và một cân đến \qty{10}{kg} [@gorman2014], nên những con chim nặng của họ có trong bảng. Trước khi bỏ một hàng, hãy hỏi điều gì đã tạo ra lỗ hổng, và điều đó có làm thay đổi cả giá trị hay không.

