---
title: Tóm tắt
source: content/F6-programming-for-biologists/02-names-and-numbers/summary.md
source_hash: "fb231b0a"
translator: agent:f6-ch02
reviewed_by: ""
---

- Biến của chương trình là một chiếc hộp trong bộ nhớ, có một cái tên và một giá trị. `:=` tạo nó, còn `=` đặt giá trị mới vào: vế phải được tính trước, và giá trị cũ mất đi.
- Hộp nào cũng có một kiểu dữ liệu. Số đếm vào `int`, số đo vào `float64`. Giữa hai số nguyên, `/` bỏ phần dư, nên 17 trên 20 hạt đậu cho tỉ lệ 0 cho đến khi bạn chuyển kiểu.
- Văn bản đứng trong dấu ngoặc kép và có kiểu `string`. `+` dán lại, `len` đếm byte chứ không đếm chữ cái, và `%q` cho thấy dấu cách mà mắt bỏ sót. `Printf` đặt các giá trị vào chỗ trống của một tờ mẫu.
- Đại lượng nào cũng mang đơn vị trong tên. Khi đó bạn có thể đọc to một công thức và nghe xem các đơn vị có triệt tiêu nhau không. Với mỗi kết quả, hãy hỏi đơn vị của nó là gì và nó có thể đúng không.
- Số dấu phẩy động được dựng từ những phần một nửa, nên 0,1 chỉ là số gần nhất, và `0.1 + 0.2` trong các hộp không bằng 0,3. Hãy so sánh các số đo bằng một dung sai lấy từ dụng cụ đo.
- Chiếc hộp nào cũng có một giá trị lớn nhất. Vượt qua đó, một `byte` bắt đầu lại từ 0, còn một `int` đi tiếp ở dưới số không, và không có thông báo nào.
- Một `float64` chứa được khối lượng của cá voi và của vi khuẩn, nhưng không chứa được tổng của chúng, vì nó chỉ giữ 15 hoặc 16 chữ số.

@fig:f6-02-summary đặt cả chương lên một trang.

::: figure fig:f6-02-summary {fig=f6-02-summary width=1 alt="Chiếc hộp flipperMillimetres chứa 186, với ghi chú về tên, giá trị, kiểu và miệng hộp. Bên dưới là ba cái bẫy: 17 / 20 cho 0, 0.1 + 0.2 cho 0.30000000000000004, 200 + 100 cho 44."}
Một chiếc hộp, tên của nó, giá trị của nó, và ba cái bẫy. Hãy che các ghi chú lại và nói mỗi phần dùng để làm gì, và vì sao mỗi dòng nhỏ trong ba dòng cho ra kết quả như thế.
:::

Bây giờ bạn cất được những gì đọc từ sổ thực địa dưới những cái tên nói rõ đó là gì, tính toán với chúng, và in chúng ra kèm đơn vị.

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| biến của chương trình | @sec:a-mass-in-a-named-box |
| kiểu dữ liệu | @sec:whole-numbers-and-measured-numbers |
| số dấu phẩy động | @sec:whole-numbers-and-measured-numbers |

## Từ mới của ngôn ngữ

| Trong Go | Nó làm gì |
| --- | --- |
| `:=`, `var`, `const` | tạo một hộp, tạo một hộp có ghi rõ kiểu, đặt tên cho một giá trị không bao giờ đổi |
| `=` | đặt một giá trị mới vào hộp |
| `+ - * /` và `%` | tính toán, và `%` cho phần dư của phép chia |
| `==`, `<` | hỏi một câu, và câu trả lời là một `bool` |
| `float64(x)`, `int(x)` | cho cùng giá trị ở một kiểu khác, và `int` cắt bỏ phần thập phân |
| `len(s)` | độ dài của một đoạn văn bản tính bằng byte |
| `fmt.Printf` | in một tờ mẫu có chỗ trống |
| `math.Abs`, `math.Sqrt`, `math.Pi` | độ lớn bỏ dấu, căn bậc hai, số pi |

## Nhớ lại

Gấp sách lại và trả lời trên giấy. Các câu hỏi quay về Chương 1 và Tập F4.

::: check chk:f6-02-recall
1. Trình biên dịch làm gì, và nó không tìm được điều gì trong một chương trình chạy được? (Chương 1.)
2. Trong chương trình đầu tiên, những dòng không in ra gì có việc gì để làm? (Chương 1.)
3. Một con chim cánh cụt được cân năm lần trong một ngày. Độ lệch chuẩn của năm giá trị cho bạn biết gì? (Tập F4.)
4. Bạn có một trung bình từ 10 chiếc lá và một trung bình từ 100 chiếc lá của cùng một cây. Trung bình nào có [[standard-error|sai số chuẩn]] nhỏ hơn, và vì sao? (Tập F4.)
5. Vì sao bạn giữ dữ liệu gốc nguyên như cũ, kể cả các lỗi, và chỉ sửa trên bản sao? (Tập F4.)
:::
