---
title: Đổi một từ
source: content/F6-programming-for-biologists/01-hello-cell/03-one-word-changed.md
source_hash: "c2d6716b"
translator: agent:f6-ch01
reviewed_by: ""
---

Để biết một gene làm gì, nhà di truyền học thường thay đổi một thứ trong gene đó rồi xem tế bào sống ra sao. Mỗi lần một thay đổi là luật, vì hai thay đổi cùng lúc sẽ để bạn ngồi đoán cái nào gây ra kết quả. Luật ấy cũng là cách nhanh nhất để hiểu một chương trình.

Lấy lại `hellocell` và đổi một từ, `cell`, thành `yeast`. Trước khi chạy, hãy nói to lên màn hình sẽ hiện gì. Rồi lưu tệp và chạy:

```text file=examples/F6/c01hellocell/session.txt region=one-word
$ go run .
Hello, yeast
```

Câu này không khó đoán, nhưng điều đáng giá là thói quen. Dự đoán, chạy, so sánh. Khi màn hình đồng ý với bạn, hình dung của bạn về máy đứng vững. Khi nó không đồng ý, bạn đã tìm được chỗ để học điều mới. @fig:f6-01-change-loop vẽ cái vòng mà bạn sẽ đi qua nhiều lần trong tập này.

::: figure fig:f6-01-change-loop {fig=f6-01-change-loop width=0.85 alt="Một vòng tròn có bốn trạm nối với nhau bằng mũi tên. Ở trên cùng, đổi một thứ, với một cây bút chì. Bên phải, dự đoán, với một tờ giấy phác hoạ tế bào nấm men và một dấu hỏi. Ở dưới cùng, chạy, với một màn hình. Bên trái, so sánh, với bản phác hoạ và màn hình đặt cạnh nhau. Một mũi tên dẫn từ so sánh trở lại đổi một thứ."}
Đổi một thứ, dự đoán, chạy, so sánh. Trạm thứ hai là trạm người ta hay bỏ qua, và cũng là trạm dạy ta nhiều nhất.
:::

## Máy chép lại chứ không đọc hiểu

Máy hiểu gì về những từ nằm giữa hai dấu ngoặc kép? Không gì cả. Nó chép lại, từng kí hiệu một. Nghe thì tẻ nhạt, nhưng đó chính là điều mà cái bảng ở đầu chương đã cần. Đây là bốn tên gene, mỗi tên trong một chỉ dẫn riêng. Ở đây chỉ in các dòng nằm giữa hai dấu ngoặc nhọn:

```go file=examples/F6/c01genes/main.go region=program
fmt.Println("SEPT1")
fmt.Println("TP53")
fmt.Println("MARCH1")
fmt.Println("ACTB")
```

```text file=examples/F6/c01genes/session.txt region=run
$ go run .
SEPT1
TP53
MARCH1
ACTB
```

SEPT1 đi vào, và SEPT1 đi ra. Bảng tính thì nhìn thứ bạn gõ rồi chọn cho nó một kiểu: chữ, số, ngày tháng. Điều đó tiện cho một danh sách chi tiêu và tai hại cho một danh sách gene. Trong một chương trình Go, không ai chọn như thế sau lưng bạn. Dấu ngoặc kép nói "đây là chữ", và nó mãi là chữ. Khi chương trình phải đổi chữ thành số, chính bạn sẽ viết bước ấy, trong Chương 2, Tên và số, và Chương 7, Tệp và bảng.

::: check chk:f6-01-quoted-date
Chỉ dẫn `fmt.Println("1-Sep")` in ra gì? Còn `fmt.Println("2 + 2")` in ra gì?
:::

## Vẫn những dòng ấy, theo thứ tự khác

Đây là một chương trình có bốn câu kể cách một tế bào phân chia. Bốn câu bằng tiếng Anh nói: "Tế bào lớn lên.", "Nó sao chép DNA của mình.", "Hai bản sao tách ra xa nhau.", "Một tế bào thành hai."

```go file=examples/F6/c01cycle/main.go region=program
package main

import "fmt"

func main() {
    fmt.Println("The cell grows.")
    fmt.Println("It copies its DNA.")
    fmt.Println("The two copies move apart.")
    fmt.Println("One cell becomes two.")
}
```

```text file=examples/F6/c01cycle/session.txt region=run
$ go run .
The cell grows.
It copies its DNA.
The two copies move apart.
One cell becomes two.
```

Giả sử bạn chuyển chỉ dẫn cuối cùng lên vị trí thứ hai. Hãy dự đoán trước: màn hình sẽ đổi thế nào, và máy có phàn nàn không? Rồi nhìn:

```text file=examples/F6/c01falsecycle/session.txt region=run
$ go run .
The cell grows.
One cell becomes two.
It copies its DNA.
The two copies move apart.
```

Không có thông báo lỗi nào. Chương trình chạy đến hết, và nó nói rằng tế bào phân đôi trước khi sao chép DNA. Tế bào nào làm thế sẽ để lại một tế bào con thiếu mất một nửa số chỉ dẫn. Máy in câu chuyện sai bình thản y như khi in câu chuyện đúng.

Đây là sai lầm quan trọng nhất của cả tập, nên ta hãy gọi tên nó từ sớm. Một chương trình có thể phạm luật của ngôn ngữ, và khi đó máy dừng lại báo cho bạn. Hoặc nó giữ đúng mọi luật mà vẫn nói điều sai, và khi đó không ai báo cho bạn cả. Máy kiểm tra ngữ pháp. Sinh học là phần của bạn.

::: check chk:f6-01-order-of-lines
Trong chương trình có bốn câu, bạn đổi chỗ hai dòng `fmt.Println("The cell grows.")` và `fmt.Println("It copies its DNA.")`. Màn hình hiện gì? Bây giờ câu nào đọc lên thấy lủng củng, và máy có nhận ra không?
:::

::: check chk:f6-01-who-notices
Ba thay đổi trong `hellocell`: bạn viết `Helo` thay cho `Hello`; bạn viết `Printn` thay cho `Println`; bạn viết `Hello, stone` thay cho `Hello, cell`. Máy sẽ từ chối thay đổi nào?
:::
