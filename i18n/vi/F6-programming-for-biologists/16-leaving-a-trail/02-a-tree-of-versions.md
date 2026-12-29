---
title: Cây phiên bản
source: content/F6-programming-for-biologists/16-leaving-a-trail/02-a-tree-of-versions.md
source_hash: "3a0e1e18"
translator: agent:f6-ch16
reviewed_by: ""
---

Người theo dõi một tổ chim yến không tẩy trang hôm qua để viết trang hôm nay. [[field-notebook>|Sổ tay thực địa]] giữ lại từng ngày, có ghi ngày tháng, và một chữ viết sai thì bị gạch một nét mảnh. Chính những trang cũ làm cho cuốn sổ đáng giữ.

Tệp chương trình thì ngược lại. Khi bạn lưu nó, văn bản cũ mất đi. Những bản chép như `count_final2.go` giữ được văn bản và đánh mất câu chuyện.

**Quản lí phiên bản** giữ lại câu chuyện. Đó là một chương trình lưu từng phiên bản của cả một thư mục, kèm ngày giờ, tên người làm, và một câu nói đã thay đổi gì. Chúng ta dùng git, lấy từ `git-scm.com`.

## Chụp ảnh thư mục

Đơn vị của câu chuyện là *commit*. Một **commit** là một bức ảnh đã lưu của mọi tệp trong dự án, được buộc vào bức ảnh trước nó [@gitwhat2014]. @fig:f6-16-commit-strip cho thấy cách làm ra một *commit*.

::: figure fig:f6-16-commit-strip {fig=f6-16-commit-strip width=1 alt="Ba bước. Đầu tiên bạn sửa hai tờ giấy trong thư mục. Rồi git add đặt một tờ lên khay. Rồi git commit chụp ảnh chiếc khay và buộc bức ảnh vào hàng những bức ảnh cũ."}
Sửa, đặt lên khay, chụp ảnh. Chiếc khay cho bạn chọn: hai thay đổi không liên quan đến nhau thì đi vào hai *commit*.
:::

Trước hết git cần một cái tên để ghi dưới các bức ảnh của bạn. Mỗi máy tính bạn chỉ cần nói một lần. Tên và địa chỉ ở đây là bịa ra:

```text file=examples/F6/c16sparrows/session.txt region=identity
$ git config --global user.name "Lan Example"
$ git config --global user.email lan@example.org
```

Hãy nghĩ trước khi gõ. Tên và địa chỉ nằm trong từng *commit*, và bất kì ai có một bản sao của dự án đều đọc được. Hãy dùng một địa chỉ mà bạn chấp nhận công khai.

Giờ đến dự án chim sẻ. Thư mục có chương trình, bài kiểm thử của nó, cái bảng và `go.mod`:

```text file=examples/F6/c16sparrows/session.txt region=init
$ git init
Initialized empty Git repository in /home/reader/sparrows/.git/
$ git add go.mod main.go main_test.go records.csv
$ git commit -m "Count the records of 2023 by month"
[main (root-commit) 5a208dc] Count the records of 2023 by month
 4 files changed, 1351 insertions(+)
 create mode 100644 go.mod
 create mode 100644 main.go
 create mode 100644 main_test.go
 create mode 100644 records.csv
```

`git init` tạo một thư mục ẩn `.git` bên trong dự án. Cả câu chuyện sẽ nằm ở đó, trên đĩa của chính bạn, và không có gì đi sang máy khác. `git add` đặt bốn tệp lên khay. `git commit` chụp ảnh, và dòng chữ sau `-m` là lời nhắn của nó.

Hãy đọc dòng đầu của câu trả lời. `main` là dòng phiên bản mà ta đang đứng trên đó. (Những bản git cũ hơn gọi nó là `master`.) `root-commit` nói rằng đây là *commit* đầu tiên, và `5a208dc` là phần đầu của tên nó.

## Hỏi xem mình đang ở đâu

Câu hỏi hữu ích nhất chỉ tốn hai từ và không thay đổi gì:

