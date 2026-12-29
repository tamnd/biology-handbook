---
title: Tóm tắt
source: content/F6-programming-for-biologists/01-hello-cell/summary.md
source_hash: "763eaa62"
translator: agent:f6-ch01
reviewed_by: ""
---

- Chương trình là một văn bản gồm các chỉ dẫn mà máy thực hiện lần lượt. Máy không lấp chỗ trống nào, nên một chỉ dẫn tốt không để lại lựa chọn (@sec:a-recipe-for-a-machine).
- Một chương trình Go nằm trong tệp `main.go`, trong thư mục riêng của nó. `go mod init` đặt tên cho nó, một lần, và `go run .` chạy nó. Công cụ `fmt.Println` in phần chữ giữa hai dấu ngoặc kép rồi kết thúc dòng (@sec:first-program-prints-a-cell).
- Đổi một thứ, dự đoán, chạy, so sánh. Máy chép phần chữ trong dấu ngoặc kép từng kí hiệu một, nên một tên gene giữ nguyên như cũ. Nó không kiểm tra một câu có đúng sự thật hay không (@sec:one-word-changed).
- Một thông báo lỗi có một địa chỉ, gồm tệp, dòng và kí hiệu trong dòng, và một lí do. Địa chỉ là chỗ mà máy không đi tiếp được. Hãy bắt đầu từ thông báo thứ nhất (@sec:an-error-message-is-a-letter).
- Trình biên dịch đọc mã nguồn, kiểm tra nó, rồi hoặc tạo một tệp mà máy chạy được, hoặc đưa ra một thông báo. Một tệp bạn đã tạo không đổi khi văn bản đổi (@sec:from-source-to-machine).
- Trong 3 436 trên 11 117 bài báo có danh sách gene trong tệp bảng tính, ít nhất một tên gene đã đổi mà không có thông báo nào. Một lỗi nhỏ im lặng đi được rất xa (@sec:hello-cell-across-scales).

@fig:f6-01-summary đặt cả chương lên một bức tranh.

::: figure fig:f6-01-summary {fig=f6-01-summary width=1 alt="Một bức tranh về cả chương. Bên trái là một cây bút chì và một tờ mã nguồn, main.go. Một mũi tên dẫn tới trình biên dịch ở giữa. Từ trình biên dịch, một mũi tên dẫn lên một màn hình có tế bào nấm men đang nảy chồi vẽ bằng kí hiệu, và một mũi tên dẫn xuống một phong bì có một thông báo. Từ màn hình, một mũi tên dẫn tới câu hỏi ở ngoài cùng bên phải, có đúng không, cạnh một tế bào nấm men được vẽ. Từ phong bì, một mũi tên dẫn trở lại tờ giấy."}
Cả chương trong một bức tranh. Che các từ lại rồi kể câu chuyện: ai viết, ai kiểm tra, mỗi trường hợp cho ra cái gì, và câu hỏi nào còn lại cho bạn.
:::

Bây giờ bạn viết, chạy và sửa được một chương trình in chữ, vậy là chương trình của tập này đã có những dòng đầu tiên: một chú thích nói nó dùng để làm gì, và một kết quả chào người đọc và giữ mỗi tên gene đúng như lúc gõ vào.

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| mã nguồn | @sec:from-source-to-machine |
| trình biên dịch | @sec:from-source-to-machine |

## Nhớ lại

Gấp sách lại và trả lời trên giấy.

::: check chk:f6-01-recall
1. Máy làm gì với một chỉ dẫn có hai nghĩa?
2. Bạn cần hai lệnh nào để chạy một tệp `main.go` mới lần đầu tiên, và mỗi lệnh dùng để làm gì?
3. Các con số trong `./main.go:9:3:` nghĩa là gì?
4. Nêu một lỗi mà trình biên dịch tìm ra và một lỗi mà nó không thể tìm ra.
5. Vì sao một chương trình bạn đã tạo bằng `go build` vẫn in những từ cũ sau khi bạn đổi văn bản?
6. Con số 30,9 % ở đầu chương đếm cái gì?
7. Tập F4 dặn bạn nhìn dữ liệu trước khi tính. Thói quen nào của chương này giống như thế?
:::
