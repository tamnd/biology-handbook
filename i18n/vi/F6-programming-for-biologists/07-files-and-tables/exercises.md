---
title: Bài tập
source: content/F6-programming-for-biologists/07-files-and-tables/exercises.md
source_hash: "2b287fa2"
translator: agent:f6-ch07
reviewed_by: ""
---

Một sao là bài ngắn, ba sao là một dự án nhỏ. Hãy viết dự đoán của bạn ra trước khi chạy bất cứ thứ gì. Những bảng không phải của chim cánh cụt là ví dụ với những con số bịa ra.

::: exercise exr:f6-07-count-the-cells {level=1 kind=computation}
Một bộ đọc tôn trọng dấu ngoặc kép tìm thấy bao nhiêu ô trong mỗi dòng? Nhát cắt ở mọi dấu phẩy cho bao nhiêu mảnh?

1. `N1A1,"Adult, 1 Egg Stage",181`
2. `B,9,27,`
3. `"Hue, Viet Nam","7,5",12`
:::

::: exercise exr:f6-07-zero-or-hole {level=1 kind=context}
Hãy viết `0` hoặc `NA` cho mỗi ô.

1. Bạn đã nhìn vào tổ và không thấy quả trứng nào.
2. Mưa đã làm nhoè số trứng ghi trên giấy.
3. Một cây chết vào ngày 5. Cột này là "chiều cao vào ngày 9".
4. Một bẫy đèn chạy suốt đêm và không bắt được con bướm đêm nào.
5. Pin của bẫy đèn đã hết.

Một trong năm ô cần một lời giải thích đặt cạnh bảng. Ô nào, và vì sao?
:::

::: exercise exr:f6-07-the-word-nan {level=1 kind=context}
Bạn lấy chương trình có bốn ô trong @sec:the-empty-cell-of-a-table và đổi văn bản `"NA"` thành `"NaN"`. `ParseFloat` chấp nhận từ này: nó là viết tắt của "not a number", không phải là số, và hàm cho một giá trị mà không có lỗi [@gostrconv2026]. Mọi tổng có giá trị này lại là NaN.

1. Hãy dự đoán hai dòng cuối của kết quả.
2. Quy tắc nào của một chương trình làm sạch sẽ bắt được một ô như vậy?
:::

::: exercise exr:f6-07-close-the-account {level=1 kind=computation}
Một chương trình đọc một tệp 1 201 dòng, trong đó có một dòng tiêu đề. Nó nói "1 164 hàng được giữ" và in ra 35 ghi chú. Bạn nên làm gì trước khi dùng kết quả?
:::

::: exercise exr:f6-07-size-of-a-table {level=1 kind=estimation}
Tệp chim cánh cụt có 53 098 chữ cái trong 345 dòng. Một dòng có khoảng bao nhiêu chữ cái? Một nghiên cứu dự định làm một bảng cùng loại với một triệu hàng. Tệp sẽ lớn bao nhiêu megabyte, nếu một chữ cái chiếm một byte?
:::

::: exercise exr:f6-07-make-it-tidy {level=1 kind=data}
Một lớp học đếm chim ở hai cái ao, buổi sáng (m) và buổi tối (e). Ở đây `ducks` là vịt và `coots` là sâm cầm:

| pond | ducks m | ducks e | coots m | coots e |
| --- | --- | --- | --- | --- |
| North | 12 | 7 | 3 | 5 |
| South | 0 | 4 | NA | 2 |

Hãy viết dòng tiêu đề của bảng gọn và các hàng của nó. Có bao nhiêu hàng, và làm sao bạn biết con số ấy trước khi viết chúng ra?
:::

::: exercise exr:f6-07-zero-by-species {level=2 kind=computation}
Trong 152 hàng của chim Adélie có một hàng không có khối lượng, và trong 124 hàng của chim Gentoo có một hàng không có khối lượng. Khi bỏ các lỗ hổng, trung bình là 3 700,66 g cho 151 con và 5 076,02 g cho 123 con. Mỗi trung bình trở thành bao nhiêu khi NA được tính là 0? Vì sao trung bình của chim Gentoo mất nhiều hơn?
:::

::: exercise exr:f6-07-mean-of-means {level=2 kind=computation}
Một đồng nghiệp muốn biết khối lượng trung bình của cả 342 con chim. Người ấy cộng ba số trung bình 3 700,7 g, 3 733,1 g và 5 076,0 g rồi chia cho 3.

1. Người ấy được bao nhiêu?
2. Trung bình của tất cả các con chim là 4 201,8 g. Bước nào đã sai? Hãy tìm giá trị đúng từ ba số trung bình và số con chim, 151, 68 và 123.
:::

