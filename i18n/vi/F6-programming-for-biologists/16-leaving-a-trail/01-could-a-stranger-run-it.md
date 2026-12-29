---
title: Người lạ có chạy được không?
source: content/F6-programming-for-biologists/16-leaving-a-trail/01-could-a-stranger-run-it.md
source_hash: "07eed5e6"
translator: agent:f6-ch16
reviewed_by: ""
---

Một con chim sẻ (*Passer montanus*) đậu trên dây điện phía trên một quán phở ở Hà Nội. Nó có mũ nâu, má trắng và một đốm đen trên má. Một người đang uống trà ngẩng lên, lấy điện thoại ra và ghi: một con chim sẻ, hôm nay. Nhiều người làm như vậy, và ghi chép của họ gặp nhau trong những bộ sưu tập lớn mở cho mọi người. Mạng lưới GBIF có 1 344 bản ghi như thế cho Việt Nam trong năm 2023, vào ngày chúng tôi hỏi nó [@gbifsparrow2026].

Chúng tôi giữ 1 263 bản ghi trong tệp `records.csv`. (@sec:a-licence-for-code-and-data kể chuyện gì đã xảy ra với 81 bản ghi còn lại.) Mỗi hàng là một bản ghi: có người đã thấy chim sẻ vào một ngày, và ở phần lớn các hàng còn ghi là mấy con. Câu hỏi của chúng ta nhỏ thôi. Người ta báo thấy chim sẻ vào những tháng nào?

Làm bằng tay thì bạn viết tên mười hai tháng ra giấy và gạch một nét cho mỗi hàng. Chương trình làm việc đó bằng một *struct* và một *map*, những công cụ của Chương 5:

```go file=examples/F6/c16sparrows/main.go region=record
// A record says that somebody saw tree sparrows on a day.
type record struct {
    date  string // year, month, day: 2023-03-17
    count string // number of birds, or an empty text
}
```

```go file=examples/F6/c16sparrows/main.go region=count
// countByMonth counts the records of each month, "01" to "12".
func countByMonth(records []record) map[string]int {
    counts := map[string]int{}
    for _, r := range records {
        counts[r.date[5:7]]++
    }
    return counts
}
```

`r.date[5:7]` cắt tháng ra khỏi ngày: từ `2023-03-17` nó lấy `03`. Phần còn lại của chương trình đọc bảng như ở Chương 7, in ra mười hai con số và cộng chúng lại. Toàn bộ nằm trong `examples/F6/c16sparrows` của bộ sách này.

```text file=examples/F6/c16sparrows/session.txt region=first
$ go run . records.csv
Jan 161  Feb 139  Mar 217  Apr 121  May  71  Jun 134
Jul  88  Aug  44  Sep  16  Oct  45  Nov  77  Dec 150
1263 records
```

Tháng 3 có nhiều bản ghi nhất và tháng 9 có ít nhất. Tổng là 1 263, vậy không mất hàng nào. Hãy giữ một điều trong đầu cho đến cuối chương: đây là các tháng của những người có điện thoại, không phải các tháng của chim sẻ.

## Thư mục ấy sau năm năm

Bây giờ hãy nhìn thư mục mà một chương trình như thế thường nằm trong đó:

```text
count.go   count_final.go   count_final2.go   records.csv
records(1).csv   months.png   months_new.png
```

Danh sách tên này là bịa ra, vậy mà bạn đã từng thấy nó. Chương trình nào vẽ ra `months_new.png`? Từ bảng nào trong hai bảng? Trong `count_final2.go` có gì khác, và vì sao?

Vậy người lạ của chương này không chỉ là một người đọc ở nước khác. Đó còn là bạn sau năm năm nữa, với một máy tính mới và không còn nhớ gì về thứ Ba tuần trước.

## Chuyện gì đã xảy ra với các sổ tay tính toán

Việc này hỏng thường xuyên đến mức nào? Sheeba Samuel và Daniel Mietchen đặt câu hỏi ấy cho hàng nghìn chương trình cùng lúc [@samuel2024]. Họ xem các sổ tay tính toán (*notebook*): những tệp chứa chung một chương trình, kết quả của nó và lời giải thích. (Chương 14 đọc một sổ như thế.) Các sổ này đi kèm những bài báo sinh học và y học, và một máy tính thử chạy lại chúng. @fig:f6-16-notebooks cho thấy sau mỗi bước còn lại bao nhiêu.

::: figure fig:f6-16-notebooks {fig=f6-16-notebooks width=0.95 alt="Năm thanh ngắn dần từ trên xuống dưới: 22 578 sổ tay tính toán viết bằng Python, 15 817 sổ ghi rõ cần những gói nào, 10 388 sổ cài được đủ gói, 1 203 sổ chạy không báo lỗi, và 879 sổ cho cùng kết quả."}
Từ 22 578 sổ tay tính toán đã công bố đến 879 sổ cho lại cùng kết quả. Mỗi thanh là một phần của thanh ở trên nó. Vẽ từ các con số trong [@samuel2024].
:::

Hãy xem thanh thứ ba. Với 10 388 sổ, máy tính cài được mọi gói mà chúng cần. Trong số đó, 1 203 sổ chạy đến hết mà không báo lỗi, và 879 sổ cho ra kết quả đã nằm sẵn trong tệp. Tức là $879 / 10{,}388$, hay 8,5 trên 100.

Các tác giả không phải là những người cẩu thả, và phần lớn các sổ này từng chạy được trên máy của họ. Lỗi hay gặp nhất là thiếu một gói. Một nghiên cứu trên hơn 9 000 tệp viết bằng ngôn ngữ R thấy cùng một loại rắc rối: trên một máy tính sạch, 74 trên 100 tệp dừng lại với một lỗi [@trisovic2022].

Một kết quả không trở lại thì chưa bị chứng minh là sai, và một kết quả trở lại thì chưa được chứng minh là đúng. Tập F4 đã nói điều này về [[reproducibility|khả năng tái lập]]. Nhưng khi chương trình không chạy, chẳng ai bắt đầu kiểm tra được.

## Để lại những gì

Một công thức phải dùng được trong căn bếp khác thì phải nói nhiều hơn câu "nướng như mọi khi". Người lạ của một chương trình có năm câu hỏi. Phiên bản nào đã làm ra hình này? Dọc đường đã có gì sai? Tôi cần Go nào, gói nào và bảng nào? Tôi có được dùng cái này không? Tôi bắt đầu thế nào? Các mục sau trả lời theo đúng thứ tự ấy. Hôm nay không câu nào khó cả. Một năm sau thì câu nào cũng khó.

::: check chk:f6-16-stranger
Hãy nghĩ đến tệp gần nhất mà bạn đưa cho người khác: một bản báo cáo, một bảng, một công thức nấu ăn. Trong năm câu hỏi trên, họ trả lời được câu nào mà không cần hỏi bạn?
:::
