---
title: Lời giải
source: content/F6-programming-for-biologists/16-leaving-a-trail/solutions.md
source_hash: "868fd7ad"
translator: agent:f6-ch16
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f6-16-ready
1. Nó so giá trị mà chương trình cho ra với một câu trả lời mà bạn biết theo cách khác, chẳng hạn một trường hợp làm bằng tay.
2. Số 0 và một lỗi khác `nil`. Lỗi mới đáng kể, còn số 0 không đáng giá gì.
3. Giá trị không của loại mà *map* chứa, ở đây là 0. Không có lỗi nào xuất hiện.
4. Một nhóm khác, có dữ liệu của bạn và bản mô tả đầy đủ phương pháp của bạn, làm lại được phân tích và nhận cùng kết quả.
:::

## Tự kiểm tra

::: answer chk:f6-16-stranger
Thường chỉ được một hoặc hai câu. Nhiều tệp nói kết quả là gì, và ít tệp nói nó là phiên bản nào, từ dữ liệu nào mà có, và bạn có được chuyển nó cho người khác không.
:::

::: answer chk:f6-16-same-name
Hai *commit* chứa cùng các tệp, đến tận chữ cái cuối cùng, và có cùng câu chuyện phía trước. Hai thư mục vẫn có thể khác nhau: mỗi người có thể có những thay đổi chưa nằm trong *commit* nào. `git status` cho thấy chúng.
:::

::: answer chk:f6-16-same-seal
Hãy nhìn vào bảng: dấu niêm phong nói rằng hai tệp khác nhau. Phiên bản Go và loại máy tính thì giống nhau. Nếu cả hai đang đứng trên cùng một *commit*, bạn không cần tìm trong chương trình.
:::

::: answer chk:f6-16-may-i
Trang có hình vẽ cần lời ghi công cho dữ liệu, một liên kết đến CC BY và một lời về những gì đã sửa. Tiếng chim không được dùng trong một cuốn lịch đem bán, trừ khi người làm ra nó đồng ý. Cách khác là lấy một tiếng chim có giấy phép rộng rãi hơn.
:::

::: answer chk:f6-16-average-of-what
`total` là 0 và `counted` là 0. Dòng cuối chia 0 cho 0 ở dạng `float64`, và kết quả là `NaN`, "not a number", tức là không phải một con số. Một hàm tốt sẽ trả về một lỗi, như ở Chương 4.
:::

::: answer chk:f6-16-silent-status
Hình mới khác hình đã lưu. Có thể bảng hoặc chương trình của người lạ là một bản khác, hoặc có người đã sửa chương trình và quên *commit* hình mới. Trong trường hợp thứ hai, dấu vết có một lỗ hổng: hãy chạy chương trình, nhìn cả hai hình, rồi *commit*.
:::

## Nhớ lại

::: answer chk:f6-16-recall
1. Nó kiểm tra văn bản theo các quy tắc của ngôn ngữ và biến văn bản thành một chương trình cho máy.
2. Máy cộng một số tính bằng g với một số tính bằng kg mà không nói một lời. Cái tên cảnh báo cho người đọc.
3. 1 263 lần.
4. Trả về một lỗi bên cạnh giá trị, chứ không trả về một con số trông như câu trả lời.
5. *Map*.
6. Rằng chương trình đúng với mọi đầu vào.
7. Với cùng hạt giống, chương trình cho lại cùng các con số.
8. Với 50 phép kiểm định, việc có một hay nhiều giá trị p nhỏ do ngẫu nhiên là chuyện dễ xảy ra. Báo cáo phải nói rằng đã có 50 phép.
:::

## Các bài tập

::: answer exr:f6-16-four-finals
1. Không ai nói được nếu chỉ nhìn tên. 2. Ví dụ thứ tự thời gian, lí do của mỗi thay đổi, và chương trình nào đang có ở đó khi hình được lưu.
:::

::: solution exr:f6-16-four-finals
"NEW" (mới) đúng vào ngày tệp được đặt tên. Ngày tháng của tệp giúp được chút ít, nhưng một lần chép hay một chỗ sửa nhỏ cho tệp cũ một ngày mới. Một *commit* giữ chương trình và hình của nó cùng nhau, có tác giả, ngày giờ và lời nhắn, nên câu hỏi về hình vẽ có câu trả lời.
:::

::: answer exr:f6-16-share-of-notebooks
1. 11,6. 2. 3,9. 3. 73,1.
:::

::: solution exr:f6-16-share-of-notebooks
1 203 / 10 388 = 0,116. 879 / 22 578 = 0,039. 879 / 1 203 = 0,731. Vậy trong những sổ chạy được đến hết, khoảng 27 trên 100 sổ cho kết quả không giống. "Nó chạy được" là bước đầu tiên chứ không phải bước cuối.
:::

