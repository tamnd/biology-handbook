---
title: Tên và số qua các thang kích thước
source: content/F6-programming-for-biologists/02-names-and-numbers/07-names-and-numbers-across-scales.md
source_hash: "5d242f04"
translator: agent:f6-ch02
reviewed_by: ""
---

Chương trình của một nhà sinh học có thể giữ một vi khuẩn trong hộp này và một con cá voi trong hộp bên cạnh. Không phải chiếc hộp nào cũng hợp với mọi thang.

## Từ một phân tử đến một đại dương

| Bạn giữ cái gì | Tên có kèm đơn vị | Kiểu | Coi chừng |
| --- | --- | --- | --- |
| một đoạn [[dna>|DNA]] | `sequence` | `string` | `len` đếm byte, mỗi chữ A, C, G và T là một byte |
| khối lượng của một vi khuẩn | `cellPicograms` | `float64` | pg, không phải g như dòng bên dưới |
| khối lượng của một con chim cánh cụt | `massGrams` | `float64` | chiếc túi |
| khối lượng của một con cá voi xanh | `massKilograms` | `float64` | ở đây là kg, ở trên là g |

Hãy nhìn cột thứ hai. Ba dòng cho một khối lượng, mỗi dòng một đơn vị riêng. Đó không phải là lỗi, vì cá voi tính bằng g cũng vướng víu như vi khuẩn tính bằng kg. Nó thành lỗi ở dòng mà hai trong số đó gặp nhau, và ở đó các cái tên cảnh báo bạn.

## Con cá voi và con vi khuẩn

Những con cá voi xanh (*Balaenoptera musculus*) lớn nhất nặng khoảng \qty{270}{t}, theo một ước lượng từ chiều dài của chúng [@motani2024]. Đó là 270 triệu g. Một vi khuẩn nặng khoảng \qty{1}{pg}. Hãy cho một vi khuẩn đậu lên con cá voi, rồi hỏi máy khối lượng mới.

```go file=examples/F6/c02whale/main.go region=program
func main() {
    whaleGrams := 270e6
    bacteriumGrams := 1e-12
    togetherGrams := whaleGrams + bacteriumGrams
    fmt.Println(togetherGrams == whaleGrams)
    fmt.Println(togetherGrams - whaleGrams)
}
```

```text file=examples/F6/c02whale/session.txt region=run
$ go run .
true
0
```

Cá voi có thêm vi khuẩn bằng đúng cá voi. Con vi khuẩn đã biến mất.

Một `float64` giữ 15 hoặc 16 chữ số, đếm từ chữ số khác không đầu tiên. Để viết cả cá voi lẫn vi khuẩn, bạn cần 21 chữ số: 270 000 000,000000000001. Máy giữ phần đầu của con số, còn vi khuẩn thì nằm ở tận cuối. Với con cá voi, chuyện này chẳng hề gì, vì cũng không chiếc cân nào tìm ra nó. Nó thành chuyện khi một chương trình cộng một triệu thứ nhỏ vào một thứ lớn và đánh rơi từng cái một.

## Một loài cá cần chiếc hộp lớn hơn

Những chiếc hộp có kích thước cố định nằm sẵn trong các tệp mà các nhà sinh học gửi cho nhau. Định dạng thông dụng cho các đoạn đọc DNA giữ một vị trí trên nhiễm sắc thể bằng 32 công tắc bật tắt, đủ chỗ cho các vị trí đến 2 147 483 647 [@samspec2025]. Cả hệ gene người có khoảng 3055 triệu chữ, chia ra trên 23 nhiễm sắc thể, nên chừng ấy trông có vẻ dư dả.

Rồi đến cá phổi Nam Mỹ (*Lepidosiren paradoxa*), một loài cá hình con lươn biết thở không khí. [[genome-size>|Hệ gene]] của nó có khoảng 91 nghìn triệu chữ. Trong 19 nhiễm sắc thể của nó, 18 chiếc mà chiếc nào cũng dài hơn cả hệ gene người [@schartl2024]. Một vị trí gần cuối một nhiễm sắc thể như thế không vừa với chiếc hộp kia. Ở đây không ai mắc lỗi. Người ta đã chọn chiếc hộp khi nghĩ tới những sinh vật mà mình biết. Với một chương trình viết hôm nay, hãy hỏi giá trị lớn nhất có thể xuất hiện, và chừa chỗ ở phía trên nó.
