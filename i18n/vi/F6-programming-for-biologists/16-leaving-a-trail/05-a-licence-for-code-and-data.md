---
title: Giấy phép cho mã nguồn và dữ liệu
source: content/F6-programming-for-biologists/16-leaving-a-trail/05-a-licence-for-code-and-data.md
source_hash: "c8507995"
translator: agent:f6-ch16
reviewed_by: ""
---

Con chim trong công viên không thuộc về ai. Một bảng ghi những lần nhìn thấy chim thì có người làm ra: họ dậy sớm, ghi chép, và tặng công sức của mình cho một bộ sưu tập. Bạn được dùng nó với những điều kiện nào?

Câu trả lời nằm trong giấy phép: một văn bản ngắn, trong đó người làm ra một tác phẩm nói mọi người khác được làm gì với nó mà không cần hỏi trước. Bạn thường tìm thấy nó trên trang của dữ liệu hoặc trong một tệp tên là `LICENSE`.

Mục này giải thích điều mà những người soạn các giấy phép nói về chúng. Nó không phải là lời khuyên về luật của nước bạn.

## Các giấy phép thường gặp đòi hỏi gì

| Giấy phép | Bạn được phép | Bạn phải |
| --- | --- | --- |
| CC0 | dùng nó cho mọi việc | giấy phép không đòi gì; trích dẫn nguồn là thói quen tốt |
| CC BY | sao chép, sửa và chia sẻ, cả khi thu tiền | ghi công, dẫn liên kết đến giấy phép, nói bạn đã sửa gì |
| CC BY-NC | như trên, nhưng không nhằm mục đích chính là kiếm tiền | như CC BY |
| không ghi gì | đọc và học từ nó | hỏi trước khi sao chép, sửa hay chia sẻ |

Ba giấy phép đầu là của Creative Commons [@cclicences; @ccbydeed; @ccbync]. Một tác phẩm không có giấy phép không phải là của chung. Nói chung, không ai khác được sao chép, sửa hay chuyển nó cho người khác, và điều này cũng đúng với một chương trình nằm trên một trang công khai [@nolicense2026].

## Các giấy phép của đàn chim sẻ

Một bộ sưu tập có thể chứa những tác phẩm theo nhiều giấy phép. Mỗi bộ dữ liệu gửi chim sẻ Việt Nam đến GBIF mang theo giấy phép của nó, và ở một bộ, mỗi người tự chọn giấy phép cho các bản ghi của mình [@inaturalistlicences]. Vậy nên để một chương trình đếm chúng. Tệp `datasets.csv` có một hàng cho mỗi cặp bộ dữ liệu và giấy phép, kèm số bản ghi. Một *map* lo việc đếm, như trong @sec:could-a-stranger-run-it, và hàm này làm ra một dòng ghi công cho mỗi nguồn:

```go file=examples/F6/c16licences/main.go region=credit
// credit writes the line that CC BY asks for.
func credit(s source) string {
    return fmt.Sprintf("https://doi.org/%s, %s, %d records",
        s.doi, s.licence, s.records)
}
```

```text file=examples/F6/c16licences/session.txt region=run
$ go run . datasets.csv
CC BY 4.0      1263
CC BY-NC 4.0     81
https://doi.org/10.15468/aomfnb, CC BY 4.0, 1241 records
https://doi.org/10.15468/ab3s5x, CC BY 4.0, 13 records
https://doi.org/10.15468/6kud7x, CC BY 4.0, 9 records
```

@fig:f6-16-licence-field cho thấy kết quả đếm. Chúng tôi muốn có một dự án mà ai cũng dùng được, kể cả cho một cuốn sách đem bán, nên chúng tôi giữ 1 263 bản ghi theo CC BY và bỏ ra 81 bản ghi theo CC BY-NC. Chúng tôi nói rõ điều đó, vì ai đếm lại ở GBIF sẽ thấy 1 344.

::: figure fig:f6-16-licence-field {fig=f6-16-licence-field width=1 alt="Một cánh đồng gồm 1 344 ô vuông nhỏ, mỗi ô cho một bản ghi chim sẻ. 1 263 ô đầu có màu nhạt, thay cho CC BY. 81 ô cuối có màu sẫm, thay cho CC BY-NC. Một con chim sẻ đứng trên cánh đồng."}
Mỗi ô vuông là một bản ghi chim sẻ ở Việt Nam trong năm 2023. Màu cho biết giấy phép đi kèm bản ghi [@gbifsparrow2026].
:::

