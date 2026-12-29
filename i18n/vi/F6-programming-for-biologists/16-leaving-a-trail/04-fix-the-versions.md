---
title: Cố định các phiên bản
source: content/F6-programming-for-biologists/16-leaving-a-trail/04-fix-the-versions.md
source_hash: "5d925d66"
translator: agent:f6-ch16
reviewed_by: ""
---

Trong phòng thí nghiệm, mỗi lọ thạch có một con số cho biết nó thuộc mẻ sản xuất nào. Khi các khuẩn lạc trên đĩa tuần này trông lạ, câu hỏi đầu tiên là có ai mở lọ mới không. Không có con số trong sổ thì không ai trả lời được.

Chương trình cũng có những lọ của nó. Nó được một phiên bản của Go biến thành chương trình máy, nó có thể dùng những gói do người khác viết, và nó đã đọc một cái bảng. Nếu một trong ba thứ ấy thay đổi, kết quả có thể thay đổi, dù văn bản của chính bạn không đổi chút nào.

## Go nào, và những gói nào

Một gói mà chương trình của bạn cần và bạn không viết ra là một **gói phụ thuộc**. Trong Go, tệp `go.mod` liệt kê chúng. Tệp của ta ngắn:

```text file=examples/F6/c16sparrows/session.txt region=gomod
$ cat go.mod
module sparrows

go 1.27.5
```

Dòng đầu là tên của dự án, và dòng `go` cho biết bản Go cũ nhất được phép dịch nó. Những người làm ra Go chủ định rằng một chương trình viết cho Go 1 sẽ tiếp tục chạy, không phải sửa, với các bản Go 1 về sau [@gocompat2026]. Chúng ta chỉ dùng thư viện chuẩn, thứ đi kèm với Go, nên trong danh sách không có gì khác.

Nếu bạn dùng gói của người khác, sẽ có một dòng bắt đầu bằng `require`, với tên gói và phiên bản chính xác của nó. Tệp thứ hai, `go.sum`, giữ một giá trị băm của mỗi gói. Khi sau này một máy khác tải gói về và nhận được một văn bản khác đi một chữ cái, các giá trị băm khác nhau, và Go dừng lại với một lỗi [@gomodules2026]. Hãy *commit* cả hai tệp. Chúng là một phần của chương trình.

## Dấu niêm phong trên dữ liệu

Cái bảng cũng có thể thay đổi. Có người mở nó bằng bảng tính, xem, rồi lưu lại. Hoặc một năm sau bạn tải nó lần nữa, và GBIF đã có thêm 40 bản ghi. Tên tệp vẫn là `records.csv`.

Giá trị băm làm được việc của một dấu niêm phong. SHA-256 là một hàm băm biến một tệp lớn nhỏ bất kì thành 256 bit, viết ra thành 64 kí hiệu [@gosha2562026]. Đây là dấu niêm phong của bảng chúng ta, rồi đến dấu của một bản chép mà trong đó ngày 17 tháng 3 thành 18 tháng 3. Kí hiệu `<` đưa tệp cho chương trình:

```text file=examples/F6/c16sparrows/session.txt region=seal
$ sha256sum < records.csv
d06f2827a672cf6afa9290f4d3b5e7a2ca4adeb280d6662ec200860d77c78baa  -
$ sed 's/2023-03-17/2023-03-18/' records.csv | sha256sum
f58cb6be0a33c898a7d9bdd2011b8d4d2e23a47feb67733951e3848f8c75c4a9  -
```

Hai dấu không có gì chung, dù hầu như toàn bộ 127 956 byte đều giống nhau. Vì thế bạn so hai dòng ngắn chứ không so hai cái bảng. Dấu niêm phong không nói rằng dữ liệu đúng. Nó nói rằng dữ liệu vẫn là dữ liệu ấy.

## Một ghi chép cho mỗi lần chạy

Bạn sẽ không chép tay những thứ như thế mỗi lần. Vì vậy một hàm ngắn trong tệp `trail.go` làm việc đó. Nó hỏi ba điều rồi viết vào tệp `run.txt`:

| Lời gọi | Nó cho biết |
| --- | --- |
| `runtime.Version()` | phiên bản Go đã làm ra chương trình |
| `runtime.GOOS`, `runtime.GOARCH` | loại hệ điều hành và loại bộ xử lí |
| `sha256.Sum256(data)` | dấu niêm phong của bảng, và `%x` in nó ra thành 64 kí hiệu |

```text file=examples/F6/c16sparrows/session.txt region=note
$ cat run.txt
go1.27.5 linux/amd64
records.csv
d06f2827a672cf6afa9290f4d3b5e7a2ca4adeb280d6662ec200860d77c78baa
```

Hãy thêm những gì chương trình của bạn còn cần: [[random-seed|hạt giống ngẫu nhiên]] của Chương 11, hay các giới hạn của một bộ lọc. Chúng tôi cố ý không ghi giờ chạy. *Commit* đã có ngày giờ, và khi trong ghi chép không có đồng hồ thì hai lần chạy với cùng bản Go và cùng bảng cho ra cùng một ghi chép, đến từng chữ cái. Nhờ vậy ta so sánh được chúng.

## Một máy tính kiểm tra từng *commit*

Bài kiểm thử mà không ai chạy thì chẳng tìm ra gì. Nhiều trang lưu dự án có thể chạy bài kiểm thử giúp bạn trên máy của họ, sau mỗi thay đổi mà bạn gửi lên. Đó là **tích hợp liên tục**. Bạn yêu cầu nó bằng một tệp văn bản trong dự án. Với một trang như thế, tệp nằm trong thư mục `.github/workflows` [@ghworkflows2026]:

```text file=examples/F6/c16sparrows/test.yml.txt region=workflow
name: test
on: [push]
jobs:
  test:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-go@v7
        with:
          go-version-file: go.mod
      - run: go vet ./...
      - run: go test ./...
```

Hãy đọc từ trên xuống. Khi có người gửi *commit* lên (`push`), hãy lấy một máy tính mới tinh với hệ điều hành `ubuntu-24.04`, tải dự án về, cài bản Go mà `go.mod` nêu tên, rồi chạy hai lệnh. Bạn đã biết cả hai từ Chương 6. (Chúng tôi chạy hai lệnh ấy trên máy của mình. Tệp này chỉ làm việc khi dự án nằm trên một trang như thế.)

Cái máy mới tinh chính là điều cốt yếu. Nó không có gói nào của bạn và không có tệp nào khác của bạn. Nó là một người lạ ghé đến sau mỗi *commit*.

::: check chk:f6-16-same-seal
Một người bạn chạy chương trình của bạn và nhận được 1 270 bản ghi thay vì 1 263. Tệp `run.txt` của bạn ấy và của bạn có dòng đầu giống nhau và dấu niêm phong khác nhau. Bạn nhìn vào đâu trước, và phần nào của dự án không cần tìm?
:::
