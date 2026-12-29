---
title: Bài tập
source: content/F6-programming-for-biologists/02-names-and-numbers/exercises.md
source_hash: "75f7501a"
translator: agent:f6-ch02
reviewed_by: ""
---

Hãy viết câu trả lời ra giấy trước khi chạy bất cứ thứ gì. Với mỗi con số nhận được, hãy hỏi hai điều: đơn vị của nó là gì, và nó có thể đúng không?

::: exercise exr:f6-02-linked-boxes {level=1 kind=computation}
Hãy dự đoán kết quả, có vẽ các chiếc hộp sau từng dòng. Rồi chạy.

```go file=examples/F6/c02solcopy/main.go region=program
func main() {
    eggs := 5
    chicks := eggs
    eggs = 3
    fmt.Println(eggs, chicks)
}
```
:::

::: exercise exr:f6-02-two-kinds-of-division {level=1 kind=computation}
Hãy tính bằng tay xem Go cho kết quả gì, với mọi số đều là số nguyên.

1. `7 / 2` và `7 % 2`
2. `2 / 7` và `2 % 7`
3. `50 / 12` và `50 % 12`
4. Bạn xếp 50 ống vào các giá, mỗi giá 12 ống. Hai con số ở phần 3 nghĩa là gì?
:::

::: exercise exr:f6-02-choose-type {level=1 kind=context}
Hãy chọn một kiểu và một cái tên tốt cho mỗi giá trị sau. Nếu có đơn vị thì đặt nó vào tên.

1. Số cánh hoa của một bông dâm bụt.
2. Khối lượng của một con chuột, khoảng \qty{20.5}{g}.
3. Tên khoa học trên một chiếc nhãn trong bảo tàng.
4. Một hạt giống đã nảy mầm hay chưa.
5. Nhiệt độ của một chiếc tổ, \qty{36.4}{°C}.
6. Số trứng trung bình của 12 tổ.
:::

::: exercise exr:f6-02-read-the-message {level=1 kind=context}
Một người bạn sửa lại khối lượng của một con chim và nhận được câu trả lời này từ trình biên dịch:

```text file=examples/F6/c02solmessage/session.txt region=wrong
$ go run .
# solmessage
./main.go:7:14: cannot use "3950" (untyped string constant) as int value in assignment
```

1. Lỗi nằm ở dòng nào?
2. Bạn ấy đã gõ gì, và ở đó đáng lẽ phải là gì?
3. Nếu máy chấp nhận dòng ấy thì chuyện gì sẽ xảy ra?
:::

::: exercise exr:f6-02-unit-names {level=1 kind=context}
Một chương trình về một con ong mật có các tên `m`, `t2`, `Time`, `wing` và `d`. Theo thứ tự ấy, các giá trị là \qty{0.1}{g} cho con ong, \qty{120}{s} cho một chuyến bay, 14 cho giờ trong ngày, 230 lần đập cánh trong \qty{1}{s}, và \qty{600}{m} cho quãng đường.

1. Hãy cho mỗi giá trị một cái tên mà người lạ cũng hiểu.
2. Hai cái tên cũ nào dễ bị nhầm với nhau nhất, và khi đó chuyện gì sẽ xảy ra?
:::

::: exercise exr:f6-02-mean-flipper {level=2 kind=data}
Ba con chim đầu tiên trong bảng chim cánh cụt có cánh dài 181, 186 và \qty{195}{mm} [@gorman2014].

1. Hãy tính trung bình bằng tay, lấy hai chữ số thập phân.
2. Trong Go, `(181 + 186 + 195) / 3` cho kết quả gì, và vì sao?
3. Hãy viết một chương trình in trung bình với hai chữ số thập phân và đơn vị. Sai số của phần 2 là bao nhiêu mm, và bạn có thấy được nó bằng một chiếc thước chính xác đến \qty{1}{mm} không?
:::

::: exercise exr:f6-02-percent {level=2 kind=computation}
Hai người bạn muốn tính bao nhiêu phần trăm số hạt đã nảy mầm, 17 trên 20, và chỉ dùng số nguyên. Một người viết `sprouted / sown * 100`, người kia viết `sprouted * 100 / sown`. Máy tính từ trái sang phải.

1. Hãy tính cả hai bằng tay, từng bước một.
2. Hãy chạy cả hai. Bạn bênh vực được cách nào, và với 1 trên 3 hạt thì cách ấy vẫn mất gì?
:::

::: exercise exr:f6-02-plate {level=2 kind=computation}
Một khay mẫu có 8 hàng, mỗi hàng 12 giếng. Các mẫu được đánh số từ 1 và xếp đầy hàng 1 từ trái sang phải, rồi đến hàng 2. Mẫu 50 nằm ở hàng nào và cột nào?

1. Hãy tìm nó trên giấy, và tìm cả mẫu 12 và mẫu 13.
2. Có người viết `sample / 12 + 1` cho số hàng. Trong các mẫu 12, 13 và 50, cách này sai với mẫu nào?
3. Hãy viết một chương trình dùng `/` và `%` mà đúng với cả ba.
:::