::: answer exr:f6-16-what-breaks-the-seal
1 và 2 không làm nó thay đổi. 3, 4 và 5 thì có.
:::

::: solution exr:f6-16-what-breaks-the-seal
Giá trị băm được tính từ các byte nằm trong tệp. Bản chép có cùng các byte, và tên tệp không nằm trong số đó. Một dòng trống là thêm một byte. Ngày tháng viết khác là những chữ khác. Cùng các hàng theo thứ tự khác là cùng một dữ liệu với nhà sinh học, và là một dãy byte khác với hàm băm. Vậy một dấu niêm phong bị vỡ đặt ra một câu hỏi, chứ không cho câu trả lời.
:::

::: answer exr:f6-16-better-messages
Ví dụ: "Đọc ngày từ cột eventDate", "Đếm tháng 3 một lần", "Viết đơn vị lên trục của hình".
:::

::: solution exr:f6-16-better-messages
Mỗi lời nhắn viết tiếp được câu "*Commit* này sẽ ...". Nếu bạn biết lí do, hãy thêm vào: "vì nguồn đã đặt tên mới cho cột". Lời của bạn sẽ khác.
:::

::: answer exr:f6-16-one-sign-changed
1. `180 records`. 2. Người ta báo thấy chim sẻ mà không ghi số con vào những tháng nào?
:::

::: solution exr:f6-16-one-sign-changed
Với `!=`, vòng lặp bỏ ra mọi hàng có gì đó trong ô. Còn lại 1 263 - 1 083 = 180 hàng có ô trống. Một kí hiệu lật ngược sự lựa chọn, chương trình vẫn chạy, và chỉ có tổng số gợi ra điều đó.
:::

::: answer exr:f6-16-who-may-do-what
1. Được. 2. Không: thiếu lời ghi công. 3. Không, nếu người làm ra nó chưa cho phép. 4. Không, hãy hỏi trước. 5. Được, nếu văn bản của giấy phép có tên các tác giả vẫn đi cùng nó.
:::

::: solution exr:f6-16-who-may-do-what
CC0 không đặt điều kiện nào, và trích dẫn nguồn vẫn là thói quen tốt. CC BY cho phép bài thuyết trình ngay khi trang chiếu có lời ghi công và giấy phép. Bán áo phông là dùng để kiếm tiền. Không có giấy phép nghĩa là không được phép sao chép. Giấy phép MIT cho phép sửa và đòi văn bản của nó được chuyển theo.
:::

::: answer exr:f6-16-mean-from-the-wrong-mean
1. Khoảng 9 280 con chim. 2. 8,57. 3. 1 phần trong 100.
:::

::: solution exr:f6-16-mean-from-the-wrong-mean
7,35 × 1 263 = 9 283, gần 9 280 vì 7,35 là một số đã làm tròn. Số trung bình đúng chia chúng cho 1 263 - 180 = 1 083 hàng: 9 283 / 1 083 = 8,57. Các hàng trống không thêm gì vào tổng, nên số trung bình sai bằng số đúng nhân với tỉ lệ các hàng có đếm. Khi 1 trên 100 hàng bị trống, nó bằng 99 phần trong 100 của số đúng.
:::

::: answer exr:f6-16-months-as-text
```text file=examples/F6/c16solmonths/session.txt region=run
$ go run .
[1 10 12 2 9]
[01 02 09 10 12]
```
:::

::: solution exr:f6-16-months-as-text
Các tên là văn bản, và `slices.Sort` so văn bản từng chữ một. `"10"` bắt đầu bằng 1 nên đứng trước `"2"`. Khi mỗi tên có hai chữ số, thứ tự của văn bản là thứ tự của năm. Vì thế ngày tháng của chúng ta có dạng `2023-03-17`. Bài kiểm thử đưa cho hàm các tên `"2"` và `"10"` và muốn 2 đứng trước. Nó không qua. Một bài kiểm thử với các tháng từ 1 đến 9 thì đã qua, và chính tháng 10 tìm ra lỗi.
:::

::: answer exr:f6-16-works-on-mine
Lời khẳng định đúng với một máy tính vào một ngày. Máy khác có thể có bản Go khác (`go.mod`, `run.txt`), những gói khác (`go.mod`, `go.sum`) và một bảng khác (dấu niêm phong).
:::

::: solution exr:f6-16-works-on-mine
Một tệp chưa từng được *commit* là thứ tư, và một bản sao trong thư mục mới tìm ra nó. Tích hợp liên tục tìm ra phần lớn những thứ này, vì máy của nó lần nào cũng mới tinh. Và các bài kiểm thử đã qua chỉ cho thấy những trường hợp được thử là đúng.
:::

