---
title: Mỗi hàm một việc
source: content/F6-programming-for-biologists/04-functions/03-one-job-for-each-function.md
source_hash: "3b2f3844"
translator: agent:f6-ch04
reviewed_by: ""
---

Con số 520 000 tế bào trong mỗi mL từ đâu mà có? Không ai ngồi đếm nửa triệu tế bào. Người ta nhỏ một giọt dịch nuôi vào buồng đếm. Đó là một tấm kính dày có lưới những vạch rất mảnh. Ô vuông ở giữa rộng $\qty{1}{mm}$, cao $\qty{1}{mm}$, và lá kính đậy nằm cách nó $\qty{0.1}{mm}$ [@marienfeldgrids2026]. Vậy trên ô vuông ấy có $\qty{0.1}{mm^3}$ dịch nuôi, tức là $\qty{0.0001}{mL}$. Bạn đếm các tế bào ở đó và chia cho thể tích này.

@fig:f6-04-chamber cho thấy hai lần đếm, với số bịa ra. Lúc chín giờ có 52 tế bào trong ô. Tính tay: $52 / 0.0001 = 520000$ tế bào trong mỗi mL. Đến trưa, dịch nuôi đã quá đặc để đếm, nên người ta lấy một phần của nó và thêm nước cho đủ mười phần. Bước này gọi là [[dilution>|pha loãng]]. Lúc này trong ô có 21 tế bào. Dịch đã pha loãng có 210 000 tế bào trong mỗi mL, còn trong bình thì nhiều gấp mười, 2 100 000.

::: figure fig:f6-04-chamber {fig=f6-04-chamber width=1 alt="Hai lưới vuông nhìn qua kính hiển vi, trên đó có những tế bào nấm men tròn. Lưới bên trái, chín giờ, có 52 tế bào, không pha loãng. Lưới bên phải, mười hai giờ, có 21 tế bào, pha loãng mười lần. Phía dưới là hình nhìn ngang, cho thấy lưới, lá kính đậy và khe 0,1 mm giữa chúng."}
Ô vuông giữa của một buồng đếm ở hai thời điểm trong ngày, một ví dụ với số bịa ra. Bên trái có 52 tế bào, bên phải có 21, vậy mà bình ứng với bên phải lại chứa nhiều hơn. Các tế bào được vẽ to hơn thật.
:::

## Hàm chỉ biết in thì không trả lại gì

Lần thử đầu tiên có thể trông như thế này. Hàm tính mật độ rồi in ra:

```go file=examples/F6/c04chamber/testdata/report.go region=report
func report(count int, dilution float64) {
    fmt.Println(float64(count) * dilution / 0.0001)
}
```

Trước ngoặc nhọn của nó không có kiểu dữ liệu, và trong nó không có `return`. Như vậy vẫn được phép, và `main` cũng là một hàm như thế. Nó in ra những con số đúng để bạn đọc. Rồi bạn muốn biết mẻ nuôi đã tăng bao nhiêu, và bạn viết phép chia của hai lời gọi, `report(21, 10) / report(52, 1)`. Trình biên dịch đáp `report(21, 10) (no value) used as value`, và nói y như vậy về lời gọi thứ hai.

"No value" nghĩa là không có giá trị. Thứ hiện trên màn hình là dành cho mắt bạn. Nó không quay lại chương trình, nên không có gì để chia.

Cách sửa là cho mỗi hàm một việc. Một hàm tính mật độ và trả nó về. Việc in là của phần khác, ở đây là của `main`:

```go file=examples/F6/c04chamber/main.go region=density
// cellsPerMl gives the cells in 1 mL of a culture from a count
// in the middle square of a counting chamber, which holds
// 0.0001 mL. dilution is 10 when 1 part of the culture was made
// up to 10 parts, and 1 when nothing was added.
func cellsPerMl(count int, dilution float64) float64 {
    return float64(count) * dilution / 0.0001
}
```

```go file=examples/F6/c04chamber/main.go region=main
morning := cellsPerMl(52, 1)
noon := cellsPerMl(21, 10)
fmt.Printf("09:00  %.0f cells per mL\n", morning)
fmt.Printf("12:00  %.0f cells per mL\n", noon)
fmt.Printf("noon over morning: %.2f\n", noon/morning)
```

```text file=examples/F6/c04chamber/session.txt region=run
$ go run .
09:00  520000 cells per mL
12:00  2100000 cells per mL
noon over morning: 4.04
```

`float64(count)` biến số nguyên các tế bào thành một số có phần thập phân, như bạn đã làm ở Chương 2. Dòng cuối nói rằng mẻ nuôi đã tăng 4,04 lần trong ba giờ. Hàm không nói gì về buổi trưa hay buổi sáng, nên ngày mai bạn có thể dùng nó cho một bình khác.

Làm sao để thấy một hàm đang ôm hai việc? Hãy nói nó làm gì trong một câu. Nếu bạn cần tới chữ "và", đó là một chỗ nên cắt: "tính mật độ *và* in nó ra".

## Lời ghi phía trên hàm

Một tháng nữa bạn sẽ không nhớ `dilution` là 10 hay 0,1. Những dòng có hai dấu gạch chéo cho bạn biết. Một lời ghi như vậy, nằm ngay trên từ `func` và không cách dòng trống nào, là chú thích tài liệu của hàm. Theo lệ của Go, nó bắt đầu bằng tên hàm và nói cái gì được trả về [@godoccomment2026]. Trong cửa sổ dòng lệnh, `go doc -u cellsPerMl` in nó ra, và bạn không cần mở tệp.

Hãy viết ba điều vào đó: cái gì được trả về và theo đơn vị nào; mỗi đầu vào nghĩa là gì, nếu cái tên chưa nói rõ; và khi nào thì không có đáp án. Hàm làm việc ra sao thì đã có các dòng bên dưới.

::: check chk:f6-04-one-job
Hàm nào dưới đây có nhiều hơn một việc? Hãy đặt tên mới cho các phần.

1. `leafArea` cho diện tích của một chiếc lá từ chiều dài và chiều rộng.
2. `readAndClean` nhận một dòng văn bản, bỏ các khoảng trắng, biến nó thành số và in một lời cảnh báo.
3. `countStops` cho số lần bộ chữ TAA xuất hiện trong một trình tự.
:::

::: check chk:f6-04-tenth
Có người lấy một phần dịch nuôi, thêm nước cho đủ mười phần, rồi gọi `cellsPerMl(21, 0.1)`. Cái gì quay về? Bạn nhận ra lỗi bằng cách nào?
:::
