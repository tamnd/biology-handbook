---
title: Một lỗi và cách sửa
source: content/F6-programming-for-biologists/16-leaving-a-trail/03-a-mistake-and-its-repair.md
source_hash: "23cde6e8"
translator: agent:f6-ch16
reviewed_by: ""
---

Mười giờ sáng, Lan, nhân vật bịa ra của dự án, ngồi đọc suốt cái bảng. Ở 180 hàng, ô ghi số chim bị trống. Có người đã thấy chim sẻ trên dây điện và không đếm chúng. "Hàng có ô trống là hàng hỏng," Lan nghĩ, rồi thêm ba dòng vào vòng lặp.

## Nhìn trước khi *commit*

Trước một *commit*, `git diff` cho thấy đã thay đổi gì kể từ *commit* gần nhất:

```text file=examples/F6/c16sparrows/session.txt region=diff
$ git diff
diff --git a/main.go b/main.go
index 20e4f21..4df9f21 100644
--- a/main.go
+++ b/main.go
@@ -21,6 +21,9 @@ type record struct {
 func countByMonth(records []record) map[string]int {
    counts := map[string]int{}
    for _, r := range records {
+       if r.count == "" {
+           continue // nobody wrote a number of birds
+       }
        counts[r.date[5:7]]++
    }
    return counts
```

Mấy dòng đầu nêu tên tệp và hai phiên bản. Dòng nằm giữa các kí hiệu `@@` cho biết vị trí trong tệp: dòng 21, gần kiểu `record`. Sau đó là các dòng của chương trình. Dấu cộng ở đầu cho biết dòng ấy mới có, còn dấu trừ sẽ cho biết một dòng đã mất. Những dòng không có dấu thì không thay đổi. Từ `continue` cho vòng lặp đi tiếp sang bản ghi sau, nên hàng có ô trống không được đếm.

Đây là điều mà vòng lặp làm với ba bản ghi:

| Bản ghi | `r.count` | Trước | Với các dòng mới |
| --- | --- | --- | --- |
| 2023-05-02 | `"4"` | tháng 5 thêm 1 | tháng 5 thêm 1 |
| 2023-05-02 | `""` | tháng 5 thêm 1 | không gì cả |
| 2023-07-01 | `"2"` | tháng 7 thêm 1 | tháng 7 thêm 1 |

Trông hợp lí, và các bài kiểm thử đều qua. Lan gõ `git commit -am "Leave out rows without a number of birds"`, nghĩa là bỏ ra các hàng không có số chim. Chữ `a` đặt mọi tệp đã sửa lên khay, nếu git đã biết chúng.

Rồi công việc đi tiếp. Chương trình học cách vẽ, và hình của mười hai tháng cũng được một *commit*.

## Lỗi lộ ra thế nào

Hai giờ chiều, Lan chạy chương trình thêm một lần và đọc hết kết quả của nó:

```text file=examples/F6/c16sparrows/session.txt region=less
$ go run . records.csv
Jan 150  Feb 105  Mar 181  Apr  87  May  64  Jun 132
Jul  67  Aug  34  Sep  11  Oct  43  Nov  67  Dec 142
1083 records
```

Không có lỗi nào, và một hình vẽ trông rất đúng: tháng 3 vẫn cao nhất và tháng 9 vẫn thấp nhất. Chỉ có dòng cuối là sai. Buổi sáng chương trình nói 1 263 bản ghi, bây giờ nó nói 1 083. Thiếu 180 bản ghi, đúng bằng số hàng không có con số.

Chúng có phải là hàng hỏng không? Câu hỏi là người ta *báo* thấy chim sẻ vào những tháng nào. Một người đã thấy chim và không đếm thì vẫn đã báo. Với một câu hỏi khác, mỗi lần có mấy con chim đậu cùng nhau, ô trống mới đúng là một lỗ hổng (@sec:a-machine-that-writes-code hỏi câu đó). Một hàng có tốt hay không là tuỳ câu hỏi.

Trong tháng 3, chương trình sai làm mất 36 trên 217 bản ghi, còn trong tháng 6 là 2 trên 134. Vậy phần mất đi không giống nhau ở mọi tháng, và hình vẽ sai cả về dạng lẫn về chiều cao.

## Tìm ra phiên bản

Chuyện xảy ra lúc nào? Không có dấu vết thì giờ này bạn phải đọc cả chương trình. Có dấu vết thì bạn đọc bốn dòng:

```text file=examples/F6/c16sparrows/session.txt region=history
$ git log --oneline
f98b074 Draw the months
eadb47c Leave out rows without a number of birds
7dbf6de Say where the records come from
5a208dc Count the records of 2023 by month
```

`--oneline` in mỗi *commit* một dòng, mới nhất ở trên. Dòng thứ hai tự thú. Câu mà Lan viết buổi sáng đã đáng công viết.

Với một câu chuyện dài, bạn dùng cách chia đôi. Hãy chạy chương trình của một *commit* ở giữa: nếu con số của nó đúng thì lỗi ra đời sau đó. Mỗi lần xem cắt vùng tìm kiếm còn một nửa, nên 1 000 *commit* cần khoảng 10 lần xem.

## Kiểm thử trước, sửa sau

Lỗi đã xảy ra một lần thì có thể xảy ra lần nữa. Vì vậy bước đầu tiên là một bài kiểm thử không qua, như ở Chương 6. Câu trả lời đúng được làm bằng tay: hai bản ghi trong tháng 5, một bản ghi không có con số, là hai bản ghi.

```go file=examples/F6/c16sparrows/known_test.go region=known
func TestRecordWithoutCount(t *testing.T) {
    counts := countByMonth([]record{
        {"2023-05-02", "4"},
        {"2023-05-02", ""}, // seen, and nobody wrote how many
    })
    if counts["05"] != 2 {
        t.Errorf("May: got %d records, want 2", counts["05"])
    }
}
```

```text file=examples/F6/c16sparrows/session.txt region=fails
$ go test .
--- FAIL: TestRecordWithoutCount (0.00s)
    known_test.go:11: May: got 1 records, want 2
FAIL
FAIL    sparrows    0.464s
FAIL
```

Bài kiểm thử nói điều chúng ta đã biết: ô trống không được đếm. Giờ đến việc sửa. Ta có thể xoá ba dòng ấy bằng tay. Nhưng câu chuyện nên nói rõ đã xảy ra điều gì, nên ta để git làm:

```text file=examples/F6/c16sparrows/session.txt region=revert
$ git revert --no-edit HEAD~1
Auto-merging main.go
[main b9d014f] Revert "Leave out rows without a number of birds"
 Date: Tue Dec 29 14:20:00 2026 +0700
 1 file changed, 3 deletions(-)
$ go test .
ok      sparrows    0.087s
$ go run . records.csv | tail -1
1263 records
```

`git revert` tạo một *commit* mới rút lại các thay đổi của một *commit* cũ [@gitrevert2026]. `HEAD` là *commit* cuối cùng, nơi ta đang đứng, và `HEAD~1` là *commit* ngay trước nó. Hình vẽ được thêm vào ở giữa vẫn còn: chỉ ba dòng kia mất đi. Sau đó bài kiểm thử qua, và tổng lại là 1 263.

Không có gì bị tẩy xoá. Lỗi vẫn nằm đó, có một nét gạch ngang, như trong sổ tay thực địa. Lệnh `git log --oneline --graph --all` vẽ cả câu chuyện bằng dấu sao và nét gạch, và bạn đã thấy nó ở @fig:f6-16-tree.