::: exercise exr:f6-02-fast-bee {level=2 kind=context}
Bạn tìm thấy chương trình của một người khác về một con ong mật bay \qty{600}{m} trong \qty{2}{min} (các con số được đặt ra). Nó có ba dòng: `distance := 600.0`, rồi `time := 2.0`, rồi `fmt.Printf("%.1f m/s\n", distance/time)`.

Kết quả là `300.0 m/s`. Âm thanh truyền đi với tốc độ khoảng \qty{340}{m/s}.

1. Câu trả lời có thể đúng không?
2. Ở đây `distance/time` có đơn vị gì?
3. Hãy viết lại chương trình với đơn vị trong các tên, rồi chạy.
:::

::: exercise exr:f6-02-read-the-table {level=2 kind=data}
Đây là bốn hàng và bốn cột của bảng chim cánh cụt, đúng như các tác giả đã đưa ra [@gorman2014].

| Individual ID | Flipper Length (mm) | Body Mass (g) | Sex |
| --- | --- | --- | --- |
| N1A1 | 181 | 3750 | MALE |
| N1A2 | 186 | 3800 | FEMALE |
| N2A1 | 195 | 3250 | FEMALE |
| N2A2 | NA | NA | NA |

1. Hãy cho mỗi cột một cái tên dùng trong chương trình và một kiểu.
2. NA nghĩa là không có giá trị nào được đo. Vì sao nó không vừa với một `int`? Nếu có người viết 0 vào chỗ đó rồi tính khối lượng trung bình của bốn con chim thì điều gì sẽ sai?
3. Hãy tính khối lượng trung bình của những con đã được cân.
:::

::: exercise exr:f6-02-exact-claim {level=2 kind=context}
Hãy xét lời khẳng định này: "Máy còn không cộng nổi 0,1 với 0,2, nên tôi làm thống kê bằng tay". Hãy cho biết độ lớn của sai số, và so nó với sai số của một dụng cụ mà bạn biết. Hãy nêu chỗ duy nhất mà người ấy nói có lí.
:::

::: exercise exr:f6-02-point-that-does-not-help {level=3 kind=context}
Một bạn cùng lớp đã đọc chương này và sửa chương trình về các hạt đậu. Cả hai chiếc hộp đều được tạo từ số nguyên, `sown := 20` và `sprouted := 17`. Dòng mới là `share := sprouted / 20.0`, và chương trình vẫn in ra 0.

1. Giá trị `20.0` đứng trong văn bản và không có hộp. Khi gặp `sprouted`, nó phải nhận kiểu nào?
2. Hãy sửa dòng ấy để được 0,85, theo hai cách khác nhau.
3. Trình biên dịch sẽ nói gì với `share := sprouted * 0.5`, và vì sao như thế lại tốt hơn?
:::

::: exercise exr:f6-02-colony {level=3 kind=computation}
Một khuẩn lạc tròn trên đĩa phủ \qty{12.6}{mm^2}. Diện tích của hình tròn có đường kính $d$ là $\pi d^2 / 4$.

1. Hãy rút $d$ ra và tính bằng tay.
2. Hãy viết một chương trình in đường kính kèm đơn vị. Bộ công cụ `math` có `math.Pi` và `math.Sqrt`. Hãy nghĩ cách viết "mm vuông" trong một cái tên.
3. Hãy đặt đường kính trở lại vào công thức và xem diện tích có quay về không.
:::

::: exercise exr:f6-02-order-of-adding {level=3 kind=computation}
Con cá voi nặng \qty{270000000}{g} và con vi khuẩn nặng \qty{0.000000000001}{g}.

1. Hãy dự đoán `whaleGrams + bacteriumGrams - whaleGrams` in ra gì, và `whaleGrams - whaleGrams + bacteriumGrams` in ra gì.
2. Hãy chạy cả hai. Trên giấy hai biểu thức bằng nhau. Ở đây máy đã phá quy tắc nào của phép tính ở trường?
3. Bạn phải cộng khối lượng của một con cá voi, 40 con cá và mười triệu con vật nhỏ của sinh vật phù du. Bạn cộng theo thứ tự nào, và vì sao?
:::

::: exercise exr:f6-02-mean-of-pictures {level=3 kind=computation}
Hai bức ảnh của một tế bào được lấy trung bình để bớt nhiễu. Một điểm có giá trị 200 ở bức thứ nhất và 100 ở bức thứ hai, cả hai thuộc kiểu `byte`.

1. `(first + second) / 2` cho kết quả gì? Hãy tính bằng tay.
2. Hãy nêu hai cách để được 150. Một cách chuyển các số sang hộp lớn hơn.
3. Hai cách của bạn không phải lúc nào cũng cho cùng kết quả. Hãy thử 201 và 101. Mỗi cách cho gì, và bạn sẽ dùng cách nào?
:::
