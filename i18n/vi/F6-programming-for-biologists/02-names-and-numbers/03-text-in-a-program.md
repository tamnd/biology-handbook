---
title: Văn bản trong chương trình
source: content/F6-programming-for-biologists/02-names-and-numbers/03-text-in-a-program.md
source_hash: "b9852c5f"
translator: agent:f6-ch02
reviewed_by: ""
---

Trên đảo Torgersen, một ống máu được cất vào tủ đông. Trên nắp có dòng chữ viết bằng bút chì: N1A2. Mã số ấy có ngữ pháp riêng: tổ 1, chim trưởng thành 2. Nửa năm sau, có người ngồi trong một phòng thí nghiệm ấm áp gõ mã số vào một danh sách. Thứ duy nhất nối ống máu với con chim là bốn kí tự.

Trong chương trình, một đoạn văn bản đứng giữa hai dấu ngoặc kép và có kiểu `string`. Hai dấu ấy cho biết văn bản bắt đầu và kết thúc ở đâu, và chúng không thuộc về văn bản.

Bạn làm được gì với văn bản? Bạn có thể ghép hai đoạn bằng `+`. Bạn có thể hỏi độ dài của nó bằng `len`. Bạn có thể hỏi hai đoạn có giống nhau không bằng `==`, tức hai dấu bằng, và câu trả lời là một `bool`. Hãy nghĩ kĩ từng dòng trước khi đọc kết quả:

```go file=examples/F6/c02label/main.go region=program
func main() {
    nest := "N1"
    adult := "A2"
    code := nest + adult
    fmt.Println(code, len(code))
    name := "Adélie"
    fmt.Println(name, len(name))
    typed := "N1A2 "
    fmt.Println(code, typed, code == typed)
    fmt.Printf("%q %q\n", code, typed)
}
```

```text file=examples/F6/c02label/session.txt region=run
$ go run .
N1A2 4
Adélie 7
N1A2 N1A2  false
"N1A2" "N1A2 "
```

Dòng 1 đúng như bạn chờ đợi. `"N1" + "A2"` cho `N1A2`, có 4 kí tự. Dấu `+` dán hai đoạn lại và không thêm gì vào giữa. Muốn có một dấu cách, bạn phải dán thêm một dấu cách.

Dòng 2 thì lạ. Hãy đếm các chữ cái của Adélie: sáu chữ. Máy nói 7.

Dòng 3 còn tệ hơn. Hai mã số trông giống nhau mà không giống nhau. Máy nói `false`.

## Bảy cho sáu chữ cái

Máy giữ văn bản dưới dạng những con số nhỏ, và `len` đếm các con số nhỏ ấy chứ không đếm chữ cái. Mỗi con số chiếm một byte, tức một mẩu bộ nhớ chứa được một số từ 0 đến 255. Chữ cái tiếng Anh không dấu chiếm một byte mỗi chữ. Chữ có dấu chiếm hai byte, và phần lớn các chữ tiếng Việt mang hai dấu chiếm ba byte. @fig:f6-02-letters bày cái tên ấy ra.

::: figure fig:f6-02-letters {fig=f6-02-letters width=0.92 alt="Sáu chữ cái của Adélie, dưới mỗi chữ là một hộp chứa con số của nó. Dưới chữ é có hai hộp, 195 và 169."}
Sáu chữ cái, bảy byte. Chữ é chiếm hai byte nên `len` cho 7. Với các chữ A, C, G và T, mỗi chữ là một byte.
:::

Với DNA, bạn không mất gì: `len("ATGACC")` là 6. Với tên người, tên đất và tên loài, `len` không phải là số chữ cái.

## Dấu cách mà bạn không nhìn thấy

