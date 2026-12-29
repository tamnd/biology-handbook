---
title: Một bức hình làm bằng từ ngữ
source: content/F6-programming-for-biologists/10-pictures-of-data/02-a-picture-made-of-words.md
source_hash: "e24f9f06"
translator: agent:f6-ch10
reviewed_by: ""
---

Sau một ngày ở chỗ ấm, ba khuẩn lạc đã mọc trên lớp thạch của một đĩa petri. Bạn có thể chụp ảnh. Bạn cũng có thể nói thành lời điều mình thấy: chiếc đĩa là một hình tròn rộng 90 mm, có ba đốm nâu, ở đây, ở kia và ở kia nữa. Nếu bạn nói đủ chính xác, một máy tính có thể vẽ nó.

Có một ngôn ngữ cho việc đó. Nó tên là SVG, từ mấy chữ tiếng Anh "scalable vector graphics" (đồ hoạ vector co giãn được), và trình duyệt web nào cũng đọc được. Đây là chiếc đĩa, viết bằng tay (một ví dụ với các con số bịa ra):

```text file=examples/F6/c10dish/session.txt region=by-hand
$ cat by-hand.svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
<circle cx="50" cy="50" r="45" fill="#EEF2F7" stroke="black"/>
<circle cx="32" cy="35" r="6" fill="#B45309"/>
<circle cx="64" cy="28" r="3" fill="#B45309"/>
<circle cx="58" cy="66" r="9" fill="#B45309"/>
</svg>
```

Bốn con số của `viewBox` nói rằng tờ giấy bắt đầu ở 0 và 0, rộng 100 đơn vị và cao 100 đơn vị. Ở đây một đơn vị thay cho một milimét. `cx` và `cy` cho tâm, còn `r` cho bán kính. `fill` là màu bên trong, và `stroke` là màu của đường viền.

Có một quy tắc khác với điều bạn học ở trường. Điểm 0 và 0 là góc *trên* bên trái. `x` tăng về bên phải, còn `y` tăng *xuống dưới* [@mdnsvg2026]. Vì vậy `cy` càng lớn thì hình càng nằm thấp trên trang.

Bây giờ bạn hãy làm máy, và vẽ bốn hình tròn lên giấy kẻ ô. Nhìn từ giữa đĩa, khuẩn lạc lớn nhất nằm ở phía nào? Hãy so bản vẽ của bạn với trạm 2 trong @fig:f6-10-chapter-map.

::: definition def:f6-10-vector-graphic (Đồ hoạ vector) {lean="none: a term of file formats, not a statement of mathematics"}
**Đồ hoạ vector** là một bức hình được giữ dưới dạng một danh sách các hình, mỗi hình có chỗ, kích thước và màu của nó. Chương trình hiển thị sẽ vẽ lại các hình ấy cho mỗi cỡ, nên một đường nét vẫn sắc khi bạn phóng to.
:::

Ba khuẩn lạc thì viết tay cũng nhanh. Với ba trăm khuẩn lạc ta cần một vòng lặp, và muốn có vòng lặp thì các khuẩn lạc phải nằm trong một *slice*:

```go file=examples/F6/c10dish/main.go region=draw-dish
type colony struct {
    x, y, r float64 // the centre and the radius in mm
}

func drawDish(w io.Writer, colonies []colony) {
    fmt.Fprintln(w, `<svg xmlns="http://www.w3.org/2000/svg"`,
        `viewBox="0 0 100 100">`)
    fmt.Fprintln(w, `<circle cx="50" cy="50" r="45"`,
        `fill="#EEF2F7" stroke="black"/>`)
    for _, c := range colonies {
        fmt.Fprintf(w, `<circle cx="%g" cy="%g"`, c.x, c.y)
        fmt.Fprintf(w, ` r="%g" fill="#B45309"/>`+"\n", c.r)
    }
    fmt.Fprintln(w, `</svg>`)
}
```

Ở đây có ba điều mới.

- `fmt.Fprintln` và `fmt.Fprintf` làm giống `Println` và `Printf`, nhưng trước hết chúng nhận nơi mà văn bản sẽ đi tới, ở đây là `w`.
- Kiểu của `w` là `io.Writer`. Nó có nghĩa: bất cứ thứ gì nhận được văn bản. Một tệp là một thứ như vậy, và cửa sổ dòng lệnh cũng thế.
- Văn bản giữa hai dấu nháy ngược được giữ nguyên như nó vốn có, cùng mọi dấu ngoặc kép bên trong. Kí hiệu `%g` viết một số mà không dùng thừa chữ số nào: `6` chứ không phải `6.000000`.

Trong `func main`, bạn tạo tệp bằng `os.Create("dish.svg")`, gọi `drawDish(file, ...)` với ba khuẩn lạc, rồi đóng tệp như ở Chương 7. Sau đó bạn mở `dish.svg` trong trình duyệt. Lệnh `cmp` so hai tệp với nhau từng chữ một, và ở đây nó in `the same text`, nghĩa là cùng một văn bản:

```text file=examples/F6/c10dish/session.txt region=run
$ go run .
$ cmp by-hand.svg dish.svg && echo the same text
the same text
```

::: pitfall pit:f6-10-empty-picture
Bạn mở tệp và thấy một trang trống. Trình duyệt không báo gì, vì nó bỏ qua những gì nó không đọc được. Hai lí do hay gặp nhất: một dòng của bạn thiếu dấu ngoặc kép hoặc dấu `/>`, hoặc các hình nằm ngoài `viewBox`. Hãy mở tệp SVG bằng trình soạn thảo văn bản và đọc nó.
:::

Bây giờ hãy đổi một dòng. Viết `viewBox="0 0 200 200"` thay cho `0 0 100 100`, và dự đoán bức hình trước khi nhìn. Các hình tròn giữ nguyên con số, nhưng tờ giấy rộng gấp đôi và cao gấp đôi. Vì vậy chiếc đĩa chỉ chiếm một phần tư ở góc trên bên trái.

::: check chk:f6-10-fourth-colony
Điểm thấp nhất của đĩa ở `x` 50 và `y` 95. Một khuẩn lạc thứ tư có bán kính 4 mm mọc ở đó, và tâm của nó nằm cao hơn điểm thấp nhất này 10 mm. Hãy viết dòng SVG của nó.
:::
