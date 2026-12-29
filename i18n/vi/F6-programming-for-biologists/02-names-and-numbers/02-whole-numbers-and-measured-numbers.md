---
title: Số nguyên và số đo
source: content/F6-programming-for-biologists/02-names-and-numbers/02-whole-numbers-and-measured-numbers.md
source_hash: "04d579aa"
translator: agent:f6-ch02
reviewed_by: ""
---

Đặt 20 hạt đậu xanh (*Vigna radiata*) lên giấy ướt trong một chiếc đĩa. Hai ngày sau, bạn hé nắp nhìn. Từ 17 hạt đã mọc ra những chiếc rễ trắng, còn ba hạt nằm yên như cũ. (Các số đếm trong mục này là một ví dụ với những con số đặt ra.)

Bây giờ bạn có hai việc. Các cây con được trồng vào chậu, mỗi chậu năm cây. Và cuốn sổ của bạn cần tỉ lệ hạt đã nảy mầm. Cả hai việc đều là phép chia. Hãy làm bằng tay trước.

| Câu hỏi | Trên giấy | Câu trả lời bạn cần |
| --- | --- | --- |
| Với 17 cây con, mỗi chậu năm cây, bạn trồng đầy được mấy chậu? | 17 chia cho 5 | 3 chậu đầy, và còn thừa 2 cây |
| Trong 20 hạt, tỉ lệ nảy mầm là bao nhiêu? | 17 chia cho 20 | 0,85 |

Không ai nói "3,4 chậu". Cũng không ai nói "0 phần số hạt, còn thừa 17". Bạn chọn loại phép chia theo câu hỏi mà không hề để ý. Còn máy thì phải được dặn.

## Chậu cây: phép chia có phần dư

Từ đây trở đi, ta chỉ in phần từ `func main() {` đến dấu ngoặc nhọn cuối cùng. Các dòng ở trên, `package main` và `import "fmt"`, vẫn như cũ, và tệp của bạn cần chúng.

```go file=examples/F6/c02pots/main.go region=program
func main() {
    seedlings := 17
    fullPots := seedlings / 5
    leftOver := seedlings % 5
    fmt.Println(fullPots, "full pots and", leftOver, "left over")
}
```

```text file=examples/F6/c02pots/session.txt region=run
$ go run .
3 full pots and 2 left over
```

Dấu nhân là `*`, và dấu chia là `/`. Giữa hai số nguyên, `/` cho biết số thứ hai nằm gọn trong số thứ nhất mấy lần, và bỏ phần dư đi. Dấu `%` cho chính phần dư ấy. Ở đây nó không dính dáng gì tới phần trăm. Hai dấu cộng lại thì không mất gì: 3 chậu mỗi chậu 5 cây, thêm 2 cây nữa, lại thành 17.

## Tỉ lệ: một chương trình nói dối lịch sự

Việc thứ hai trông y như việc thứ nhất, nên người mới học viết cùng một kiểu.

```go file=examples/F6/c02seeds/main.go region=program
func main() {
    sown := 20
    sprouted := 17
    share := sprouted / sown
    fmt.Println("share that sprouted:", share)
}
```

```text file=examples/F6/c02seeds/session.txt region=run
$ go run .
share that sprouted: 0
```

Số không! Chính mắt bạn đã thấy 17 chiếc rễ trắng. Chương trình đã chạy, không có thông báo nào, và câu trả lời thì sai. Số 20 nằm gọn trong 17 mấy lần? Không lần nào. Phần dư 17 bị bỏ đi mà không một lời báo. @fig:f6-02-two-divisions cho thấy cả hai câu trả lời.

::: figure fig:f6-02-two-divisions {fig=f6-02-two-divisions width=1 alt="Một chiếc đĩa có 20 hạt đậu, 17 hạt có rễ. Bên cạnh, hộp vuông 17 và 20 cho 0, còn hộp bo tròn 17.0 và 20.0 cho 0.85."}
Một chiếc đĩa, hai phép chia. Giữa hai số nguyên (hộp vuông), máy bỏ phần dư và cho 0. Giữa hai số dấu phẩy động (hộp bo tròn), nó cho 0,85.
:::

Đây là loại lỗi nguy hiểm nhất, vì không có gì trên màn hình cảnh báo bạn. Chỉ có những hạt đậu cảnh báo. Trong một bảng ghi 300 đĩa, một tỉ lệ bằng 0 sẽ bị coi là một túi hạt giống kém.