```text file=examples/F6/c16sparrows/session.txt region=status
$ git status --short
```

Nó không in gì cả, và đó là câu trả lời đẹp nhất. `git status` liệt kê những tệp khác nhau giữa thư mục của bạn và *commit* cuối cùng, mỗi tệp một dòng, và ở đây không có tệp nào. Tệp mà bạn vừa sửa sẽ hiện ở đây cho đến *commit* tiếp theo.

Và đây là câu chuyện cho đến lúc này:

```text file=examples/F6/c16sparrows/session.txt region=show
$ git log
commit 5a208dc9043e089f7ae808a23c5fe82104b6e5e2
Author: Lan Example <lan@example.org>
Date:   Tue Dec 29 09:10:00 2026 +0700

    Count the records of 2023 by month
```

Cái tên dài sau chữ `commit` có 40 kí hiệu. Không ai chọn nó. Git tính nó từ mọi thứ trong *commit*: các tệp, ngày giờ, tác giả, lời nhắn, và tên của *commit* đứng trước [@gitwhat2014]. Đổi một chữ cái ở bất cứ đâu, và cái tên thành một cái tên khác. Vì thế hai người có cùng *commit* này thì có cùng các tệp, đến tận chữ cái cuối cùng. Trong công việc hằng ngày, bảy kí hiệu đầu là đủ.

Một hàm biến văn bản bất kì thành một cái tên ngắn như thế được gọi là hàm băm. @sec:fix-the-versions dùng một hàm băm để niêm phong dữ liệu.

## Một lời nhắn tốt

Lời nhắn là để cho người lạ. Hãy viết tiếp câu này: "*Commit* này sẽ ..." Trong ví dụ, "Count the records of 2023 by month", tức là đếm các bản ghi của năm 2023 theo tháng, là một lời nhắn tốt. Còn "changes", các thay đổi, thì không.

Cỡ vừa phải của một *commit* là một nhóm thay đổi mà bạn sẽ muốn rút lại cùng nhau [@wilson2017].

## Một dòng có nhánh rẽ

@fig:f6-16-tree là cả một ngày của dự án, nhìn lại vào buổi tối.

::: figure fig:f6-16-tree {fig=f6-16-tree width=1 alt="Bảy phiên bản trên một dòng, từ lần đếm đầu tiên đến ghi chép về mỗi lần chạy. Phiên bản thứ ba có dấu gạch chéo. Một mũi tên dẫn từ phiên bản thứ năm, bản sửa, vòng về phiên bản ấy. Sau phiên bản thứ sáu có một nhánh rẽ ra với một phiên bản."}
Các phiên bản của một ngày. Mỗi vòng tròn là một *commit*, và mỗi nét nối dẫn về *commit* trước nó. Phiên bản thứ ba chứa một lỗi, và phiên bản thứ năm rút lỗi ấy lại. Nhánh rẽ `birds` giữ một ý tưởng.
:::

Có một chỗ dòng này tách đôi. Ở đó có người nảy ra một ý: đếm số chim chứ không đếm số bản ghi. Chưa ai biết ý ấy có thành công không, nên nó được một nhánh riêng, tạo bằng `git switch -c birds`. Khi ý tưởng tốt, `git merge birds` đưa nó vào dòng chính. Khi không, nhánh cứ ở nguyên chỗ đó và chẳng hại ai.

Người học sinh học nhìn là đọc được hình vẽ này. Nó là một cây dòng dõi: mỗi phiên bản có một phiên bản mẹ, và hai nhánh có chung tổ tiên ở chỗ chúng tách ra. Nhưng các nhánh của một dự án có thể nhập lại với nhau, còn các nhánh của cây động vật thì hiếm khi như vậy.

::: check chk:f6-16-same-name
Bạn và một người bạn cùng làm dự án. *Commit* cuối của bạn có tên `5a208dc`, và *commit* cuối của bạn mình cũng thế. Bạn biết gì về hai thư mục, và không biết gì?
:::