Cái bảng chứa những lần nhìn thấy chim của người thật, và chúng tôi đã lấy tên của họ và địa điểm chính xác ra khỏi bản của mình. Không giấy phép nào đòi điều đó. Đây là chuyện giữ gìn cho người và cho chim.

## Giấy phép cho sản phẩm của bạn

Một thư mục mà bạn đem tặng cũng cần câu trả lời của riêng nó, nếu không người lạ không được phép dùng. Hai tệp là đủ.

- `LICENSE.txt` cho chương trình. Chúng tôi chọn giấy phép MIT: ai cũng được dùng, sửa và chuyển chương trình cho người khác, miễn là văn bản của giấy phép và tên của bạn vẫn đi cùng nó [@mitlicence2026]. Chính Creative Commons khuyên không nên dùng các giấy phép của họ cho chương trình [@ccfaq2026].
- `CREDIT.txt` cho dữ liệu. Nó nêu các nguồn kèm địa chỉ, giấy phép, và những gì chúng tôi đã sửa. Bạn không thể cho dữ liệu một giấy phép rộng rãi hơn giấy phép mà nó mang theo khi đến.

::: check chk:f6-16-may-i
Một trường học bán lịch in có một trang vẽ mười hai cột của chương này, và một trang khác kèm tiếng kêu của chim sẻ được chia sẻ theo CC BY-NC. Mỗi trang cần gì?
:::

::: lab lab:f6-16-sparrow-licences (Đàn chim sẻ này của ai?) {kind=data data=sparrow-records hazard=0 minutes=60 people=none}
*Câu hỏi.* Bạn được dùng bao nhiêu bản ghi chim sẻ cho một tấm áp phích đem bán, và bạn phải cảm ơn ai?

*Dự đoán của bạn.* Bảng `records.csv` có các hàng từ ba bộ dữ liệu. Hãy viết ra bạn đoán bộ lớn nhất chiếm bao nhiêu: một phần ba, một nửa hay gần như tất cả.

::: safety
Hoạt động này chỉ cần màn hình và bàn phím, không có gì nguy hiểm. Đừng tìm cách biết ai đã làm ra một bản ghi: tên người đã được cố ý bỏ ra.
:::

*Bạn cần có.* Một máy tính có Go, chương trình `c16licences` của chương này, hai tệp `records.csv` và `datasets.csv` trong thư mục `data/F6/sparrow-records/extract` của bộ sách này, và giấy.

*Các bước.*

1. Chạy chương trình trên `datasets.csv` và so kết quả với phần in ở trên.
2. Viết một hàm đếm các hàng của `records.csv` theo cột `licence` (giấy phép). Làm như vậy với cột `dataset` (bộ dữ liệu).
3. So các số đếm của bạn với cột `records` của `datasets.csv`. Chúng phải khớp nhau.
4. Điền vào bảng, và kết luận cho từng nguồn: bản ghi của nó có được lên một tấm áp phích đem bán không?
5. Viết lời ghi công cho tấm áp phích: tên và địa chỉ của các bộ dữ liệu, giấy phép kèm địa chỉ của nó, và những gì bạn đã sửa.

| Bộ dữ liệu | Giấy phép | Số bản ghi trong `datasets.csv` | Số hàng trong `records.csv` | Lên áp phích? |
| --- | --- | --- | --- | --- |
| eBird | `CC BY 4.0` | | | |
| iNaturalist | `CC BY 4.0` | | | |
| iNaturalist | `CC BY-NC 4.0` | | | |
| Birda | `CC BY 4.0` | | | |
| Observation.org | `CC BY-NC 4.0` | | | |
| Xeno-canto | `CC BY-NC 4.0` | | | |

*Phân tích.* Bộ dữ liệu lớn nhất chiếm bao nhiêu phần? Hình vẽ các tháng sẽ ra sao nếu bộ này mang một giấy phép không cho dùng để kiếm tiền?

*Điều gì có thể sai.* Giấy phép có thể đổi ở những phiên bản sau của một bộ dữ liệu, và một ngày khác thì phép tìm cho những con số khác. Vì thế lời ghi công cần có ngày tìm.

*Dọn dẹp.* Giữ chương trình và lời ghi công của bạn trong cùng một thư mục. Xoá những bản chép của bảng mà bạn không cần.

*Tiếp theo.* Hãy tìm giấy phép của một bộ dữ liệu mà bạn đã dùng trong một môn học khác.
:::