Dòng thứ ba của kết quả chứa một lỗi hay gặp hơn. Có người đã gõ một dấu cách sau mã số. Với máy, đó là một kí tự như mọi kí tự khác, nên `"N1A2"` và `"N1A2 "` là hai đoạn văn bản khác nhau. Một chương trình tìm N1A2 trong danh sách của tủ đông sẽ không thấy ống này, và nó báo như thế với giọng hoàn toàn chắc chắn.

Dòng cuối của chương trình là cách chữa cho mắt bạn. `%q` in một đoạn văn bản kèm dấu ngoặc kép, và dấu cách hiện ra ở đó, giữa số 2 và dấu ngoặc. Khi một chương trình nói rằng hai thứ giống nhau lại khác nhau, trước hết hãy in cả hai bằng `%q`.

## In vào các chỗ trống

`fmt.Printf` là một dụng cụ mới trong bộ công cụ `fmt`. Đoạn văn bản đầu tiên của nó là một tờ mẫu có chỗ trống, như một chiếc nhãn chờ điền, và mỗi chỗ trống bắt đầu bằng dấu phần trăm [@gofmtpkg2026]. Các giá trị theo sau, đúng thứ tự ấy. Đây là trọn con chim:

```go file=examples/F6/c02record/main.go region=program
func main() {
    code := "N1A2"
    flipperMillimetres := 186
    beakMillimetres := 39.5
    clutchComplete := true
    fmt.Printf("%T %T\n", code, flipperMillimetres)
    fmt.Printf("%T %T\n", beakMillimetres, clutchComplete)
    fmt.Printf("%s: flipper %d mm, beak %.1f mm\n",
        code, flipperMillimetres, beakMillimetres)
    fmt.Printf("clutch complete: %v\n", clutchComplete)
}
```

```text file=examples/F6/c02record/session.txt region=run
$ go run .
string int
float64 bool
N1A2: flipper 186 mm, beak 39.5 mm
clutch complete: true
```

| Chỗ trống | Nhận | In ra |
| --- | --- | --- |
| `%d` | một `int` | số nguyên |
| `%f` | một `float64` | sáu chữ số thập phân |
| `%.1f` | một `float64` | một chữ số thập phân, đã làm tròn |
| `%s` | một `string` | văn bản |
| `%q` | một `string` | văn bản trong dấu ngoặc kép |
| `%v` | giá trị bất kì | giá trị ở dạng thường dùng |
| `%T` | giá trị bất kì | kiểu của giá trị |

Hai kí tự `\n` kết thúc dòng. `Println` làm việc này thay bạn, còn `Printf` thì không. Một lời gọi có thể viết thành hai dòng nếu dòng đầu kết thúc bằng dấu phẩy.

Trong hai dòng đầu của kết quả, `%T` cho bạn biết máy đã cho mỗi chiếc hộp kiểu gì. Bây giờ hãy nhìn dòng thứ ba. Thước kẹp của nghiên cứu chỉ cho được một chữ số thập phân [@gorman2014]. `%.6f` sẽ in ra `39.500000`, mà chưa ai đo một chiếc mỏ tới một phần triệu mm. Bạn là người chọn số chữ số, và bạn không nên in nhiều hơn những gì đã đo.

**Đổi một dòng.** Đổi `%.1f` thành `%.0f`. Chiếc mỏ dài \qty{39.5}{mm}. Bạn chờ số nguyên nào? Hãy chạy, rồi làm lại với một chiếc mỏ dài \qty{38.5}{mm}. Ở đây một nửa được làm tròn về số chẵn gần nhất, và ít người đoán ra điều đó.

::: check chk:f6-02-glue
`fmt.Println("3800" + "150")` in ra gì, và `fmt.Println(3800 + 150)` in ra gì?
:::

::: check chk:f6-02-find-the-tube
Một danh sách 90 ống có mã số `n1a2`, và một chương trình tìm `"N1A2"` báo rằng không có ống nào như thế. Hãy nêu hai chỗ khác nhau có thể sai ở mã số trong danh sách. Bạn sẽ tìm từng chỗ sai bằng cách nào?
:::