::: exercise exr:f6-07-the-empty-copy {level=2 kind=context}
Một bạn học sinh viết hàm này để đếm số hàng của một bảng, và đã sao chép bảng trước đó.

```go file=examples/F6/c07erase/main.go region=count
// countRows says how many rows a table has.
func countRows(name string) (int, error) {
    file, err := os.Create(name)
    if err != nil {
        return 0, err
    }
    defer file.Close()
    rows, err := csv.NewReader(file).ReadAll()
    return len(rows), err
}
```

`copy.csv` có 345 dòng trước khi chạy. Chương trình in `0 rows` và không báo lỗi nào. Sau khi chạy, tệp `copy.csv` có 0 dòng. Hãy tìm cái từ đã gây ra việc này. Bài toán này nói gì về tệp gốc?
:::

::: exercise exr:f6-07-faults-that-pass {level=2 kind=data}
Đây là lần chạy đầu tiên của bài thực hành trong @sec:penguins-in-three-groups, trên bảng tám con chim bịa ra:

```text file=examples/F6/c07penguins/session.txt region=messy
$ go run . messy.csv
line 4: left out, species is "Adelie penguin (Pygoscelis adeliae)"
line 6: left out, flipper length is "217,5"
6 kept, 2 left out
Adelie     20625.0 g
Chinstrap      0.0 g
Gentoo         NaN g
```

1. Chương trình đã bắt được những lỗi nào, và những lỗi nào đi lọt?
2. Vì sao trung bình của chim quai mũ là `0.0`?
3. Hãy viết quy tắc 5 thành một `if` cho khối lượng cơ thể, sao cho nó bắt được cả `NaN`. Lỗi nào vẫn còn đó?
:::

::: exercise exr:f6-07-species-and-sex {level=2 kind=data}
Hãy đổi chương trình để nó chia các con chim theo loài và giới tính. Con chim nào có giới tính là NA thì đứng ngoài các nhóm.

1. Bạn có thể dùng gì làm tên của một nhóm trong *map*?
2. Lần chạy cho bảng dưới đây. Nó có bao nhiêu con chim, và những con khác ở đâu?
3. Ở loài nào chênh lệch giữa hai giới nhỏ nhất?

```text file=examples/F6/c07sol3/session.txt region=run
$ go run . penguins-raw.csv
Adelie FEMALE      73  3368.8 g
Adelie MALE        73  4043.5 g
Chinstrap FEMALE   34  3527.2 g
Chinstrap MALE     34  3939.0 g
Gentoo FEMALE      58  4679.7 g
Gentoo MALE        61  5484.8 g
```
:::

::: exercise exr:f6-07-sorting-dates {level=2 kind=context}
Ngày có quả trứng đầu tiên được viết là `2007-11-09`. Go so sánh các văn bản từng chữ một từ bên trái, nên `"2007-11-09" < "2007-11-16"` là đúng.

1. Hãy xếp các ngày này theo cách so sánh văn bản: `9/11/2007`, `16/11/2007`, `1/12/2009`. Thứ tự ấy có phải là thứ tự của các ngày không?
2. Vì sao dạng năm, tháng, ngày, với hai chữ số cho tháng và cho ngày, lại xếp đúng?
:::

::: exercise exr:f6-07-large-sample {level=2 kind=context}
Một báo cáo viết: "Chúng tôi đo 400 cây con. Ở 60 cây, cảm biến không cho số đọc, và chúng tôi đã loại các cây ấy. Với 340 cây còn lại, việc này không thể ảnh hưởng đến số trung bình." Hãy đánh giá lời khẳng định đó. Nêu một lí do làm mất số đọc khiến nó đúng và một lí do khiến nó sai.
:::

::: exercise exr:f6-07-count-the-holes {level=3 kind=context}
Hãy viết một chương trình in ra, với mỗi cột của bảng chim cánh cụt gốc, có bao nhiêu ô là NA, và bỏ qua những cột không có lỗ hổng. So các số đếm của bạn với @fig:f6-07-missing-map. Cột nào có nhiều nhất, và đó có phải là một lỗi của bảng không?
:::

::: exercise exr:f6-07-your-own-table {level=3 kind=data}
Hãy chọn một thứ ở nhà mà bạn đo được 20 lần trong một tuần, chẳng hạn chiều dài lá của hai cây hoặc số chim ở một máng ăn. Trước khi bắt đầu, viết dòng tiêu đề của một bảng gọn, mã cho giá trị khuyết, và một README năm dòng. Sau đó điền bảng, và để chương trình của chương này, đã sửa cho các cột của bạn, in trung bình của mỗi nhóm cùng danh sách các quyết định. Đừng dùng tên người, dữ liệu sức khoẻ hay nơi ở của ai.
:::
