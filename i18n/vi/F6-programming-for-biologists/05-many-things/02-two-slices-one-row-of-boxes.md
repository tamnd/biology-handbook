---
title: Hai slice, một hàng ô
source: content/F6-programming-for-biologists/05-many-things/02-two-slices-one-row-of-boxes.md
source_hash: "9fee446d"
translator: agent:f6-ch05
reviewed_by: ""
---

Một cuốn sổ thực địa có bốn khối lượng chim cánh cụt, và một số bị sai. Ai đó đã gõ 32500 thay vì 3250, thừa một số 0. Một con chim cánh cụt nặng \qty{32.5}{kg} thì thật lạ: chim cánh cụt Gentoo, loài nặng nhất trong bảng này, nặng khoảng \qty{5}{kg}.

Bạn đã biết quy tắc từ Tập F4: bản ghi gốc giữ nguyên, và bạn sửa trên một bản sao. Vậy bạn viết một dòng trông như đang tạo bản sao.

```go file=examples/F6/c05shared/main.go region=shared
raw := []float64{3750, 3800, 32500, 3450}
clean := raw
clean[2] = 3250
fmt.Println("raw:  ", raw)
fmt.Println("clean:", clean)
```

Hãy dừng ở đây và đoán cả hai dòng kết quả.

```text file=examples/F6/c05shared/session.txt region=run
$ go run .
raw:   [3750 3800 3250 3450]
clean: [3750 3800 3250 3450]
```

Giá trị sai đã biến mất khỏi cả hai. Bản ghi của bạn không còn cho thấy từng có một lỗi, và chương trình đã chạy mà không báo gì.

Chuyện gì đã xảy ra? Dòng `clean := raw` đã sao chép chiếc hộp nhỏ, thứ giữ chỗ của hàng ô. Bây giờ có hai chiếc hộp nhỏ, và cả hai cùng chỉ vào một hàng, như @fig:f6-05-one-row cho thấy. Bản đặc tả của Go nói đúng như vậy: các slice có thể dùng chung mảng nằm bên dưới chúng [@gospec2026].

::: figure fig:f6-05-one-row {fig=f6-05-one-row width=1 alt="(a) Chiếc hộp nhỏ raw chỉ vào một hàng bốn ô, 3750, 3800, 32500, 3450. (b) Hai chiếc hộp nhỏ raw và clean cùng chỉ vào hàng ấy. (c) Ô thứ ba bây giờ chứa 3250, và cả hai tên vẫn chỉ vào hàng ấy. (d) Hai hàng: raw chỉ vào hàng cũ có 32500, clean chỉ vào một hàng mới có 3250."}
(a) Bản ghi gốc. (b) Cái tên thứ hai cho cùng một hàng. (c) Việc sửa làm đổi hàng duy nhất đang có. (d) Với `make` và `copy` thì có hai hàng, và bản ghi gốc giữ lại lỗi của nó.
:::

## Bản sao thật

Một bản sao thật cần những ô mới. Công cụ `make` cho một hàng mới dài bao nhiêu tuỳ bạn chọn, chứa toàn số 0. Rồi công cụ `copy` đổ giá trị vào từng ô một: vào `clean`, lấy từ `raw`.

```go file=examples/F6/c05copied/main.go region=copied
clean := make([]float64, len(raw))
copy(clean, raw)
clean[2] = 3250
```

```text file=examples/F6/c05copied/session.txt region=run
$ go run .
raw:   [3750 3800 32500 3450]
clean: [3750 3800 3250 3450]
```

Bây giờ bản ghi gốc giữ đúng những gì đã được gõ, còn hàng `clean` có khối lượng đúng của con chim.

## Một đoạn của hàng

Bạn có thể lấy một đoạn của slice. Đây là số chim sẻ đếm được ở một cửa sổ trong bảy ngày của một tuần, một ví dụ với số liệu tưởng tượng. Thứ bảy số đếm là 0, vì người đếm ngủ dậy muộn. Con số đúng, do một người hàng xóm cho biết, là 8.

```go file=examples/F6/c05part/main.go region=part
week := []int{4, 7, 5, 9, 12, 0, 3}
weekend := week[5:7]
weekend[0] = 8
fmt.Println(week, len(weekend))
```

```text file=examples/F6/c05part/session.txt region=run
$ go run .
[4 7 5 9 12 8 3] 2
```

`week[5:7]` nghĩa là: từ ô số 5 tới ô số 7, không lấy ô sau cùng. Vậy nó có hai ô, 5 và 6. Lần này cũng không có giá trị nào được sao chép. Slice `weekend` là một chiếc hộp nhỏ thứ hai, chỉ vào khoảng giữa của cùng hàng ấy [@gerrandslices2011]. Ô 0 của nó là ô 5 của `week`. Vì thế số 0 trong `week` đã thành số 8. Ở đây, đó là điều ta muốn.

Vậy việc dùng chung không phải là khuyết điểm của ngôn ngữ. Nó nhanh, vì không phải sao chép gì. Nó chỉ là cái bẫy với người chưa biết. Hãy nhớ ba quy tắc:

- `a := b` với hai slice cho hai cái tên của một hàng.
- Một hàm nhận slice có thể đổi các ô của bên gọi. Hãy nói rõ điều đó trong chú thích của hàm, hoặc làm trên một bản sao.
- Sau `append`, hãy đặt kết quả trở lại dưới cùng cái tên: `birds = append(birds, name)`. Nếu phía sau hàng còn một ô trống, `append` dùng ô ấy. Nếu không, `append` chuyển sang một hàng mới dài hơn.

::: check chk:f6-05-shared-or-not
`first := []int{3, 1, 4}`, rồi `second := first`, rồi `second[0] = 7`. `first[0]` và `second[0]` giữ gì? Bây giờ hãy thay dòng thứ hai bằng một lệnh `make` và một lệnh `copy`, rồi trả lời lại.
:::

::: check chk:f6-05-part-by-numbers
Slice `days` giữ số đếm của 30 ngày, ngày 1 nằm ở ô 0. Hãy viết đoạn gồm các ngày 1 đến 7, và đoạn gồm các ngày 8 đến 14. Mỗi đoạn có bao nhiêu ô?
:::
