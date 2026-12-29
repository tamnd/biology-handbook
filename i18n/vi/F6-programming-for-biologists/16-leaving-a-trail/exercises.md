---
title: Bài tập
source: content/F6-programming-for-biologists/16-leaving-a-trail/exercises.md
source_hash: "920ef96f"
translator: agent:f6-ch16
reviewed_by: ""
---

Một sao là bài ngắn, ba sao là một dự án nhỏ. Hãy thử các lệnh git trong một thư mục mới mà bạn có thể xoá đi.

::: exercise exr:f6-16-four-finals {level=1 kind=context}
Một thư mục có `leaf.go`, `leaf_final.go`, `leaf_final2.go`, `leaf_NEW.go` và một hình `leaves.png`.

1. Chương trình nào trong bốn chương trình là mới nhất? Chương trình nào đã vẽ ra hình?
2. Nêu ba điều mà một danh sách *commit* sẽ cho bạn biết ở đây còn tên các tệp thì không.
:::

::: exercise exr:f6-16-share-of-notebooks {level=1 kind=computation}
Hãy dùng các con số của @fig:f6-16-notebooks.

1. Trong những sổ tay tính toán cài được đủ mọi thứ, bao nhiêu trên 100 sổ chạy không báo lỗi?
2. Trong mọi sổ tay tính toán viết bằng Python, bao nhiêu trên 100 sổ cho cùng kết quả?
3. Trong những sổ chạy không báo lỗi, bao nhiêu trên 100 sổ cho cùng kết quả? Tỉ lệ thứ ba này nói gì với một người có chương trình chạy được?
:::

::: exercise exr:f6-16-what-breaks-the-seal {level=1 kind=context}
Bạn đã ghi lại giá trị SHA-256 của `records.csv`. Việc nào dưới đây làm nó thay đổi? Giải thích mỗi việc bằng vài từ.

1. Bạn chép tệp sang một máy tính khác.
2. Bạn đổi tên tệp thành `sparrows.csv`.
3. Bạn thêm một dòng trống ở cuối.
4. Một bảng tính viết ngày tháng thành 17/03/2023 khi nó lưu tệp.
5. Bạn xếp các hàng theo một thứ tự khác.
:::

::: exercise exr:f6-16-better-messages {level=1 kind=context}
Ba *commit* có lời nhắn là "changes" (các thay đổi), "fix" (sửa) và "works now" (giờ chạy rồi). Đằng sau chúng là những thay đổi sau: chương trình đọc ngày từ một cột có tên mới; tháng 3 bị đếm hai lần; hình vẽ có thêm đơn vị trên trục. Hãy viết cho mỗi *commit* một lời nhắn mà người lạ hiểu được.
:::

::: exercise exr:f6-16-one-sign-changed {level=1 kind=computation}
Trong các dòng có dấu cộng của lần `git diff` đầu tiên ở @sec:a-mistake-and-its-repair, có người gõ `!=` thay cho `==`.

1. Hãy dự đoán dòng cuối trong kết quả của chương trình.
2. Chương trình này trả lời câu hỏi nào về cái bảng?
:::

::: exercise exr:f6-16-who-may-do-what {level=2 kind=context}
Hãy trả lời được, không được, hoặc được với một điều kiện, và nêu điều kiện ấy.

1. In một bảng theo CC0 trong một cuốn sách đem bán.
2. Đưa một bức ảnh theo CC BY vào bài thuyết trình ở trường mà không ghi tên ai trên trang chiếu.
3. Bán áo phông có một hình vẽ theo CC BY-NC.
4. Chép một hàm từ một trang không nói gì về giấy phép vào chương trình mà bạn công bố.
5. Sửa một chương trình theo giấy phép MIT rồi đưa cho bạn mình.
:::

::: exercise exr:f6-16-mean-from-the-wrong-mean {level=2 kind=computation}
Hàm có lỗi trong @sec:a-machine-that-writes-code cho 7,35 con chim trong mỗi bản ghi với 1 263 hàng, trong đó 180 hàng có ô trống.

1. Nó đã cộng được bao nhiêu con chim? Hai hoặc ba chữ số là đủ.
2. Từ con số này hãy tìm ra số trung bình đúng, không dùng chương trình.
3. Trong một bảng khác, cứ 100 hàng thì 1 hàng trống. Ở đó số trung bình sai nhỏ hơn số đúng bao nhiêu phần?
:::

::: exercise exr:f6-16-months-as-text {level=2 kind=computation}
Một người khác viết hàm này. Lời chú thích hứa sẽ theo thứ tự của năm.

