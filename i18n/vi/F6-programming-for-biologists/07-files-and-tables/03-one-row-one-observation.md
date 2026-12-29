---
title: Mỗi quan sát một hàng
source: content/F6-programming-for-biologists/07-files-and-tables/03-one-row-one-observation.md
source_hash: "7d5de53d"
translator: agent:f6-ch07
reviewed_by: ""
---

Ba cây đậu con đứng trên bậu cửa sổ. Bạn đo từng cây vào ngày 3, ngày 6 và ngày 9, và ghi chiều cao vào một bảng theo thứ tự chúng đến: mỗi cây một hàng, mỗi ngày một cột. Cây B bị một con ốc sên ăn mất ngọn, nên ô cuối của nó để trống. Chiều cao tính bằng milimét, và đây là một ví dụ với những con số bịa ra:

| plant | 3 | 6 | 9 |
| --- | --- | --- | --- |
| A | 12 | 31 | 58 |
| B | 9 | 27 | |
| C | 14 | 35 | 66 |

Trong tệp `wide.csv`, hàng của cây B là `B,9,27,` và sau dấu phẩy cuối cùng không có gì. Tên cột `plant` nghĩa là cây.

Người ta liếc qua là đọc được bảng này. Bây giờ hãy hỏi nó ba câu. Chiều cao trung bình vào ngày 6 là bao nhiêu? Mỗi ngày một cây cao thêm bao nhiêu? Những số đo nào trên 30 mm? Với câu thứ nhất, chương trình đi dọc một cột. Với câu thứ hai, nó cần các số 3, 6 và 9, mà chúng lại đứng ở dòng tiêu đề, chỗ của những cái tên. Với câu thứ ba, nó phải đi qua mọi cột. Mỗi câu hỏi cần một chương trình riêng, và ở thí nghiệm sau, khi có thêm ngày 12, tất cả đều hỏng.

## Cho mỗi số đo một hàng riêng

Các chiều cao là những ô chứa cùng một loại số. Cái làm cho chúng khác nhau là cây và ngày. Vậy hãy viết cả hai bên cạnh mỗi chiều cao. @fig:f6-07-seedlings cho thấy cùng những cây ấy ở cả hai dạng.

::: figure fig:f6-07-seedlings {fig=f6-07-seedlings width=1 alt="Ba cây đậu con A, B và C đứng trong chậu, cây B mất ngọn. Một bảng rộng giữ chiều cao của chúng vào các ngày 3, 6 và 9, với một ô trống của cây B. Một mũi tên dẫn tới một bảng dài có chín hàng gồm cây, ngày và chiều cao, từ A 3 12 đến C 9 66."}
Một bảng, hai dạng. Mỗi ô của bảng rộng trở thành một hàng của bảng dài, với cây và ngày của nó đứng bên cạnh: `plant` là cây, `day` là ngày, `height` là chiều cao. Ba chiều cao của cây A được đánh dấu ở cả hai bảng. Một ví dụ với những con số bịa ra.
:::

Bảng bên phải có một cái tên.

::: definition def:f6-07-tidy-table (Bảng gọn) {lean="none: a term of data handling, not a statement of mathematics"}
Trong một **bảng gọn**, mỗi cột là một biến, mỗi hàng là một quan sát, và mỗi ô giữ một giá trị.
:::

Tên gọi này đến từ một bài báo của Hadley Wickham, bài báo còn thêm rằng mỗi loại đối tượng mà bạn quan sát có một bảng riêng [@wickham2014]. Biến ở đây là một thứ mà bạn đã đo hoặc ghi lại: cây, ngày, chiều cao. Một quan sát là một lần nhìn: cây B vào ngày 6.

Cái gì được tính là một quan sát thì tuỳ nghiên cứu. Trong bảng chim cánh cụt, một hàng là một con trưởng thành ở một tổ trong một mùa. Các tổ của năm 2007 và các tổ của năm 2009 đứng trong cùng những cột ấy, và mùa là một ô chứ không phải tên của một cột. Vậy bảng này gần như đã gọn. Có một ô phá quy tắc: `Adelie Penguin (Pygoscelis adeliae)` giữ chung một tên thường gọi và một tên khoa học.

## Chương trình xoay bảng

Để xoay bảng bằng tay, bạn đặt ngón tay lên cây A và đi dọc hàng của nó, viết một dòng cho mỗi ô. Rồi bạn sang cây B. Một chuyến đi nằm trong một chuyến đi là một vòng lặp nằm trong một vòng lặp:

```go file=examples/F6/c07long/main.go region=long
// long gives one row for each plant and each day.
func long(rows [][]string) [][]string {
    days := rows[0][1:] // the header holds data: the days
    result := [][]string{{"plant", "day", "height_mm"}}
    for _, row := range rows[1:] {
        for i, height := range row[1:] {
            one := []string{row[0], days[i], height}
            result = append(result, one)
        }
    }
    return result
}
```

Vòng lặp ngoài lấy một cây. Vòng lặp trong lấy các ô của cây đó, và `i` là chỗ của ô, nên `days[i]` là ngày ứng với nó. Dòng tiêu đề giữ các ngày, và `rows[0][1:]` là dòng tiêu đề bỏ đi cái tên đầu.

```text file=examples/F6/c07long/session.txt region=run
$ go run .
plant,day,height_mm
A,3,12
A,6,31
A,9,58
B,3,9
B,6,27
B,9,
C,3,14
C,6,35
C,9,66
```

Không kể dòng tiêu đề, chương trình tạo ra chín hàng cho chín ô, và phải như thế: ba cây nhân ba ngày.

Giờ đây câu hỏi thứ nhất và câu hỏi thứ ba mỗi câu chỉ cần một vòng lặp với một `if`. Ngày 12 thêm ba hàng và không làm hỏng gì.

::: check chk:f6-07-tidy-or-not
Một bảng đếm chim có các cột `site` (địa điểm), `sparrows` (chim sẻ), `pigeons` (bồ câu) và `magpies` (ác là), và mỗi số là một lần đếm. Bảng có gọn không khi câu hỏi là "mỗi địa điểm có bao nhiêu chim của từng loại"? Bảng dài sẽ có những cột nào?
:::

Dạng rộng không sai. Nó ngắn và tiện để gõ. Hãy gõ theo dạng nào giúp bạn khỏi nhầm, rồi để một chương trình xoay nó, và giữ cả hai tệp.

Hãy nhìn lại hàng `B,9,` trong kết quả một lần nữa. Ô cuối của nó trống, và chương trình mang nó theo mà không hỏi gì. Một phép tính trung bình nên làm gì với nó? Không milimét sẽ là một cây chưa từng nhú lên.