## Hộp nào cũng có kiểu

Dấu `/` đã làm đúng việc của nó. Chỉ có chiếc hộp là không hợp. Khi bạn viết `sown := 20`, máy tạo một chiếc hộp cho số nguyên, vì 20 được viết như một số nguyên. **Kiểu dữ liệu** cho biết một chiếc hộp chứa được những giá trị nào, và các dấu `+`, `-`, `*`, `/` làm gì với chúng. Bốn kiểu gánh phần lớn công việc của cuốn sách này:

| Kiểu | Chứa gì | Ví dụ ngoài thực địa |
| --- | --- | --- |
| `int` | số nguyên, có hoặc không có dấu trừ | 17 cây con |
| `float64` | số có phần thập phân | một chiếc mỏ dài \qty{39.5}{mm} |
| `string` | văn bản | mã số `N1A2` |
| `bool` | `true` (đúng) hoặc `false` (sai) | tổ đã đủ trứng |

Khi nằm trong máy, một số có phần thập phân là một **số dấu phẩy động**. Cái tên hơi lạ ấy có nghĩa là dấu phẩy di chuyển được: máy giữ một số lượng chữ số cố định và ghi thêm dấu phẩy nằm ở chỗ nào.

Kiểu đi theo cách bạn có được con số. Bạn *đếm* trứng, tế bào và hạt đậu, và giữa 17 với 18 không có gì cả. Bạn *đo* một chiếc mỏ, và giữa \qty{39.5}{mm} với \qty{39.6}{mm} luôn còn chỗ cho một dụng cụ tinh hơn. Vì vậy số đếm vào `int`, còn số đo vào `float64`. Tỉ lệ và trung bình không phải là số đếm, dù chúng được tính từ số đếm.

## Cách sửa

`float64(sown)` lấy số nguyên từ hộp `sown` và cho cùng giá trị ấy dưới dạng số dấu phẩy động. Bản thân chiếc hộp vẫn là `int`. Việc này gọi là chuyển kiểu.

```go file=examples/F6/c02share/main.go region=program
func main() {
    sown := 20
    sprouted := 17
    share := float64(sprouted) / float64(sown)
    fmt.Println("share that sprouted:", share)
}
```

```text file=examples/F6/c02share/session.txt region=run
$ go run .
share that sprouted: 0.85
```

Bây giờ câu trả lời là 0,85, và nó khớp với chiếc đĩa: phần lớn số hạt đã nảy mầm, nhưng không phải tất cả. Tỉ lệ không có đơn vị, và nó phải nằm giữa 0 và 1. Khi một chương trình đưa cho bạn một tỉ lệ, hãy hỏi ngay xem nó có thể là một tỉ lệ không.

Còn nếu bạn chỉ chuyển kiểu một trong hai số? Trình biên dịch không cho trộn các kiểu, và ở đây sự nghiêm khắc ấy là một điều tử tế.

```text file=examples/F6/c02share/session.txt region=mixed
$ go run .
# share
./main.go:8:11: invalid operation: float64(sprouted) / sown (mismatched types float64 and int)
```

"Mismatched types" nghĩa là hai bên của dấu không cùng kiểu.

::: pitfall pit:f6-02-type-from-writing (Dấu chấm quyết định)
`massGrams := 3800` tạo một `int`, còn `massGrams := 3800.0` tạo một `float64`. Khối lượng của chim cánh cụt là số đo, nên cách thứ hai mới đúng.
:::

Chuyển kiểu cũng có thể làm mất phần đuôi của một số. Khi `beakMillimetres` chứa 39,9 thì `int(beakMillimetres)` cho 39. Nó cắt chứ không làm tròn.

**Đổi một dòng.** Trong chương trình về các chậu cây, đổi `17` thành `20`. Hãy dự đoán cả hai con số trước khi chạy.

::: check chk:f6-02-which-type
Kiểu nào hợp với từng điều sau đây về một con cuốn chiếu: số chân của nó, chiều dài của nó tính bằng mm, ngày và nơi ghi trên nhãn, nó còn sống hay không lúc bạn tìm thấy?
:::

::: check chk:f6-02-mean-eggs
Ba tổ có 2, 1 và 2 quả trứng, nên `eggs` là 5 và `nests` là 3, cả hai đều có kiểu `int`. `eggs / nests` cho kết quả gì, và trên giấy trung bình là bao nhiêu? Hãy viết dòng cho trung bình đúng.
:::
