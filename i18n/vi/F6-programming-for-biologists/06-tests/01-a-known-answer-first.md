---
title: Bắt đầu từ một đáp số đã biết
source: content/F6-programming-for-biologists/06-tests/01-a-known-answer-first.md
source_hash: "ae3253ae"
translator: agent:f6-ch06
reviewed_by: ""
---

Bạn muốn cân một con chim ruồi, mà nó chỉ nặng bằng một đồng xu nhỏ. Trước khi đặt chim lên, bạn đặt một quả cân bằng đồng \qty{5}{g} lên đĩa. Màn hình hiện 5,00, và bạn tin chiếc cân thêm một chút. Nếu nó hiện 4,31, bạn mừng vì chưa có con chim nào ở trên đó.

Một chương trình cũng kiểm tra được theo cách ấy, như @fig:f6-06-known-answer cho thấy. Hãy đưa cho nó một đầu vào mà bạn đã biết đáp số từ một nguồn khác: từ ngón tay và cây bút chì của bạn, từ một cuốn sách, hoặc từ một chương trình cũ hơn. Rồi so sánh.

::: figure fig:f6-06-known-answer {fig=f6-06-known-answer width=1 alt="Hai hàng giống nhau về cách làm. Ở hàng trên, quả cân đồng ghi 5 g đứng trên chiếc cân hiện 5,00, và dấu bằng dẫn tới đáp số đã biết là 5. Ở hàng dưới, bốn chữ T, C, G, A đi vào chiếc hộp tên gcFraction. Từ đó đi ra 0,5, và dấu bằng dẫn tới đáp số đã biết là 0,5, hai trên bốn."}
Ta kiểm tra chiếc cân bằng một quả cân đã biết, và kiểm tra một hàm bằng một đầu vào đã biết đáp số. Đáp số ấy không được lấy từ chính thứ đang được kiểm tra.
:::

Hãy lấy hàm `gcFraction` của Chương 4, Hàm. Nó cho biết tỉ lệ các chữ G và C trong một đoạn DNA. Một đầu vào đầu tiên tốt thì ngắn và có việc để làm trong một sinh vật. Vi khuẩn *Thermus aquaticus* sống trong suối nước nóng. Nó có một enzyme, Taq I, cắt DNA tại bốn chữ TCGA [@skowron2017]. Đếm bằng tay: T không, C có, G có, A không. Hai trên bốn chữ, vậy tỉ lệ là 0,5.

**Kiểm thử đơn vị** là dùng một mẩu chương trình để chạy một phần nhỏ của chương trình, thường là một hàm, rồi so kết quả với một đáp số đã biết từ nơi khác. Nếu hai bên khác nhau, nó báo cho bạn. Lần chạy nhỏ ở trên, khi được viết ra thành chương trình, chính là một bài kiểm thử như thế.

Go có sẵn chỗ cho những bài kiểm thử này. Đặt hàm vào `main.go` trong thư mục `control` như bạn vẫn làm. Rồi tạo tệp thứ hai bên cạnh, `main_test.go`:

```go file=examples/F6/c06control/main_test.go region=test
package main

import "testing"

// The enzyme Taq I cuts DNA at TCGA: half of it is G or C.
func TestGCFraction(t *testing.T) {
    got, err := gcFraction("TCGA")
    if err != nil {
        t.Fatalf("gcFraction(TCGA) gives an error: %v", err)
    }
    if got != 0.5 {
        t.Errorf("gcFraction(TCGA) = %g; want 0.5", got)
    }
}
```

Hãy đọc từng dòng.

| Dòng | Để làm gì |
| --- | --- |
| `package main` | Tệp này thuộc cùng chương trình, nên bài kiểm thử dùng được `gcFraction`. |
| `import "testing"` | Một bộ đồ nghề đi kèm với Go, như `fmt`. |
| `func TestGCFraction(t *testing.T)` | Một bài kiểm thử là một hàm. Tên của nó bắt đầu bằng `Test`, và nó nhận một giá trị, `t`. |
| `t.Fatalf` | Ghi một thông báo rồi kết thúc bài kiểm thử, vì không có kết quả thì chẳng còn gì để so. |
| `t.Errorf` | Ghi một thông báo, đánh dấu bài kiểm thử là hỏng, rồi chạy tiếp. |

Dấu sao trong `*testing.T` là dấu của con trỏ ở Chương 5: bài kiểm thử ghi kết quả vào một bản ghi mà máy đang giữ, chứ không ghi vào một bản sao. Cả hai công cụ viết ra chữ giống `fmt.Printf`, với `%g` cho một số ở dạng ngắn và `%v` cho một giá trị bất kì, ở đây là lỗi. Dòng chú thích phía trên hàm nói: enzyme Taq I cắt DNA tại TCGA, và một nửa đoạn này là G hoặc C.

Phần đuôi của tên tệp cũng quan trọng. Các tệp kết thúc bằng `_test.go` bị bỏ qua khi bạn chạy chương trình, và được dùng khi bạn gõ lệnh này:

```text file=examples/F6/c06control/session.txt region=pass
$ go test
PASS
ok      control 0.068s
```

PASS nghĩa là không bài kiểm thử nào phàn nàn. Dòng thứ hai nêu tên chương trình và cho biết việc kiểm thử mất bao lâu. Bạn không gọi gì cả: `go test` tìm mọi hàm có tên bắt đầu bằng `Test` và chạy chúng.

## Hãy thấy nó hỏng một lần

Một chiếc chuông báo khói chưa bao giờ kêu có thể là chuông tốt trong một ngôi nhà không cháy, mà cũng có thể là một cái hộp rỗng. Vậy nên bạn bấm nút thử. Hãy mở hàm ra và gài một lỗi. Thay cho `count++`, viết `count = 1`. Chiếc ô cứ được đặt lại thành 1 hết lần này đến lần khác và không bao giờ đếm lên nữa. Hãy đoán xem bài kiểm thử sẽ nói gì.

```text file=examples/F6/c06control/session.txt region=fail
$ go test
--- FAIL: TestGCFraction (0.00s)
    main_test.go:13: gcFraction(TCGA) = 0.25; want 0.5
FAIL
exit status 1
FAIL    control 0.184s
```

Thông báo có những phần giống như các lá thư của trình biên dịch ở Chương 1: một tệp, một dòng và một lí do. Lí do chính là câu bạn đã viết trong `t.Errorf`. Nó nói bạn đã gọi gì, nhận được gì và mong muốn gì.

Hãy đặt lại `count++`, chạy bài kiểm thử lần nữa, và thấy PASS. Giờ bạn biết hai điều: hàm cho đáp số đúng ở đây, và bài kiểm thử phân biệt được đúng với sai.

::: check chk:f6-06-errorf-or-fatalf
Trong bài kiểm thử ở trên, có người đổi `t.Fatalf` thành `t.Errorf`. Hàm lại báo lỗi với TCGA. Bạn chờ đợi bao nhiêu thông báo, và vì sao?
:::
