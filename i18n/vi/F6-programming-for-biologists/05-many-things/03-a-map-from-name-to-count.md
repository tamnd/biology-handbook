---
title: Map đi từ tên tới số đếm
source: content/F6-programming-for-biologists/05-many-things/03-a-map-from-name-to-count.md
source_hash: "fd682f1e"
translator: agent:f6-ch05
reviewed_by: ""
---

Buổi sáng bên cửa sổ vẫn tiếp tục, và danh sách nay có tám con chim. Mỗi loại bao nhiêu con? Trên giấy, bạn sẽ kẻ hai cột, viết mỗi tên mới một lần ở bên trái, và gạch một nét ở bên phải mỗi khi loài chim ấy đến. Trước hết hãy làm bằng tay. Danh sách, một ví dụ tưởng tượng, là: chim sẻ, cu gáy, chim sẻ, cò ngàng lớn, chim sẻ, chào mào (*Pycnonotus jocosus*), cu gáy, chim sẻ. Bạn sẽ có bốn nét cho chim sẻ, hai nét cho cu gáy, và một nét cho mỗi loài còn lại. Vậy là tám nét cho tám con chim.

Chương trình giữ được tấm thẻ này.

::: definition def:f6-05-map (Map)
Một **map khoá và giá trị**, gọi tắt là *map*, là một tấm thẻ có hai cột. Bạn đưa cho nó một khoá, chẳng hạn một cái tên, và nó đưa lại giá trị đứng cạnh khoá ấy. Mỗi khoá chỉ có mặt một lần.
:::

Đây là bảng đếm. Slice `birds` giữ tám cái tên, và @fig:f6-05-tally cho thấy tấm thẻ dài ra như thế nào.

```go file=examples/F6/c05tally/main.go region=tally
counts := map[string]int{}
for _, name := range birds {
    counts[name]++
}
names := []string{}
for name := range counts {
    names = append(names, name)
}
slices.Sort(names)
for _, name := range names {
    fmt.Println(counts[name], name)
}
```

```text file=examples/F6/c05tally/session.txt region=run
$ go run .
1 great egret
1 red-whiskered bulbul
2 spotted dove
4 tree sparrow
```

Kiểu `map[string]int` nói rằng: khoá là chữ, còn giá trị là số nguyên. Tấm thẻ lúc đầu còn trống, và vòng lặp thứ nhất gạch các nét. `counts[name]++` tìm hàng của cái tên này rồi cộng 1. Khi cái tên chưa có trên thẻ, map đưa ra số 0 cho nó, và hàng ấy xuất hiện với giá trị 1.

::: figure fig:f6-05-tally {fig=f6-05-tally width=1 alt="Tám con chim đứng thành hàng: chim sẻ, cu gáy, chim sẻ, cò ngàng, chim sẻ, chào mào, cu gáy, chim sẻ. Bên dưới là ba trạng thái của một tấm thẻ. Sau 1 con: tree sparrow 1. Sau 4 con: tree sparrow 2, spotted dove 1, great egret 1. Sau 8 con: 4, 2, 1, và một hàng mới, red-whiskered bulbul 1."}
Hàng chim đi qua một lần, và tấm thẻ dài ra. Tên mới được một hàng mới, tên cũ được thêm một nét. Các tên trên thẻ là chữ của chương trình: tree sparrow là chim sẻ, spotted dove là cu gáy, great egret là cò ngàng lớn, red-whiskered bulbul là chào mào.
:::

Vì sao chương trình không đi dọc theo map và in từng hàng? Làm thế cũng được, với `for name, count := range counts`. Nhưng thứ tự các hàng trong một map không cố định. Bản đặc tả của Go nói rằng nó có thể khác nhau từ lượt đi này sang lượt đi khác [@gospec2026]. Vậy nên chương trình gom các tên vào một slice, sắp xếp slice bằng `slices.Sort`, rồi đi dọc theo slice ấy. Bộ công cụ `slices` có sẵn trong Go. Bạn ghi tên nó ở các dòng `import`, cạnh `fmt`.

## Không thấy, hay chưa bao giờ tìm?

Bây giờ hãy hỏi tấm thẻ về một loài chim không có trên đó. Một người đi thực địa có danh sách hai loài cần tìm trên một cánh đồng lúa: chim sẻ và cò ruồi (*Bubulcus ibis*). Người ấy thấy bốn con chim sẻ, không thấy con cò ruồi nào, và ghi một số 0, đúng như nên làm. Không ai hỏi người ấy về cò ngàng lớn.

```go file=examples/F6/c05missing/main.go region=missing
counts := map[string]int{"tree sparrow": 4, "cattle egret": 0}
n, ok := counts["cattle egret"]
fmt.Println("cattle egret", n, ok)
n, ok = counts["great egret"]
fmt.Println("great egret ", n, ok)
```

```text file=examples/F6/c05missing/session.txt region=run
$ go run .
cattle egret 0 true
great egret  0 false
```

Cả hai số đếm đều in ra 0. Nhưng hai số 0 ấy là hai sự thật khác nhau về cánh đồng. Số thứ nhất nói: có người đã tìm cò ruồi và không có con nào. Số thứ hai nói: tấm thẻ này không có hàng nào cho cò ngàng lớn. Có thể nó đang đứng ngay giữa đồng.

Kết quả thứ hai có mặt là vì vậy: một `bool` cho biết cái tên có hàng hay không. Theo thói quen, người ta gọi nó là `ok`. Nếu chỉ hỏi một thứ, bạn nhận số 0 mà không có lời cảnh báo nào. Trong sinh học, sự vắng mặt là một phát hiện, và nó cần có người đã đi tìm. Vậy hãy hỏi kèm `ok` mỗi khi một số 0 có ý nghĩa.

## Một loài, hai khoá

Map so các tên từng chữ cái một. Với ta, "Tree sparrow" và "tree sparrow" là một loài chim. Với map, chúng là hai hàng, và một tấm thẻ có cả hai sẽ nói rằng có hai loài. Một cái tên có dấu cách ở cuối là tên thứ ba. Cách sửa là cộng hàng sai vào hàng đúng rồi bỏ hàng sai đi bằng `delete`:

```go file=examples/F6/c05merge/main.go region=merge
counts["tree sparrow"] += counts["Tree sparrow"]
delete(counts, "Tree sparrow")
```

Với bốn và hai con chim sẻ dưới hai cái tên, `fmt.Println(counts)` đã in `map[Tree sparrow:2 tree sparrow:4]` trước khi sửa và `map[tree sparrow:6]` sau khi sửa. Tổng của mọi số đếm là một phép kiểm tra tốt cho mỗi lần sửa như thế: nó không được thay đổi.

::: check chk:f6-05-two-zeros
Một đồng nghiệp viết: "Chương trình in ra 0 cho cò ngàng lớn, vậy công viên của chúng ta không có cò ngàng lớn." Bạn sẽ xin xem dòng nào của chương trình?
:::
