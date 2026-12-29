---
title: Một quy tắc cho một ô vuông
source: content/F6-programming-for-biologists/12-a-small-world/01-a-rule-for-one-square.md
source_hash: "a2dd7b66"
translator: agent:f6-ch12
reviewed_by: ""
---

Hãy nhìn một chiếc vảy trên lưng con thằn lằn. Nó có một màu và khoảng sáu vảy hàng xóm. Bây giờ hãy quên con thằn lằn và giữ lại ý tưởng: một vật có một trạng thái, vài hàng xóm, và một quy tắc cho biết trạng thái tiếp theo. Thế giới đơn giản nhất thuộc loại này mà vẫn đáng xem là thế giới nào?

Nhà toán học John Conway đã tìm ra một thế giới như thế, và Martin Gardner giới thiệu nó với công chúng trong mục báo của mình năm 1970 [@gardner1970]. Nó có tên là Trò chơi sự sống (Game of Life). Người ta chơi nó trên giấy kẻ ô vuông. Một ô hoặc sống, hoặc trống. Nó có tám ô hàng xóm: những ô chạm vào nó ở một cạnh hay một góc. Quy tắc có hai phần, và @fig:f6-12-rule cho thấy bốn trường hợp.

- Một ô sống vẫn sống nếu hai hoặc ba hàng xóm của nó đang sống. Nếu không, ở bước sau nó trống.
- Một ô trống trở thành ô sống nếu đúng ba hàng xóm của nó đang sống.

"Sống" ở đây chỉ là cách gọi một ô tối màu. Không con thằn lằn nào theo quy tắc này. Nó là một món đồ chơi để học, vì bạn có thể kiểm tra từng bước bằng bút chì.

::: figure fig:f6-12-rule {fig=f6-12-rule width=1 alt="Bốn mảng ba nhân ba ô, mỗi mảng có một mũi tên đi xuống một ô. Một ô sống có một hàng xóm sống thì trở thành trống, có ba thì vẫn sống, có bốn thì trở thành trống. Một ô trống có ba hàng xóm sống thì thành ô sống."}
Quy tắc trong bốn trường hợp. Ô trong khung là ô mà bạn đang hỏi tới. Các con số đếm những hàng xóm sống của nó.
:::

Quy tắc cần hai thông tin, "bây giờ ô có sống không?" và "bao nhiêu hàng xóm đang sống?", rồi cho một câu trả lời. Đó là một hàm có hai tham số và một kết quả.

```go file=examples/F6/c12square/main.go region=whole
package main

import "fmt"

// lives gives the state of one square in the next step.
func lives(alive bool, neighbours int) bool {
    if alive {
        return neighbours == 2 || neighbours == 3
    }
    return neighbours == 3
}

func main() {
    fmt.Println("neighbours  alive now  empty now")
    for n := range 9 {
        fmt.Printf("%10d  %9v", n, lives(true, n))
        fmt.Printf("  %9v\n", lives(false, n))
    }
}
```

Nếu ô đang sống, `lives` trả về câu trả lời cho câu hỏi "2 hay 3?", tức là `true` hoặc `false`. Nếu không, máy đi tiếp tới dòng cuối của hàm, với câu hỏi "3?". Hàm `main` thử mọi trường hợp, từ không hàng xóm sống nào đến tám. Khi in, `neighbours` là số hàng xóm sống, `alive now` là đang sống và `empty now` là đang trống.

```text file=examples/F6/c12square/session.txt region=run
$ go run .
neighbours  alive now  empty now
         0      false      false
         1      false      false
         2       true      false
         3       true       true
         4      false      false
         5      false      false
         6      false      false
         7      false      false
         8      false      false
```

Có 18 trường hợp, hai trạng thái nhân với chín con số, và chỉ ba trường hợp kết thúc bằng một ô sống. Bạn có thể kiểm tra cả 18 trong một phút.

Bây giờ hãy đổi một dòng. Viết `return neighbours == 2` ở dòng cuối của `lives`. Những chỗ nào trong bảng thay đổi? Chỉ cột bên phải bị động tới: hàng của số 2 thành `true` và hàng của số 3 thành `false`.

## Một hàng ba ô

Một ô chưa phải là một thế giới. Hãy đặt ba ô sống thành một hàng trên giấy kẻ ô, xung quanh toàn ô trống, và làm một bước bằng tay.

| Ô | Số hàng xóm sống | Bây giờ | Bước sau |
| --- | --- | --- | --- |
| đầu bên trái hoặc bên phải của hàng | 1 | sống | trống |
| giữa hàng | 2 | sống | sống |
| trên hoặc dưới ô giữa | 3 | trống | sống |
| trên hoặc dưới một đầu | 2 | trống | trống |

Hàng đang nằm ngang giờ dựng đứng lên. Làm thêm một bước, và nó lại nằm ngang. Người ta gọi nó là đèn nháy (blinker). Nó nháy mãi mãi, và quy tắc không nói một lời nào về việc nháy.

::: definition def:f6-12-cellular-automaton (Automat tế bào) {lean="none: a term of modelling, not a statement of mathematics"}
**Automat tế bào** là một thế giới gồm nhiều chỗ, chẳng hạn các ô của một lưới. Mỗi chỗ có một trong vài trạng thái. Ở mỗi bước, mọi chỗ nhận trạng thái tiếp theo từ cùng một quy tắc, và quy tắc này nhìn vào chính chỗ ấy và các hàng xóm của nó.
:::

Chữ "tế bào" ở đây chỉ các ô của lưới, không phải tế bào của cơ thể. Da của thằn lằn đốm đã được mô tả là một automat tế bào sống, với các vảy là các chỗ và hai màu là hai trạng thái [@manukyan2017]. Quy tắc của nó khác ở một điểm quan trọng: nó cho một xác suất chứ không cho câu trả lời có hay không. Với mỗi màu trong hai màu và mỗi số hàng xóm cùng màu, từ 0 đến 7, nó cần một xác suất. Như vậy là 16 xác suất, và các nhà nghiên cứu đã đếm ra chúng từ những lần quét da [@jahanbakhsh2022].

::: check chk:f6-12-corner-of-a-square
Bốn ô sống tạo thành một khối hai nhân hai. Mỗi ô có bao nhiêu hàng xóm sống, và sau một bước khối ấy trông thế nào?
:::

::: check chk:f6-12-rule-with-chance
Một quy tắc cho vảy nói: hãy đổi màu với xác suất 0,25 nếu hơn một nửa số hàng xóm cùng màu với bạn, và với xác suất 0,01 nếu không. Một vảy xanh có sáu hàng xóm, hai trong số đó màu xanh. Xác suất nào được áp dụng, và chương trình dùng nó thế nào? (Chương 11, Xúc xắc, có công cụ cho việc này.)
:::