::: answer exr:f6-16-take-back-the-repair
1. Ba dòng ấy trở lại, và tổng số sai trở lại cùng chúng:

```text file=examples/F6/c16sparrows/session.txt region=twice
$ go run . records.csv | tail -1
1083 records
```

2. Bài kiểm thử về ô trống không qua.
:::

::: solution exr:f6-16-take-back-the-repair
*Commit* `b9d014f` đã lấy đi ba dòng, nên rút nó lại thì ba dòng ấy trở vào. Bài kiểm thử được viết trước khi sửa và vẫn nằm trong dự án. Nó nói ngay cái gì sai, và nó không cần Lan phải nhớ.
:::

::: answer exr:f6-16-two-notes
1. Ba thứ: phiên bản Go, loại máy tính và dấu niêm phong. Cái bảng bị nghi ngờ đầu tiên. 2. Đổi bảng cho nhau.
:::

::: solution exr:f6-16-two-notes
Dấu niêm phong khác nghĩa là bảng khác, và hơn kém hai hàng là đủ. Một bản Go khác hay một bộ xử lí khác hiếm khi làm thay đổi một phép đếm số nguyên. Muốn biết chắc, hãy đổi mỗi lần một thứ, như trong một thí nghiệm có đối chứng. Người thứ nhất chạy bảng của người thứ hai: nếu ra 1 261 thì cái bảng giải thích tất cả. Người thứ hai chạy bảng của người thứ nhất, và 1 263 xác nhận điều đó.
:::

::: answer exr:f6-16-day-of-the-week
Chủ nhật có nhiều bản ghi nhất và thứ Bảy có ít nhất, nên dữ liệu không cho thấy cuối tuần có nhiều bản ghi hơn.
:::

::: solution exr:f6-16-day-of-the-week
```go file=examples/F6/c16solweekday/main.go region=weekday
// weekday gives the day of the week of a date such as 2023-03-17.
func weekday(date string) (time.Weekday, error) {
    day, err := time.Parse("2006-01-02", date)
    return day.Weekday(), err
}
```

```text file=examples/F6/c16solweekday/session.txt region=run
$ go run . records.csv
Sunday     197
Monday     168
Tuesday    192
Wednesday  190
Thursday   179
Friday     179
Saturday   158
```

Bảy con số cộng lại thành 1 263, và trung bình mỗi thứ có 1 263 / 7 = 180. Hai ngày cuối tuần có trung bình (197 + 158) / 2 = 177,5, và năm ngày kia có 908 / 5 = 181,6. Muốn nói về thói quen thì phải cẩn thận hơn, vì một người có thể ghi nhiều bản ghi trong một ngày.
:::

::: answer exr:f6-16-the-stranger-test
Việc này xong khi một người thứ hai khởi động được chương trình mà không cần gì ngoài README.
:::

::: hint exr:f6-16-the-stranger-test
Những câu hỏi đầu tiên thường là về chỗ: tôi gõ cái này trong thư mục nào, và tôi phải cài sẵn những gì? Hãy viết các câu trả lời này lên đầu trang. Đừng trả lời bằng miệng, vì mỗi câu bạn nói ra là một câu còn thiếu trên trang.
:::

::: answer exr:f6-16-your-milestone
Một bản sao qua hết các bài kiểm thử, in ra câu trả lời, và `git status --short` im lặng.
:::

::: hint exr:f6-16-your-milestone
Viết câu hỏi và dự đoán của bạn vào README trước khi tải bảng về. Làm *commit* đầu tiên ngay ngày đầu, với bảng gốc và dấu niêm phong của nó. Nếu lệnh ấy không im lặng sau lần chạy thứ hai, hãy tìm một chiếc đồng hồ, một số ngẫu nhiên không có hạt giống, hoặc một vòng lặp đi qua một *map*, thứ có thứ tự thay đổi từ lần chạy này sang lần khác.
:::

::: answer exr:f6-16-a-fault-on-purpose
Với cách chia đôi, bạn cần khoảng ba lần xem cho năm hoặc sáu *commit*.
:::

::: hint exr:f6-16-a-fault-on-purpose
Viết kết quả đúng ra trước khi bắt đầu. `git switch --detach` kèm tên của một *commit* đặt các tệp của nó vào thư mục của bạn, và `git switch main` đưa bạn trở về. Hãy bắt đầu với *commit* ở giữa. Khi đã có nó, `git show` kèm tên của nó in ra thay đổi ấy.
:::