```go file=examples/F6/c16solmonths/main.go region=order
// busyMonths lists the months of a map in the order of the year.
func busyMonths(counts map[string]int) []string {
    names := []string{}
    for month := range counts {
        names = append(names, month)
    }
    slices.Sort(names)
    return names
}
```

1. Nó cho gì với một *map* có các tên `"1"`, `"2"`, `"9"`, `"10"` và `"12"`?
2. Nó cho gì khi các tên là `"01"`, `"02"`, `"09"`, `"10"` và `"12"`?
3. Hãy viết một bài kiểm thử đáng lẽ đã bắt được lỗi này.
:::

::: exercise exr:f6-16-works-on-mine {level=2 kind=context}
Một đồng nghiệp nói: "Các bài kiểm thử đều qua trên máy của tôi, vậy chương trình chạy đúng." Hãy đánh giá lời khẳng định ấy. Nêu ba thứ có thể khác đi trên một máy tính khác, và phần nào của dấu vết cho thấy mỗi thứ.
:::

::: exercise exr:f6-16-take-back-the-repair {level=2 kind=context}
Minh, một nhân vật bịa ra khác, làm việc trong bản sao của dự án và chạy `git revert` trên *commit* `b9d014f`, mà chính *commit* này đã là một lần rút lại.

1. Hãy dự đoán dòng cuối của `go run . records.csv`.
2. `go test .` nói gì, và vì sao điều đó làm ta yên tâm?
:::

::: exercise exr:f6-16-two-notes {level=2 kind=data}
Hai người chạy cùng một *commit*. Một người nhận được 1 263 bản ghi, người kia 1 261. Đây là ghi chép của họ, một ví dụ với những con số bịa ra, trong đó dấu niêm phong đã được cắt ngắn:

```text
go1.27.5 linux/amd64       go1.28.1 darwin/arm64
records.csv                records.csv
d06f2827...                91be40c3...
```

1. Có bao nhiêu thứ khác nhau? Thứ nào giải thích được hai bản ghi ấy, và thứ nào khó có khả năng?
2. Hãy lên kế hoạch cho hai lần chạy để trả lời dứt khoát câu hỏi này.
:::

::: exercise exr:f6-16-day-of-the-week {level=2 kind=data}
Cuối tuần người ta có báo thấy chim sẻ nhiều hơn không? Hãy viết một hàm cho biết thứ trong tuần của một ngày như `2023-09-02`, hôm đó là thứ Bảy, rồi đếm 1 263 bản ghi theo thứ. Gói `time` của thư viện chuẩn giúp được bạn: `time.Parse("2006-01-02", date)` đọc một ngày, và kết quả có phương thức `Weekday()`. Hãy viết dự đoán của bạn ra trước. Sau khi chạy, bạn nói gì về cuối tuần?
:::

::: exercise exr:f6-16-the-stranger-test {level=3 kind=context}
Hãy lấy một chương trình bạn đã viết ở một chương trước, cùng dữ liệu của nó. Thêm một README dài nhiều nhất mười dòng, một giấy phép, và một ghi chép về lần chạy. Đưa thư mục cho một người đã không có mặt lúc đó, ngồi cạnh họ và im lặng trong mười phút. Ghi lại từng câu họ hỏi. Rồi sửa thư mục cho đến khi một người thứ hai không còn câu hỏi nào.
:::

::: exercise exr:f6-16-your-milestone {level=3 kind=data}
Hãy đi đến cột mốc với một câu hỏi của riêng bạn. Chọn một bảng công khai có giấy phép mở, không quá vài nghìn hàng, về sinh vật, và không có tên hay địa chỉ của ai. Đi theo chín bước của bảng trong @sec:your-own-project-from-end-to-end.

Bạn xong việc khi một bản sao trong một thư mục mới chạy được các bài kiểm thử, in ra câu trả lời của bạn, vẽ cùng một hình, và `git status --short` không in gì.
:::

::: exercise exr:f6-16-a-fault-on-purpose {level=3 kind=context}
Hãy chơi trò này với một người bạn. Mỗi người tạo một bản sao của dự án chim sẻ, cài vào một lỗi mà chương trình vẫn chạy không báo gì, rồi thêm ít nhất bốn *commit* với những thay đổi vô hại. Mọi lời nhắn đều trung thực, trừ một lời. Rồi đổi thư mục cho nhau. Hãy tìm *commit* có lỗi mà không đọc cả chương trình, viết một bài kiểm thử không qua, và rút *commit* ấy lại. Bạn đã phải xem bao nhiêu phiên bản?
:::
